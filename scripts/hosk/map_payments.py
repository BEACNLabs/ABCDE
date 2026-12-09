#!/usr/bin/env python3
"""
Step 1: Map and deduplicate all large on-chain payment / bag-movement events
from the local ABCDE forensic dataset into a clean chronological timeline
ready for matching against Hoskinson AMA lead-up windows (-14d to +3d).
"""
import csv
import json
import statistics
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

ABCDE_DATA = Path("/home/ubuntudesktop/projects/abcde/data/small")
OUT_DIR = Path("/home/ubuntudesktop/projects/hosk-crossref")


def parse_dt(s: str):
    if not s:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(s[:19], fmt)
        except ValueError:
            continue
    return None


def main():
    # Deduplicate by (source_group, tx_hash) so input+output of the same tx aren't double-counted
    tx_map = {}

    # 1. Genesis trail payment inputs (primary payment outflow records)
    p1 = ABCDE_DATA / "genesis_trail_payment_inputs.csv"
    if p1.exists():
        with p1.open(newline="", encoding="utf-8", errors="ignore") as f:
            for r in csv.DictReader(f):
                tx = r.get("payment_tx_hash", "").strip()
                dt = parse_dt(r.get("payment_time_utc", ""))
                ada = float(r.get("input_lovelace") or 0) / 1e6
                if not tx or not dt or ada < 100_000:
                    continue
                key = ("genesis_payment", tx)
                if key not in tx_map:
                    tx_map[key] = {
                        "category": "genesis_payment",
                        "tx_hash": tx,
                        "timestamp_utc": dt.strftime("%Y-%m-%d %H:%M:%S"),
                        "date": dt.strftime("%Y-%m-%d"),
                        "ada": 0.0,
                        "actors": set(),
                    }
                tx_map[key]["ada"] += ada
                if r.get("payer"):
                    tx_map[key]["actors"].add(r["payer"])

    # 2. IOG depth-14 current UTXO movements (>= 500k ADA)
    p2 = ABCDE_DATA / "iog_current_bag_depth14_current_utxos.csv"
    if p2.exists():
        with p2.open(newline="", encoding="utf-8", errors="ignore") as f:
            for r in csv.DictReader(f):
                tx = r.get("tx_hash", "").strip()
                dt = parse_dt(r.get("block_time_utc", ""))
                ada = float(r.get("current_lovelace") or 0) / 1e6
                if not tx or not dt or ada < 500_000:
                    continue
                key = ("iog_depth14", tx)
                if key not in tx_map:
                    tx_map[key] = {
                        "category": "iog_depth14",
                        "tx_hash": tx,
                        "timestamp_utc": dt.strftime("%Y-%m-%d %H:%M:%S"),
                        "date": dt.strftime("%Y-%m-%d"),
                        "ada": 0.0,
                        "actors": set(),
                    }
                tx_map[key]["ada"] += ada
                if r.get("stake_address"):
                    tx_map[key]["actors"].add(r["stake_address"])

    records = []
    for rec in tx_map.values():
        dt = parse_dt(rec["timestamp_utc"])
        rec["ada"] = round(rec["ada"], 2)
        rec["actors"] = sorted(rec["actors"])
        rec["lead_up_start"] = (dt - timedelta(days=14)).strftime("%Y-%m-%d")
        rec["lead_up_end"] = (dt + timedelta(days=3)).strftime("%Y-%m-%d")
        records.append(rec)

    records.sort(key=lambda x: x["timestamp_utc"])

    # Compute baseline for genesis_payment tranches
    gen_adas = [r["ada"] for r in records if r["category"] == "genesis_payment"]
    gen_med = statistics.median(gen_adas) if gen_adas else 0.0
    for r in records:
        if r["category"] == "genesis_payment" and gen_med > 0:
            r["vs_median_ratio"] = round(r["ada"] / gen_med, 2)
            r["is_peak"] = r["ada"] >= gen_med * 1.3
        else:
            r["vs_median_ratio"] = None
            r["is_peak"] = False

    (OUT_DIR / "payment_timeline.json").write_text(json.dumps(records, indent=2))
    with (OUT_DIR / "payment_timeline.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "timestamp_utc", "category", "ada", "vs_median_ratio", "is_peak", "lead_up_start", "lead_up_end", "tx_hash"])
        for r in records:
            w.writerow([r["date"], r["timestamp_utc"], r["category"], r["ada"], r["vs_median_ratio"] or "", r["is_peak"], r["lead_up_start"], r["lead_up_end"], r["tx_hash"]])

    print(f"Mapped {len(records)} deduplicated large on-chain events -> payment_timeline.json / .csv")
    print(f"\n=== GENESIS PAYMENT TRANCHES ({len(gen_adas)} txs, median: {gen_med:,.0f} ADA) ===")
    for r in [x for x in records if x["category"] == "genesis_payment"]:
        flag = "  <-- PEAK" if r["is_peak"] else ""
        print(f"  {r['date']} | {r['ada']:>14,.0f} ADA ({r['vs_median_ratio']:.2f}x med) | lead-up: {r['lead_up_start']}..{r['lead_up_end']} | tx: {r['tx_hash'][:16]}...{flag}")

    iog_recs = [x for x in records if x["category"] == "iog_depth14"]
    by_year = defaultdict(lambda: {"count": 0, "ada": 0.0})
    for r in iog_recs:
        y = r["date"][:4]
        by_year[y]["count"] += 1
        by_year[y]["ada"] += r["ada"]
    print(f"\n=== IOG DEPTH-14 LARGE UTXOs (>=500k ADA: {len(iog_recs)} txs) ===")
    for y in sorted(by_year):
        print(f"  {y}: {by_year[y]['count']:>3} txs | {by_year[y]['ada']:>15,.0f} ADA")


if __name__ == "__main__":
    main()
