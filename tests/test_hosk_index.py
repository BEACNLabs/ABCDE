import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts.hosk.build_index import PRESERVED_ID, PRESERVED_URL, build
from scripts.hosk.query import hybrid_search


class TranscriptIndexTest(unittest.TestCase):
    def test_native_sources_and_incremental_rebuild(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            year = root / "2025"
            year.mkdir()
            (root / "catalog.json").write_text("[]")
            database = root / "example.sqlite"
            clip_url = "https://x.com/media_provider/status/1234567"
            for video_id, url in [
                ("abcdefghijk", "https://www.youtube.com/watch?v=abcdefghijk"),
                ("x_9999", clip_url),
                (PRESERVED_ID, ""),
            ]:
                record = {
                    "video_id": video_id, "url": url, "date": "2025-10-01",
                    "snippets": [{"start": 2, "duration": 5, "text": "The treasury vote took place."}],
                }
                (year / f"{video_id}.json").write_text(json.dumps(record))
            build(database, [root], keyword_only=True)
            build(database, [root], keyword_only=True)
            with sqlite3.connect(database) as db:
                # Old indexes generated a YouTube link for every chunk.
                db.execute("UPDATE chunks SET source_url='https://youtu.be/wrong?t=0'")
            hits = hybrid_search("treasury", database=database)
            self.assertEqual(len(hits), 3)
            self.assertEqual({hit["source_url"] for hit in hits}, {
                "https://youtu.be/abcdefghijk?t=0", clip_url, PRESERVED_URL,
            })
            self.assertEqual(hybrid_search("treasury", year_to="2024", database=database), [])
            with self.assertRaisesRegex(ValueError, "different search mode"):
                build(database, [root], keyword_only=False)
            missing = root / "absent.sqlite"
            with self.assertRaises(sqlite3.OperationalError):
                hybrid_search("treasury", database=missing)
            self.assertFalse(missing.exists())
