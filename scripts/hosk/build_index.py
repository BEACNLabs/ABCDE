#!/usr/bin/env python3
import json, sqlite3, struct, sys
from pathlib import Path
import sqlite_vec
from fastembed import TextEmbedding

BASE = Path('/data/hosk-archive')
TRANSCRIPTS_DIR = BASE / 'transcripts'
AUDIO_DIR = BASE / 'audio'
DB_PATH = BASE / 'hosk.db'
EMBED_MODEL = 'BAAI/bge-small-en-v1.5'
CHUNK_SECONDS = 120.0
STRIDE_SECONDS = 90.0

def serialize_f32(vec) -> bytes:
    return struct.pack(f'{len(vec)}f', *vec)

def init_db(conn: sqlite3.Connection):
    conn.enable_load_extension(True)
    sqlite_vec.load(conn)
    conn.enable_load_extension(False)
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id TEXT PRIMARY KEY,
            title TEXT,
            date TEXT,
            url TEXT,
            audio_path TEXT
        );
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT NOT NULL,
            start_sec INTEGER NOT NULL,
            end_sec INTEGER NOT NULL,
            text TEXT NOT NULL,
            source_url TEXT NOT NULL,
            FOREIGN KEY(video_id) REFERENCES videos(video_id)
        );
        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
            text,
            content='chunks',
            content_rowid='id',
            tokenize='porter unicode61'
        );
        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_vec USING vec0(
            chunk_id INTEGER PRIMARY KEY,
            embedding float[384]
        );
    ''')

def chunk_snippets(snippets, video_id):
    if not snippets:
        return []
    chunks = []
    max_t = max(s['start'] + s.get('duration', 0) for s in snippets)
    win_start = 0.0
    while win_start <= max_t:
        win_end = win_start + CHUNK_SECONDS
        texts = [s['text'].strip() for s in snippets if s['start'] >= win_start and s['start'] < win_end]
        combined = ' '.join(t for t in texts if t).replace('\n', ' ')
        if len(combined) >= 20:
            s_int = int(win_start)
            e_int = int(min(win_end, max_t))
            chunks.append((s_int, e_int, combined, f'https://youtu.be/{video_id}?t={s_int}'))
        if win_end >= max_t:
            break
        win_start += STRIDE_SECONDS
    return chunks

def main():
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    existing = {row[0] for row in conn.execute('SELECT video_id FROM videos')}
    files = sorted(TRANSCRIPTS_DIR.glob('*.json'))
    to_index = [p for p in files if p.stem not in existing]
    print(f'Total transcripts: {len(files)} | Already indexed: {len(existing)} | New to index: {len(to_index)}', flush=True)
    if not to_index:
        return

    model = TextEmbedding(model_name=EMBED_MODEL)
    total_chunks = 0
    for idx, path in enumerate(to_index, 1):
        data = json.loads(path.read_text())
        vid = data['video_id']
        audio_file = AUDIO_DIR / f'{vid}.opus'
        audio_path = str(audio_file) if audio_file.exists() else ''
        chunks = chunk_snippets(data.get('snippets', []), vid)
        if not chunks:
            continue

        texts = [c[2] for c in chunks]
        embeddings = list(model.embed(texts, batch_size=64))

        with conn:
            conn.execute(
                'INSERT OR REPLACE INTO videos (video_id, title, date, url, audio_path) VALUES (?, ?, ?, ?, ?)',
                (vid, data.get('title', ''), data.get('date', ''), data.get('url', ''), audio_path)
            )
            for (s_int, e_int, text, src_url), emb in zip(chunks, embeddings):
                cur = conn.execute(
                    'INSERT INTO chunks (video_id, start_sec, end_sec, text, source_url) VALUES (?, ?, ?, ?, ?)',
                    (vid, s_int, e_int, text, src_url)
                )
                cid = cur.lastrowid
                conn.execute('INSERT INTO chunks_fts (rowid, text) VALUES (?, ?)', (cid, text))
                conn.execute('INSERT INTO chunks_vec (chunk_id, embedding) VALUES (?, ?)', (cid, serialize_f32(emb.tolist())))
        total_chunks += len(chunks)
        if idx % 10 == 0 or idx == len(to_index):
            print(f'Indexed {idx}/{len(to_index)} videos ({total_chunks} new chunks)', flush=True)

if __name__ == '__main__':
    main()
