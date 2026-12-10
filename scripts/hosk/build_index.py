#!/usr/bin/env python3
import argparse
import json
import re
import sqlite3
import struct
from contextlib import closing
from pathlib import Path

BASE = Path('/data/hosk-archive')
TRANSCRIPTS_DIR = BASE / 'transcripts'
AUDIO_DIR = BASE / 'audio'
DB_PATH = BASE / 'hosk.db'
PUBLIC_DATA = Path(__file__).resolve().parents[2] / 'data'
PUBLIC_TRANSCRIPTS = PUBLIC_DATA / 'hosk-transcripts'
PRESERVED_ID = 'deleted_2026-12-08'
PRESERVED_URL = ('https://github.com/BEACNLabs/ABCDE/blob/'
                 '7aa1db29565ae6865fe1a72100d4fb7fee6f7a66/data/hosk-transcripts/'
                 'deleted/deleted_2026-12-08.md')
EMBED_MODEL = 'BAAI/bge-small-en-v1.5'
CHUNK_SECONDS = 120.0
STRIDE_SECONDS = 90.0


def serialize_f32(vec) -> bytes:
    return struct.pack(f'{len(vec)}f', *vec)


def load_vec(conn):
    import sqlite_vec
    conn.enable_load_extension(True)
    try:
        sqlite_vec.load(conn)
    finally:
        conn.enable_load_extension(False)


def is_preserved(video_id):
    return video_id == PRESERVED_ID or video_id.startswith(PRESERVED_ID + '_')


def source_link(video_id, start_sec, url=''):
    if is_preserved(video_id):
        return PRESERVED_URL
    if video_id.startswith('x_'):
        return url or ''
    if re.fullmatch(r'[A-Za-z0-9_-]{11}', video_id):
        return f'https://youtu.be/{video_id}?t={start_sec}'
    return url or ''


def init_db(conn: sqlite3.Connection, keyword_only=False):
    if not keyword_only:
        load_vec(conn)
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id TEXT PRIMARY KEY, title TEXT, date TEXT, url TEXT, audio_path TEXT
        );
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT, video_id TEXT NOT NULL,
            start_sec INTEGER NOT NULL, end_sec INTEGER NOT NULL,
            text TEXT NOT NULL, source_url TEXT NOT NULL,
            FOREIGN KEY(video_id) REFERENCES videos(video_id)
        );
        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
            text, content='chunks', content_rowid='id', tokenize='porter unicode61'
        );
    ''')
    if not keyword_only:
        conn.execute('''CREATE VIRTUAL TABLE IF NOT EXISTS chunks_vec USING vec0(
                        chunk_id INTEGER PRIMARY KEY, embedding float[384])''')


def chunk_snippets(snippets, video_id, url=''):
    if not snippets:
        return []
    chunks = []
    max_t = max(s['start'] + s.get('duration', 0) for s in snippets)
    win_start = 0.0
    while win_start <= max_t:
        win_end = win_start + CHUNK_SECONDS
        texts = [s['text'].strip() for s in snippets if win_start <= s['start'] < win_end]
        combined = ' '.join(t for t in texts if t).replace('\n', ' ')
        if len(combined) >= 20:
            s_int = int(win_start)
            e_int = int(min(win_end, max_t))
            chunks.append((s_int, e_int, combined, source_link(video_id, s_int, url)))
        if win_end >= max_t:
            break
        win_start += STRIDE_SECONDS
    return chunks


def transcript_files(roots):
    for root in roots:
        if not root.is_dir():
            raise ValueError(f'Transcript directory does not exist: {root}')
        for pattern in ('*.json', '[0-9][0-9][0-9][0-9]/*.json', 'deleted/*.json'):
            for path in sorted(root.glob(pattern)):
                if path.name != 'catalog.json':
                    yield path


def build(database, roots, keyword_only, audio_dir=None):
    paths = list(transcript_files(roots))
    if not paths:
        raise ValueError('No transcript JSON files found')
    if database.exists() and not database.is_file():
        raise ValueError(f'Database is not a regular file: {database}')
    with closing(sqlite3.connect(database)) as conn:
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_schema WHERE type='table'")}
        if tables and not {'videos', 'chunks', 'chunks_fts'} <= tables:
            raise ValueError('Selected database has a different schema; use a new database file')
        if tables and ('chunks_vec' in tables) == keyword_only:
            raise ValueError('Existing index uses a different search mode; select a new file or use its original mode')
        init_db(conn, keyword_only)
        existing = {row[0] for row in conn.execute('SELECT video_id FROM videos')}
        model = None
        total_videos = total_chunks = 0
        for path in paths:
            data = json.loads(path.read_text(encoding='utf-8'))
            vid = data['video_id']
            if vid in existing:
                continue
            url = data.get('url', '')
            chunks = chunk_snippets(data.get('snippets', []), vid, url)
            if not chunks:
                continue
            embeddings = None
            if not keyword_only:
                if model is None:
                    from fastembed import TextEmbedding
                    model = TextEmbedding(model_name=EMBED_MODEL)
                embeddings = iter(model.embed([c[2] for c in chunks], batch_size=64))
            audio = audio_dir / f'{vid}.opus' if audio_dir else None
            with conn:
                inserted = conn.execute('INSERT INTO videos VALUES (?, ?, ?, ?, ?) ON CONFLICT(video_id) DO NOTHING',
                                        (vid, data.get('title', ''), data.get('date', ''), url,
                                         str(audio) if audio and audio.is_file() else ''))
                if inserted.rowcount == 0:
                    continue
                for start, end, text, link in chunks:
                    cid = conn.execute('INSERT INTO chunks (video_id, start_sec, end_sec, text, source_url) '
                                       'VALUES (?, ?, ?, ?, ?)', (vid, start, end, text, link)).lastrowid
                    conn.execute('INSERT INTO chunks_fts (rowid, text) VALUES (?, ?)', (cid, text))
                    if embeddings is not None:
                        conn.execute('INSERT INTO chunks_vec (chunk_id, embedding) VALUES (?, ?)',
                                     (cid, serialize_f32(next(embeddings).tolist())))
            existing.add(vid)
            total_videos += 1
            total_chunks += len(chunks)
        print(f'Indexed {total_videos} new transcripts and {total_chunks} new chunks; {len(existing)} total transcripts')


def main():
    parser = argparse.ArgumentParser(description='Index timestamped YouTube and X transcripts')
    parser.add_argument('--database', type=Path, help='Local SQLite output file (required in a public checkout)')
    parser.add_argument('--transcripts', action='append', type=Path, help='Transcript directory; may be repeated')
    parser.add_argument('--keyword-only', action='store_true', help='Build an offline SQLite FTS5 index')
    args = parser.parse_args()
    public = PUBLIC_TRANSCRIPTS.is_dir()
    if public and args.database is None:
        parser.error('Use --database to specify a private output file')
    roots = args.transcripts or ([PUBLIC_TRANSCRIPTS, PUBLIC_DATA / 'hosk-x-audio'] if public else [TRANSCRIPTS_DIR])
    try:
        build(args.database or DB_PATH, roots, args.keyword_only, None if public else AUDIO_DIR)
    except (ValueError, sqlite3.Error, ImportError, OSError) as error:
        parser.exit(1, f'Indexing failed: {error}\n')


if __name__ == '__main__':
    main()
