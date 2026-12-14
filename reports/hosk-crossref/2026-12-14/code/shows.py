"""Exact within-month and weekday randomization of payment-day schedules, preserving bursts."""

from match import *
from itertools import permutations


def test():
    days = get_days("2021-01-01", "2021-12-31")
    slots = defaultdict(list)
    for d in days:
        slots[d[:7], dt.date.fromisoformat(d).weekday()].append(d)
    grouped = defaultdict(list)
    for r in read(I / "cross-reference.csv"):
        if r["scope"] == "POOLS" and r["utc"][:4] == "2021":
            grouped[r["utc"][:10]].append(r)
    big = {
        d: r for d, r in grouped.items() if sum(lovelace(i["ada"]) for i in r) >= 10**13
    }
    assert len(big) == 32
    starts = sorted(v["a"] for v in VS)

    def count(d, z, time, mode):
        shift = stamp(z + " 00:00:00") - stamp(d + " 00:00:00")
        rows = big[d]
        if mode == "first":
            rows = rows[:1]
        if mode == "large individual":
            rows = [r for r in rows if lovelace(r["ada"]) >= 10**13]
        return int(
            any(
                nearby(starts, x - time, x)
                for x in (stamp(r["utc"]) + shift for r in rows)
            )
        )

    rr = []
    pairs = []
    for mode in ("all", "large individual", "first"):
        for minutes in [5, 10, 15, 30, 45, 60, 90, 120, 180, 360, 720, 1440]:
            hits = {
                (d, z): count(d, z, minutes * 60, mode)
                for dd in slots.values()
                for d in dd
                if d in big
                for z in dd
            }
            observed = sum(hits[d, d] for d in big)
            compare = sum(
                sum(hits[d, z] for z in dd if d != z) / (len(dd) - 1)
                for dd in slots.values()
                for d in dd
                if d in big
            )
            law = {0: Fraction(1)}
            for dd in slots.values():
                active = [d for d in dd if d in big]
                if not active:
                    continue
                p = Counter(
                    sum(hits[d, z] for d, z in zip(active, subset))
                    for subset in permutations(dd, len(active))
                )
                n = sum(p.values())
                combination = defaultdict(Fraction)
                for a, u in law.items():
                    for b, v in p.items():
                        combination[a + b] += u * Fraction(v, n)
                law = combination
            assert sum(law.values()) == 1
            rr.append(
                dict(
                    method=mode,
                    minutes=minutes,
                    hits=observed,
                    alternative_mean=round(compare, 5),
                    conditional_mean=round(
                        float(sum(i * v for i, v in law.items())), 5
                    ),
                    conditional_max=max(law),
                    upper_tail_unadjusted=round(
                        float(sum(v for i, v in law.items() if i >= observed)), 7
                    ),
                )
            )
    for d, rows in big.items():
        for r in rows:
            ts = stamp(r["utc"])
            for v in VS:
                if not 0 < ts - v["a"] <= 3600:
                    continue
                pairs.append(
                    dict(
                        start=v["start"],
                        end=v["end"],
                        end_source=v["method"],
                        broadcast=v["title"],
                        url=v["url"],
                        payment=r["utc"],
                        ada=r["ada"],
                        since_start_s=ts - v["a"],
                        after_end_s=ts - v["b"],
                        during=ts < v["b"],
                        tx=r["tx"],
                        explorer=r["explorer"],
                    )
                )
    assert len(pairs) == 5 and len({q["payment"][:10] for q in pairs}) == 4
    save("show-starts.csv", pairs)
    save("show-windows.csv", rr)


if __name__ == "__main__":
    test()
