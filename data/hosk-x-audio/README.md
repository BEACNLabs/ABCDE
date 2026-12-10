# Public X Spaces and audio clip transcripts

The [recording index](index.csv) covers **50 X Spaces and three public X post clips**, with event dates from September 22, 2022 through November 23, 2026. The archive snapshot closed on **December 10, 2026 at 04:12:00 UTC**. It contains timestamped text for 45 Spaces and all three clips. Five further Spaces have source references and audio checksums.

| Recording group | Recordings | Timestamped snippets | Recorded hours |
|---|---:|---:|---:|
| Completed transcripts at the investigation cutoff, 03:43 UTC | 43 | 51,574 | 76.18 |
| Transcripts completed after 03:43 and by 04:12 UTC | 5 | 4,108 | 5.15 |
| Audio-only Spaces covered by the investigation’s separate audio supplement | 4 | 0 | 15.36 |
| Additional audio-only Space at 04:12 UTC | 1 | 0 | 3.85 |

The 48 transcripts contain **55,682 timestamped snippets**. Their source audio runs **81.33 hours**. Measuring each transcript through the end of its last snippet gives **81.24 hours**, including **76.10 hours** for the original 43 recordings. Trailing silence and audio beyond the last recognized words account for the different measures.

## Reading the index

- Each row links to the public Space or post. Native X metadata supplies the Space host or clip publisher, event timestamp and source ID. For Spaces, the event time is X’s release timestamp. For clips, the date is the source post timestamp. The separate creation time can precede the live event.
- Original post IDs and embedded media IDs differ on all three clips. Use the index’s `url_id` to find the post and `media_id` to identify the recording. The transcript’s `video_id` matches the index’s `source_id`.
- The `cutoff_group` column distinguishes the four rows of the table above. A later transcript can describe an earlier event. The coverage groups reflect when a transcript became available.
- Open a year directory and read `snippets`. Each start and duration is in seconds from the beginning of the recording. A snippet can contain transcription errors or a change of speaker. A host or clip publisher credit does not identify the person speaking at a given offset. Verify material quotations and attribution against the recording.
- Five references have no public transcript file. Four appear in the investigation’s audio supplement. The additional reference is [Mario Nawfal’s December 12, 2022 Space](https://x.com/i/spaces/1RDGlaObjkMJL). Each of these rows identifies the source recording and its duration.
- `published_sha256` authenticates the exact bytes of a transcript in this directory. `source_transcript_sha256` authenticates the source JSON before public preparation. For audio-only references, `audio_only_sha256` authenticates the archived audio bytes. The source hash and the published hash serve different purposes.

## Privacy and text preparation

The public JSON contains the source ID, title, event date, public X URL and timing/text of the snippets. Each recording retains its original offsets and snippet count. Text whitespace was normalized. Nearby passages were withheld when screening found possible personal contact details, credentials or recovery phrases, local paths, embedded links, or other sensitive identifiers. The public files mark **1,136 snippets in 29 recordings** with `[Passage omitted from the public transcript.]`. Each row records its omitted count. That marker is an editorial omission, never a quotation. Audio-only references contain no recording payload.

## Verify the published files

From this directory, the following command checks each published file against the index and verifies its source URL, source ID and snippet count.

```sh
python3 - <<'PY'
import csv
import hashlib
import json
from pathlib import Path

with Path("index.csv").open(newline="", encoding="utf-8") as index:
    for row in csv.DictReader(index):
        if not row["file_path"]:
            assert row["audio_only_sha256"] and row["snippet_count"] == "0"
            continue
        data = Path(row["file_path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["published_sha256"]
        recording = json.loads(data)
        assert recording["video_id"] == row["source_id"]
        assert recording["url"] == row["url"]
        assert len(recording["snippets"]) == int(row["snippet_count"])
PY
```
