#!/usr/bin/env python3
"""
Step 2: For every mapped payment tranche in payment_timeline.json,
pull all Hoskinson AMA videos in the lead-up window (-14d to +3d) from hosk.db
on abcde and surface the most ambitious / forward-looking statements.
"""
import argparse
import json
import subprocess
from pathlib import Path

OUT_DIR = Path("/home/ubuntudesktop/projects/hosk-crossref")
TIMELINE = OUT_DIR / "payment_timeline.json"

DEFAULT_CLAIM_QUERY = (
    "roadmap timeline milestone launch partnership deal millions of users "
    "coming soon by the end of the year smart contracts DeFi Africa government"
)


def fetch_window_matches(start_date: str, end_date: str, query: str, limit: int = 5):
    py = f"""
import json, sqlite3, struct
import sqlite_vec
from fastembed import TextEmbedding

conn = sqlite3.connect('/data/hosk-archive/hosk.db')
conn.enable_load_extension(True)
sqlite_vec.load(conn)
conn.enable_load_extension(False)

vids = conn.execute(
    'SELECT video_id, title, date, url FROM videos WHERE date BETWEEN ? AND ? ORDER BY date',
    ({json.dumps(start_date)}, {json.dumps(end_date)})
).fetchall()

if not vids:
    print(json.dumps({{'videos': [], 'top_chunks': []}}))
    raise SystemExit(0)

vid_set = {{v[0] for v in vids}}
model = TextEmbedding(model_name='BAAI/bge-small-en-v1.5')
q_emb = list(model.embed([{json.dumps(query)}]))[0].tolist()
vec_blob = struct.pack(f'{{len(q_emb)}}f', *q_emb)

rows = conn.execute(
    'SELECT chunk_id, distance FROM chunks_vec WHERE embedding MATCH ? AND k = 400 ORDER BY distance',
    (vec_blob,)
).fetchall()

top = []
for cid, dist in rows:
    r = conn.execute(
        'SELECT c.video_id, v.title, v.date, c.start_sec, c.end_sec, c.source_url, c.text '
        'FROM chunks c JOIN videos v ON c.video_id = v.video_id WHERE c.id = ?',
        (cid,)
    ).fetchone()
    if r and r[0] in vid_set:
        top.append({{
            'video_id': r[0], 'title': r[1], 'date': r[2],
            'start_sec': r[3], 'end_sec': r[4], 'source_url': r[5],
            'excerpt': r[6][:450] + ('...' if len(r[6]) > 450 else '')
        }})
        if len(top) >= {limit}:
            break

print(json.dumps({{
    'videos': [{{'video_id': v[0], 'title': v[1], 'date': v[2], 'url': v[3]}} for v in vids],
    'top_chunks': top
}}))
"""
    res = subprocess.run(
        ["ssh", "-o", "ConnectTimeout=5", "-o", "BatchMode=yes", "abcde",
         "/data/hosk-archive/.venv/bin/python -"],
        input=py, capture_output=True, text=True, check=True
    )
    return json.loads(res.stdout)


def main():
    p = argparse.ArgumentParser(description="Match lead-up AMA statements to mapped payment tranches")
    p.add_argument("--category", default="genesis_payment", choices=["genesis_payment", "iog_depth14", "all"])
    p.add_argument("--query", default=DEFAULT_CLAIM_QUERY)
    p.add_argument("--limit", type=int, default=4, help="Top matching quotes per payment window")
    p.add_argument("--out", default=str(OUT_DIR / "leadup_report.md"))
    args = p.parse_args()

    records = json.loads(TIMELINE.read_text())
    if args.category != "all":
        records = [r for r in records if r["category"] == args.category]

    lines = [
        f"# Payment Lead-Up Statement Report ({args.category})",
        "",
        f"Generated from `payment_timeline.json` ({len(records)} events) × `hosk.db` (-14d to +3d lead-up windows).",
        "",
    ]

    for r in records:
        peak = " **[PEAK]**" if r.get("is_peak") else ""
        ratio = f" ({r['vs_median_ratio']}x median)" if r.get("vs_median_ratio") else ""
        lines.append(f"## {r['date']} — {r['ada']:,.0f} ADA{ratio}{peak}")
        lines.append(f"- **Tx:** `{r['tx_hash']}`")
        lines.append(f"- **Lead-up window:** `{r['lead_up_start']}` to `{r['lead_up_end']}`")

        data = fetch_window_matches(r["lead_up_start"], r["lead_up_end"], args.query, args.limit)
        vids = data["videos"]
        lines.append(f"- **AMAs in window:** {len(vids)}")
        for c in data["top_chunks"]:
            lines.append(f"  - **[{c['date']}] {c['title']}** — [Watch @ {c['start_sec']}s]({c['source_url']})")
            lines.append(f"    > \"{c['excerpt']}\"")
        lines.append("")

    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {args.out} ({len(records)} payment windows)")


if __name__ == "__main__":
    main()
