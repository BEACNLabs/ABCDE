"""Keep the December 14 README examples executable through the public MCP guard."""

import csv
import gzip
import unittest
from contextlib import chdir
from decimal import Decimal
from pathlib import Path

from mcp_server.server import describe_table, list_tables, run_sql, starter_questions

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports/hosk-crossref/2026-12-14"


class IogExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with chdir(ROOT):
            assert any(t["name"] == "build_info" for t in list_tables()["tables"])
            assert describe_table("build_info")["columns"]
            cls.results = {}
            for key in starter_questions()["iog_examples"]:
                example = starter_questions(example=key)
                assert example["sql"] == (REPORT / "sql" / f"{key}.sql").read_text()
                result = run_sql(example["sql"])
                if "error" in result or result["truncated"]:
                    raise AssertionError(result)
                cls.results[key] = [
                    dict(zip(result["columns"], r)) for r in result["rows"]
                ]

    def test_names_and_scope(self):
        self.assertEqual(
            self.results.keys(),
            {"pools", "coinbase", "wallet_a", "three_dollars", "swap"},
        )
        self.assertIn("questions", starter_questions())
        self.assertIn("error", starter_questions("../README.md"))
        self.assertIn("error", run_sql("DELETE FROM seeds"))
        self.assertIn("error", run_sql("SELECT 1; SELECT 2"))

    def test_pool_payments(self):
        (row,) = self.results["pools"]
        self.assertEqual(
            (row["payment_outputs"], row["transactions"], row["utc_days"]),
            (311, 115, 51),
        )
        self.assertEqual(Decimal(row["gross_ada"]), Decimal("2194789685.009696"))
        self.assertEqual(
            Decimal(row["minimum_from_allocation_ada"]), Decimal("1946531513.536262")
        )

    def test_listing(self):
        payments = [r for r in self.results["coinbase"] if r["ada"] is not None]
        self.assertEqual(len(payments), 12)
        (hit,) = [r for r in payments if r["seconds_from_welcome"] == 380]
        self.assertEqual(Decimal(hit["ada"]), 100_000_000)
        self.assertEqual(Decimal(hit["day_ada"]), 190_000_000)
        self.assertEqual(Decimal(hit["four_day_ada"]), 486_564_896)
        self.assertTrue(
            hit["url"].endswith(
                "66ef37085849bd83c0f23e0517ac671c7c644de97faa43c4adaa9e8d190a8100"
            )
        )

    def test_wallet_a(self):
        cases = {r["test"]: r for r in self.results["wallet_a"]}
        self.assertEqual(len(cases), 4)
        with (REPORT / "data/funding.csv").open() as f:
            audit = {r["case"]: r for r in csv.DictReader(f)}
        for name, row in cases.items():
            self.assertEqual(
                Decimal(row["gross_ada"]), Decimal(audit[name]["selected_ada"])
            )
            self.assertEqual(
                Decimal(row["minimum_from_named_source_ada"]),
                Decimal(audit[name]["minimum_identified_ada"]),
            )
        a = cases["Genesis to hub D1"]
        self.assertEqual(a["outputs"], 357)
        self.assertEqual(round(Decimal(a["gross_ada"]), 2), Decimal(a["f27_ada"]))
        b = cases["Hub D1 to F26 first spends"]
        self.assertEqual(
            (b["outputs"], b["transactions"], b["recipients"]), (322, 322, 3)
        )
        self.assertEqual(
            Decimal(b["minimum_from_named_source_ada"]), Decimal("233817470.485493")
        )

    def test_price_minutes(self):
        above, later = self.results["three_dollars"]
        self.assertTrue(above["entire_minute_above_3"])
        self.assertEqual(
            (above["outputs"], above["distinct_minutes"], above["delay_seconds"]),
            (9, 9, 460),
        )
        self.assertEqual(Decimal(above["paid_ada"]), Decimal("9698928.518745"))
        self.assertEqual(Decimal(above["pair_volume_ada"]), Decimal("803746.72"))
        self.assertEqual((later["entire_minute_above_3"], later["outputs"]), (False, 1))

    def test_execution(self):
        wallet, pool = self.results["swap"]
        self.assertEqual(
            (wallet["spent_output"], wallet["fill_tx"]),
            (pool["spent_output"], pool["fill_tx"]),
        )
        self.assertEqual(pool["delay_seconds"], 13)
        self.assertEqual(Decimal(pool["net_ada"]), Decimal("14177.677089"))
        self.assertEqual(Decimal(wallet["net_usdm"]), 12000)

    def test_post_index(self):
        with gzip.open(REPORT / "data/reference-tags.csv.gz", "rt") as f:
            latest = {r["post"]: r for r in csv.DictReader(f)}
        with (ROOT / "data/hosk-x-posts/posts.csv").open() as f:
            earlier = list(csv.DictReader(f))
        self.assertEqual((len(latest), len(earlier)), (31612, 1588))
        added = removed = 0
        for r in earlier:
            n = latest[r["post_id"]]
            self.assertEqual(
                (n["utc"], n["quote"], n["repost"]),
                (
                    r["created_at_utc"][:19].replace("T", " "),
                    r["quoted_post_id"],
                    r["reposted_post_id"],
                ),
            )
            if r["reply_to_id"] != n["reply"]:
                self.assertFalse(r["reply_to_id"] and n["reply"])
                added += bool(n["reply"])
                removed += bool(r["reply_to_id"])
        self.assertEqual((added, removed), (26, 4))
