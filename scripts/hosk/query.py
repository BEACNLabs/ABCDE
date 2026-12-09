#!/usr/bin/env python3
import argparse, json, sqlite3, struct
from pathlib import Path
import sqlite_vec
from fastembed import TextEmbedding

DB_PATH = Path('/data/hosk-archive/hosk.db')
EMBED_MODEL = 'BAAI/bge-small-en-v1.5'

def serialize_f32(vec) -> bytes:
    return struct.pack(f'{len(vec)}f', *vec)

def fmt_ts(sec: int) -> str:
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m}:{s:02d}'

def hybrid_search(query: str, limit: int = 8, year_from: str = None, year_to: str = None):
    conn = sqlite3.connect(DB_PATH)
    conn.enable_load_extension(True)
    sqlite_vec.load(conn)
    conn.enable_load_extension(False)

    # 1. Vector search
    model = TextEmbedding(model_name=EMBED_MODEL)
    q_emb = list(model.embed([query]))[0].tolist()
    vec_rows = conn.execute(
        'SELECT chunk_id, distance FROM chunks_vec WHERE embedding MATCH ? AND k = 50 ORDER BY distance',
        (serialize_f32(q_emb),)
    ).fetchall()

    # 2. Keyword FTS5 search
    safe_q = ' '.join(w for w in query.replace('"', ' ').split() if w)
    fts_rows = []
    if safe_q:
        try:
            fts_rows = conn.execute(
                'SELECT rowid, bm25(chunks_fts) as score FROM chunks_fts WHERE chunks_fts MATCH ? ORDER BY score LIMIT 50',
                (safe_q,)
            ).fetchall()
        except sqlite3.OperationalError:
            pass

    # 3. Reciprocal Rank Fusion (RRF)
    scores = {}
    for rank, (cid, _) in enumerate(vec_rows, 1):
        scores[cid] = scores.get(cid, 0.0) + 1.0 / (60 + rank)
    for rank, (cid, _) in enumerate(fts_rows, 1):
        scores[cid] = scores.get(cid, 0.0) + 1.0 / (60 + rank)

    ranked_ids = sorted(scores.keys(), key=lambda k: scores[k], reverse=True)
    results = []
    for cid in ranked_ids:
        row = conn.execute('''
            SELECT c.id, c.video_id, v.title, v.date, c.start_sec, c.end_sec, c.source_url, v.audio_path, c.text
            FROM chunks c JOIN videos v ON c.video_id = v.video_id
            WHERE c.id = ?
        ''', (cid,)).fetchone()
        if not row:
            continue
        _, vid, title, date, s_sec, e_sec, src_url, audio_path, text = row
        if year_from and date and date[:4] < year_from:
            continue
        if year_to and date and date[:4] > year_to:
            continue
        results.append({
            'score': round(scores[cid], 5),
            'video_id': vid,
            'title': title,
            'date': date,
            'timestamp': f'{fmt_ts(s_sec)}-{fmt_ts(e_sec)}',
            'source_url': src_url,
            'audio_path': audio_path or None,
            'excerpt': text[:500] + ('...' if len(text) > 500 else '')
        })
        if len(results) >= limit:
            break
    return results

def main():
    p = argparse.ArgumentParser(description='Hybrid search over Charles Hoskinson AMA archive')
    p.add_argument('query', help='Natural language prompt or keywords')
    p.add_argument('-n', '--limit', type=int, default=8)
    p.add_argument('--year-from', type=str, default=None)
    p.add_argument('--year-to', type=str, default=None)
    p.add_argument('--json', action='store_true', dest='as_json')
    args = p.parse_args()

    res = hybrid_search(args.query, args.limit, args.year_from, args.year_to)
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
