"""Compare matched UTC clock times. Prices are exchange observations, not executions by a wallet."""

from markets import *
from media import stamp
from statistics import mean, median
from functools import lru_cache
from bisect import bisect_left


def windows():
    ref = read(I / "cross-reference.csv")
    selected = []
    count = Counter()
    for r in ref:
        if r["scope"] == "POOLS" and r["utc"].startswith("2021"):
            count[r["utc"][:10]] += lovelace(r["ada"])
    days = set()
    for r in ref:
        d = r["utc"][:10]
        if (
            r["scope"] == "POOLS"
            and d.startswith("2021")
            and d not in days
            and count[d] >= 10**13
        ):
            selected.append(
                (
                    "First pool payment on a 10M day",
                    r["utc"],
                    r["explorer"],
                    amount(count[d]),
                    True,
                )
            )
            days.add(d)
        if r["scope"] == "POOLS" and "2021-03-16" <= d <= "2021-03-19":
            selected.append(
                ("Coinbase week transfer", r["utc"], r["explorer"], r["ada"], False)
            )
    assert len(days) == 32
    selected.extend(
        [
            (
                "Coinbase Pro post",
                "2021-03-16 17:01:02",
                "https://www.coinbase.com/blog/cardano-ada-is-launching-on-coinbase-pro",
                "",
                False,
            ),
            (
                "Welcome post",
                "2021-03-16 17:35:15",
                "https://x.com/IOHK_Charles/status/1371877737040814080",
                "",
                False,
            ),
            (
                "Trading threshold",
                "2021-03-18 16:00:00",
                "https://www.coinbase.com/blog/cardano-ada-is-launching-on-coinbase-pro",
                "",
                False,
            ),
        ]
    )
    for title, h in [
        ("Community return", "88c41540"),
        ("October reward", "02c3a6b0"),
        ("September reward", "4df927"),
        ("October order", "3d8d6c5f"),
        ("October execution", "766f75bf"),
        ("Reverse order", "92dd6acd"),
        ("January collection", "f26d2aee"),
        ("January division", "4a2d1c8b"),
        ("January fourth payment", "48d484"),
    ]:
        rows = [r for r in ref + read(I / "order-legs.csv") if r["tx"].startswith(h)]
        assert rows, h
        selected.append((title, rows[0]["utc"], rows[0]["explorer"], "", False))
    return selected


def weekdays(z):
    return [
        z + i * 604800
        for i in range(-4, 5)
        if i and utc(z + i * 604800)[:7] == utc(z)[:7]
    ]


TIME = (-10080, -1440, -60, -15, -5, 0, 5, 15, 60, 1440, 10080)


def required():
    need = set()
    for _, t, _, _, matched in windows():
        base = stamp(t) // 60 * 60
        for z in [base] + (weekdays(base) if matched else []):
            for m in TIME:
                need.add(z + (m - 1) * 60)
    need.update(range(stamp("2021-03-16 15:00:00"), stamp("2021-03-16 20:01:00"), 60))
    return sorted(need)


def extract():
    need = required()
    files = read(I / "market-files.csv")
    data = defaultdict(dict)
    for r in files:
        s = r["symbol"]
        month = r["month"]
        f = local(s, month)
        assert sha(f.read_bytes()) == r["sha256"]
        wanted = {z for z in need if utc(z)[:7] == month}
        if not wanted:
            continue
        with zipfile.ZipFile(f) as z:
            assert len(z.namelist()) == 1
            for row in z.read(z.namelist()[0]).decode().splitlines():
                parts = row.split(",")
                if not parts[0].isnumeric():
                    continue
                t = int(parts[0]) // (1000000 if month >= "2025-01" else 1000)
                if t in wanted:
                    data[t][s] = parts[4]
                    if s == "ADAUSDT":
                        data[t].update(
                            open=parts[1],
                            high=parts[2],
                            low=parts[3],
                            ada_volume=parts[5],
                            trades=parts[8],
                        )
    vals = [
        dict(utc=utc(t), min_start=t, **data[t])
        for t in need
        if {"ADAUSDT", "BTCUSDT"} <= data[t].keys()
    ]
    save("spot-sample.csv", vals)
    print(
        "minute counts",
        len(need),
        len(vals),
        "missing",
        [utc(t) for t in need if not {"ADAUSDT", "BTCUSDT"} <= data[t].keys()][:9],
    )


