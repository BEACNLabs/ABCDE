#!/usr/bin/env python3
"""
Cross-reference Charles Hoskinson AMA statements (hosk.db on abcde)
against large ADA bag movements in the local ABCDE forensic repo
and live/historical BEACN Koios data.
"""
import argparse
import csv
import json
import subprocess
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

ABCDE_DATA = Path("/home/ubuntudesktop/projects/abcde/data/small")
KOIOS_BASE = "https://koios.beacn.workers.dev/api/v1"


def parse_date(s: str):
    if not s:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(s[:19], fmt)
        except ValueError:
            continue
    return None


def load_onchain_events(min_ada: float = 1_000_000.0):
    events = []
    sources = [
        ("genesis_trail_payment_inputs.csv", "payment_time_utc", "payment_tx_hash", "input_lovelace", "payer", "genesis_payment_input"),
        ("genesis_trail_recipient_outputs.csv", "tx_time_utc", "tx_hash", "value_lovelace", "recipient_stake_address", "genesis_recipient_output"),
        ("iog_current_bag_depth14_current_utxos.csv", "block_time_utc", "tx_hash", "current_lovelace", "stake_address", "iog_depth14_utxo"),
    ]
    for fname, time_col, tx_col, val_col, addr_col, label in sources:
        path = ABCDE_DATA / fname
        if not path.exists():
            continue
        with path.open(newline="", encoding="utf-8", errors="ignore") as f:
            for row in csv.DictReader(f):
                try:
                    ada = float(row.get(val_col) or 0) / 1_000_000.0
                except ValueError:
                    continue
                if ada < min_ada:
                    continue
                dt = parse_date(row.get(time_col, ""))
                if not dt:
                    continue
                events.append({
                    "source": label,
                    "dt": dt,
                    "date": dt.strftime("%Y-%m-%d"),
                    "ada": round(ada, 2),
                    "tx_hash": row.get(tx_col, ""),
                    "address": row.get(addr_col, ""),
                })
    events.sort(key=lambda e: e["dt"])
    return events


def query_hosk(prompt: str, limit: int = 10, year_from: str = None, year_to: str = None):
    cmd = [
        "ssh", "-o", "ConnectTimeout=5", "-o", "BatchMode=yes", "abcde",
        f"/data/hosk-archive/.venv/bin/python /data/hosk-archive/scripts/query.py {json.dumps(prompt)} -n {limit} --json"
        + (f" --year-from {year_from}" if year_from else "")
        + (f" --year-to {year_to}" if year_to else "")
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def koios_post(endpoint: str, payload: dict):
    req = urllib.request.Request(
        f"{KOIOS_BASE}/{endpoint}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "hosk-crossref/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    p = argparse.ArgumentParser(description="Cross-reference Hoskinson AMA claims with ABCDE on-chain bag movements")
    p.add_argument("prompt", nargs="?", help="Search prompt for hosk.db")
    p.add_argument("-n", "--limit", type=int, default=8)
    p.add_argument("--window-days", type=int, default=14, help="Days before/after video date to match on-chain movements")
    p.add_argument("--min-ada", type=float, default=1_000_000.0, help="Minimum ADA movement size to include")
    p.add_argument("--year-from", type=str, default=None)
    p.add_argument("--year-to", type=str, default=None)
    p.add_argument("--koios-tx", type=str, default=None, help="Inspect a specific tx_hash via BEACN Koios")
    args = p.parse_args()

    if args.koios_tx:
        data = koios_post("tx_info", {"_tx_hashes": [args.koios_tx]})
        print(json.dumps(data, indent=2))
        return

    if not args.prompt:
        p.error("Provide a search prompt or --koios-tx")

    events = load_onchain_events(min_ada=args.min_ada)
    print(f"Loaded {len(events)} on-chain events >= {args.min_ada:,.0f} ADA from {ABCDE_DATA}\n")

    hits = query_hosk(args.prompt, limit=args.limit, year_from=args.year_from, year_to=args.year_to)
    window = timedelta(days=args.window_days)

    for i, h in enumerate(hits, 1):
        vdt = parse_date(h.get("date", ""))
        print(f"=== {i}. [{h.get('date')}] {h.get('title')} ({h.get('timestamp')}) ===")
        print(f"Video: {h.get('source_url')}")
        print(f"Quote: \"{h.get('excerpt')}\"")
        if vdt:
            nearby = [e for e in events if abs(e["dt"] - vdt) <= window]
            total_ada = sum(e["ada"] for e in nearby)
            print(f"On-chain movements within +/-{args.window_days}d (>= {args.min_ada:,.0f} ADA): {len(nearby)} txs, {total_ada:,.0f} ADA total")
            for e in nearby[:5]:
                delta = (e["dt"] - vdt).days
                sign = "+" if delta >= 0 else ""
                print(f"  - [{e['date']} ({sign}{delta}d)] {e['ada']:>14,.0f} ADA | {e['source']} | tx: {e['tx_hash'][:16]}...")
        print()


if __name__ == "__main__":
    main()
