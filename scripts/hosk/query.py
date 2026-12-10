#!/usr/bin/env python3
import argparse
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path

if __package__:
    from .build_index import DB_PATH, EMBED_MODEL, PRESERVED_ID, is_preserved, load_vec, serialize_f32, source_link
else:
    from build_index import DB_PATH, EMBED_MODEL, PRESERVED_ID, is_preserved, load_vec, serialize_f32, source_link


def fmt_ts(sec: int) -> str:
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m}:{s:02d}'


def hybrid_search(query: str, limit: int = 8, year_from: str = None, year_to: str = None,
                  *, database=None, keyword_only=False):
    path = Path(database or DB_PATH).expanduser().resolve()
    with closing(sqlite3.connect(f'{path.as_uri()}?mode=ro', uri=True)) as conn:
        return search_connection(conn, query, limit, year_from, year_to, keyword_only)


def search_connection(conn, query, limit, year_from, year_to, keyword_only):
    if limit <= 0:
        return []
    has_vectors = conn.execute("SELECT 1 FROM sqlite_schema WHERE name='chunks_vec'").fetchone()
    vec_rows = []
    if has_vectors and not keyword_only:
        from fastembed import TextEmbedding
        load_vec(conn)
        model = TextEmbedding(model_name=EMBED_MODEL)
        q_emb = next(iter(model.embed([query]))).tolist()
        vec_rows = conn.execute(
            'SELECT chunk_id, distance FROM chunks_vec WHERE embedding MATCH ? AND k = 50 ORDER BY distance',
            (serialize_f32(q_emb),)
        ).fetchall()

    fts_query = '''SELECT chunks_fts.rowid, bm25(chunks_fts) AS score
                   FROM chunks_fts JOIN chunks c ON c.id=chunks_fts.rowid
                   JOIN videos v ON v.video_id=c.video_id
                   WHERE chunks_fts MATCH ? AND (? IS NULL OR substr(v.date,1,4) >= ?)
                   AND (? IS NULL OR substr(v.date,1,4) <= ?)
                   ORDER BY score LIMIT ?'''
    fts_rows = []
    if query.strip():
        filters = (year_from, year_from, year_to, year_to, max(50, limit))
        try:
            fts_rows = conn.execute(fts_query, (query, *filters)).fetchall()
        except sqlite3.OperationalError as error:
            # Natural-language punctuation may be parsed as an FTS operator.
            words = re.findall(r'\w+', query)
            if words:
                literal = ' '.join(f'"{word}"' for word in words)
                fts_rows = conn.execute(fts_query, (literal, *filters)).fetchall()
            elif 'fts5' not in str(error).lower():
                raise

    scores = {}
    for ranking in (vec_rows, fts_rows):
        for rank, (cid, _) in enumerate(ranking, 1):
            scores[cid] = scores.get(cid, 0) + 1.0 / (60 + rank)
    results = []
    for cid in sorted(scores, key=scores.get, reverse=True):
        row = conn.execute('''SELECT c.video_id, v.title, v.date, c.start_sec, c.end_sec,
                                     v.url, v.audio_path, c.text
                              FROM chunks c JOIN videos v ON c.video_id=v.video_id
                              WHERE c.id=?''', (cid,)).fetchone()
        if not row:
            continue
        vid, title, date, start, end, url, audio, text = row
        if date and ((year_from and date[:4] < year_from) or (year_to and date[:4] > year_to)):
            continue
        preserved = is_preserved(vid)
        results.append({
            'score': round(scores[cid], 5), 'video_id': PRESERVED_ID if preserved else vid,
            'title': title, 'date': date, 'timestamp': f'{fmt_ts(start)}-{fmt_ts(end)}',
            'source_url': source_link(vid, start, url),
            'audio_path': None if preserved and vid != PRESERVED_ID else audio or None,
            'excerpt': text[:500] + ('...' if len(text) > 500 else '')
        })
        if len(results) >= limit:
            break
    return results


def main():
    p = argparse.ArgumentParser(description='Search timestamped YouTube and X transcripts')
    p.add_argument('query', help='Natural language prompt or keywords')
    p.add_argument('-n', '--limit', type=int, default=8)
    p.add_argument('--year-from')
    p.add_argument('--year-to')
    p.add_argument('--json', action='store_true', dest='as_json')
    p.add_argument('--database', type=Path, help='Local SQLite index to open read-only')
    p.add_argument('--keyword-only', action='store_true', help='Use only FTS5, including with a hybrid index')
    args = p.parse_args()
    try:
        res = hybrid_search(args.query, args.limit, args.year_from, args.year_to,
                            database=args.database, keyword_only=args.keyword_only)
    except (sqlite3.Error, ImportError, OSError) as error:
        p.exit(1, f'Search failed: {error}\n')
    if args.as_json:
        print(json.dumps(res, indent=2))
        return
    for i, r in enumerate(res, 1):
        print(f"{i}. [{r['date']}] {r['title']} ({r['timestamp']})")
        print(f"   Source: {r['source_url']}")
        if r['audio_path']:
            print(f"   Audio:  {r['audio_path']}")
        print(f"   \"{r['excerpt']}\"\n")


if __name__ == '__main__':
    main()
