"""Check temporal order, keep within-day bursts together and vary the price comparison."""

from match import *
from statistics import mean, median


def near():
    series = defaultdict(lambda: defaultdict(list))
    for q in read(I / "cross-reference.csv"):
        if q["scope"] in ["POOLS", "HUB", "POOL_OTHER", "OPERATIONS", "DEPOSIT"]:
            series[q["scope"]][q["utc"][:10]].append(
                (stamp(q["utc"]), lovelace(q["ada"]), q["tx"])
            )
    indexes = {
        k: [q["at"] for q in XS if k in q["topics"].split("|")] for k in PATTERNS
    }
    indexes["topics"] = sorted(
        set(x for k, p in indexes.items() if k != "sale_terms" for x in p)
    )
    indexes["broadcast_start"] = [v["a"] for v in SHOWS]
    indexes["original_or_reply"] = arrays(XS)
    stats = []
    details = []
    for name, amt, first, last in [
        ("POOLS", 0, "2021", "2022"),
        ("POOLS", 10, "2021", "2022"),
        ("POOL_OTHER", 10, "2021", "2022"),
        ("HUB", 0, "2021", "2022"),
        ("OPERATIONS", 1, "2023", "2026-12"),
        ("DEPOSIT", 1, "2025-12", "2026-12"),
    ]:
        days = {
            d: x
            for d, x in series[name].items()
            if first <= d < last and sum(a for _, a, _ in x) >= max(1, amt * 10**12)
        }
        for k, p in indexes.items():
            for hrs in [1, 6, 24]:
                duration = 3600 * hrs
                for side in ("before", "after"):

                    def hit(t):
                        return (
                            nearby(p, t - duration, t)
                            if side == "before"
                            else nearby(p, t + 1, t + duration + 1)
                        )

                    observed = 0
                    expected = 0
                    for d, x in days.items():
                        offsets = [c - x[0][0] for c in alternates(x[0][0])]
                        realized = [h for t, a, h in x if hit(t)]
                        comparison = [
                            utc(x[0][0] + c)[:10]
                            for c in offsets
                            if any(hit(t + c) for t, a, h in x)
                        ]
                        observed += int(bool(realized))
                        expected += len(comparison) / len(offsets)
                        if (realized or comparison) and k not in (
                            "original_or_reply",
                            "topics",
                        ):
                            details.append(
                                dict(
                                    scope=name,
                                    min_daily_millions=amt,
                                    day=d,
                                    post=k,
                                    side=side,
                                    hours=hrs,
                                    transactions=len(x),
                                    observed=int(bool(realized)),
                                    qualifying_tx="|".join(realized),
                                    comparison_hits="|".join(comparison),
                                    comparisons=len(offsets),
                                )
                            )
                    stats.append(
                        dict(
                            scope=name,
                            min_daily_millions=amt,
                            first=first,
                            end_exclusive=last,
                            topic=k,
                            post_relative_to_payment=side,
                            hours=hrs,
                            movement_days=len(days),
                            observed_days=observed,
                            other_same_weekdays=round(expected, 4),
                            gap=round(observed - expected, 4),
                        )
                    )
    save("ordered-windows.csv", stats)
    save("ordered-hits.csv", details)


def robustness():
    raw = read(I / "market-matched.csv")
    series = defaultdict(lambda: defaultdict(list))
    for r in raw:
        series[r["window"]][r["event"]].append(r)
    firsts = sorted(set(r["event"] for r in raw))
    dates = {z[:10] for z in firsts}
    active = {
        q["utc"] for q in read(I / "calendar.csv") if lovelace(q["POOLS_ada"]) > 0
    }
    spaced = []
    for t in firsts:
        if not spaced or stamp(t) - stamp(spaced[-1]) >= 7 * 86400:
            spaced.append(t)
    groups = {
        "all": firsts,
        "spaced 7d": spaced,
        "omit listing week": [
            t for t in firsts if not "2021-03-15" <= t[:10] <= "2021-03-21"
        ],
        "omit February": [t for t in firsts if t[5:7] != "02"],
        "omit March": [t for t in firsts if t[5:7] != "03"],
        "omit both": [t for t in firsts if t[5:7] not in ("02", "03")],
        "outside 10M dates": firsts,
        "outside payment dates": firsts,
    }
    metrics = []
    details = []
    for window, cases in series.items():
        for name, period in groups.items():
            exclude = (
                dates
                if name == "outside 10M dates"
                else active
                if name == "outside payment dates"
                else set()
            )
            z = []
            for t in period:
                c = cases[t]
                if len(c) != 1 + len(alternates(stamp(t))):
                    continue
                obs = next(r for r in c if r["role"] == "observed")
                refs = [
                    r
                    for r in c
                    if r["role"] != "observed" and r["minute"][:10] not in exclude
                ]
                if not refs:
                    continue
                val, rel = [float(obs[k]) for k in ["ADA_pct", "difference_pp"]]
                cf, dr = [
                    mean(float(r[k]) for r in refs)
                    for k in ["ADA_pct", "difference_pp"]
                ]
                z.append((val, cf, val - cf, rel - dr))
                if name == "all":
                    details.append(
                        dict(
                            event=t,
                            window=window,
                            ADA_pct=val,
                            ADA_mean_comparison=round(cf, 6),
                            gap_pp=round(val - cf, 6),
                            btc_adjusted_gap_pp=round(rel - dr, 6),
                            observed_down=val < 0,
                            weekday_count=len(refs),
                            spaced=t in spaced,
                        )
                    )
            a, b, g, r = zip(*z)
            metrics.append(
                dict(
                    window=window,
                    selection=name,
                    events=len(z),
                    observed_down=sum(v < 0 for v in a),
                    below_control=sum(v < 0 for v in g),
                    ADA_pct=round(mean(a), 5),
                    controls_pct=round(mean(b), 5),
                    mean_gap_pp=round(mean(g), 5),
                    median_gap_pp=round(median(g), 5),
                    BTC_adjusted_gap_pp=round(mean(r), 5),
                )
            )
    save("robustness.csv", metrics)
    save("day-gaps.csv", details)


if __name__ == "__main__":
    near()
    robustness()