def evaluate():
    data = {int(r["min_start"]): r for r in read(I / "spot-sample.csv")}
    rows = []
    allwin = []
    agg = defaultdict(list)

    def rate(start, end, k):
        if start not in data or end not in data:
            return None
        return (float(data[end][k]) / float(data[start][k]) - 1) * 100

    def fmt(x):
        return round(x, 6) if x is not None else ""

    for label, t, url, ada, matched in windows():
        z = stamp(t) // 60 * 60
        base = z - 60
        q = dict(
            event=label,
            utc=t,
            day_or_event_ada=ada,
            reference=url,
            prior_minute=utc(base),
            prior_close_usdt=data.get(base, {}).get("ADAUSDT", ""),
        )
        for horizon, m in [
            ("7d before", -10080),
            ("24h before", -1440),
            ("1h before", -60),
            ("5m before", -5),
            ("5m after", 5),
            ("15m after", 15),
            ("1h after", 60),
            ("24h after", 1440),
            ("7d after", 10080),
        ]:
            cases = []
            for j, p in enumerate([z] + (weekdays(z) if matched else [])):
                left, right = sorted([p - 60, p - 60 + m * 60])
                a, b = [rate(left, right, k) for k in ["ADAUSDT", "BTCUSDT"]]
                if a is None or b is None:
                    if not j:
                        q[horizon] = ""
                    continue
                if not j:
                    q[horizon] = fmt(a)
                cases.append((a, a - b))
                if matched:
                    allwin.append(
                        dict(
                            event=t,
                            window=horizon,
                            role="observed" if j == 0 else "comparison",
                            minute=utc(p),
                            start_minute=utc(left),
                            end_minute=utc(right),
                            ADA_pct=fmt(a),
                            BTC_pct=fmt(b),
                            difference_pp=fmt(a - b),
                        )
                    )
            if matched and len(cases) == 1 + len(weekdays(z)):
                a, d = cases[0]
                av = mean(x[0] for x in cases[1:])
                dv = mean(x[1] for x in cases[1:])
                agg[horizon].append((a, av, a - av, d, dv, d - dv))
        rows.append(q)
    save("market-windows.csv", sorted(rows, key=lambda r: r["utc"]))
    save("market-matched.csv", allwin)
    measures = []
    for h, values in agg.items():
        a, av, gap, d, dv, rel = zip(*values)
        measures.append(
            dict(
                window=h,
                complete_days=len(values),
                mean_ada_pct=fmt(mean(a)),
                matched_mean_pct=fmt(mean(av)),
                mean_gap_pp=fmt(mean(gap)),
                median_gap_pp=fmt(median(gap)),
                positive_gap_days=sum(i > 0 for i in gap),
                btc_adjusted_mean_gap_pp=fmt(mean(rel)),
                btc_adjusted_median_gap_pp=fmt(median(rel)),
            )
        )
        print(
            h,
            len(a),
            *[
                round(v, 3)
                for v in (mean(a), mean(av), median(gap), mean(rel), median(rel))
            ],
        )
    save("market-comparison.csv", measures)
    for r in rows:
        if (
            "post" in r["event"]
            or "execution" in r["event"]
            or r["utc"].startswith("2021-03-16")
        ):
            print(
                r["event"],
                r["utc"],
                r["prior_close_usdt"],
                r["5m after"],
                r["1h after"],
            )


if __name__ == "__main__":
    if "--extract" in sys.argv:
        extract()
    evaluate()
