# Public Charles Hoskinson AMA Transcript Archive

Open-source, timestamped transcript archive of **707 public YouTube transcripts and one preserved transcript (2013–2026)** organized by year, built for reproducible AI search and on-chain cross-referencing with the `BEACNLabs/ABCDE` forensic datasets.

The [December 10 investigation](../../reports/hosk-crossref/2026-12-10/findings.md) adds [X Spaces](../hosk-x-audio/) and the [X post and reply index](../hosk-x-posts/). Its [claim register](../../reports/hosk-crossref/2026-12-10/claims.csv) links statements to dated evidence.

## Structure
* `index.csv` — Master index of all 708 transcripts (`date`, `video_id`, `title`, `source_status`, `url`, `file_path`, `snippets`).
* `catalog.json` — Public YouTube video ID catalog.
* `2013/` … `2026/` — Timestamped JSON transcripts (`{video_id, title, date, url, snippets: [{start, duration, text}]}`), each referencing its original public YouTube URL (`https://www.youtube.com/watch?v=<id>`).
* `deleted/` — Preserved Whisper transcript for `deleted_2026-12-08.json` (*originally posted on YouTube on 2026-12-08 and subsequently taken down; archived locally*).

## Reproducible Tooling
* `scripts/hosk/build_index.py` — Builds a local hybrid SQLite index (`FTS5` keyword + `sqlite-vec` vector embeddings via `fastembed` `BAAI/bge-small-en-v1.5`).
* `scripts/hosk/query.py` — Search CLI returning transcript excerpts, source links and offsets.
* `scripts/hosk/map_payments.py` — Deduplicates large on-chain payment tranches from `data/small/`.
* `scripts/hosk/match_statements.py` — Cross-references AMA lead-up windows (`-14d` to `+3d`) against mapped on-chain payment dates.
* `reports/hosk-crossref/full_report.md` — Initial cross-reference report (2021 genesis tranches + 49 IOG depth-14 large UTXOs + BEACN Koios peak tx trace).

## Notes
* No copyrighted media files (`.opus`/`.mp4`) or credentials are stored in this repository.
* YouTube links open at the chunk start. For X audio, open the native Space or clip and use the reported offset. For the removed YouTube video, the link opens the preserved timestamped transcript.

## Search a local checkout

From the repository root, create a private output directory and build the keyword index. The builder reads the YouTube and X-audio transcript directories. Python 3 and SQLite with FTS5 are sufficient for this offline search.

```sh
index_dir=$(mktemp -d)
python3 scripts/hosk/build_index.py --database "$index_dir/hosk.db" --keyword-only
python3 scripts/hosk/query.py --database "$index_dir/hosk.db" --year-from 2025 -n 5 --json treasury
```

Run the builder again against the same file to add newly available source IDs. Existing IDs retain their indexed text. To reindex revised transcripts, select a new database file. Use repeatable `--transcripts DIR` options to select specific input directories. To include vector search, install `sqlite-vec` and `fastembed` into a Python environment and build a separate database without `--keyword-only`. FastEmbed downloads the public `BAAI/bge-small-en-v1.5` model on first use.
