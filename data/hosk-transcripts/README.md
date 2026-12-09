# Public Charles Hoskinson AMA Transcript Archive

Open-source, timestamped transcript archive of **707 public Charles Hoskinson AMA videos (2013–2026)** organized by year, built for reproducible AI search and on-chain cross-referencing with the `BEACNLabs/ABCDE` forensic datasets.

## Structure
* `index.csv` — Master index of all 707 transcripts (`date`, `video_id`, `title`, `source_status`, `url`, `file_path`, `snippets`).
* `catalog.json` — Public YouTube video ID catalog.
* `2013/` … `2026/` — Timestamped JSON transcripts (`{video_id, title, date, url, snippets: [{start, duration, text}]}`), each referencing its original public YouTube URL (`https://www.youtube.com/watch?v=<id>`).
* `deleted/` — Preserved Whisper transcript for `deleted_2026-12-08.json` (*originally posted on YouTube on 2026-12-08 and subsequently taken down; archived locally*).

## Reproducible Tooling
* `scripts/hosk/build_index.py` — Builds a local hybrid SQLite index (`FTS5` keyword + `sqlite-vec` vector embeddings via `fastembed` `BAAI/bge-small-en-v1.5`).
* `scripts/hosk/query.py` — Hybrid search CLI returning exact quotes and clickable `https://youtu.be/<id>?t=<sec>` source links.
* `scripts/hosk/map_payments.py` — Deduplicates large on-chain payment tranches from `data/small/`.
* `scripts/hosk/match_statements.py` — Cross-references AMA lead-up windows (`-14d` to `+3d`) against mapped on-chain payment dates.
* `reports/hosk-crossref/full_report.md` — Initial cross-reference report (2021 genesis tranches + 49 IOG depth-14 large UTXOs + BEACN Koios peak tx trace).

## Notes
* No copyrighted media files (`.opus`/`.mp4`) or credentials are stored in this repository.
* Every quote can be independently verified via its timestamped public source link.
