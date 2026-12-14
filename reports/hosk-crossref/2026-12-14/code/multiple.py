"""Exact single-step minimum-p adjustment for the 36 broadcast-start windows."""

from match import *
from itertools import permutations
from math import prod


def adjust():
    # A test concerns a date, even when multiple payments follow the same start.
    groups = defaultdict(list)
    for day in get_days("2021-01-01", "2021-12-31"):
        groups[day[:7], dt.date.fromisoformat(day).weekday()].append(day)
    times = defaultdict(list)
    for q in read(I / "cross-reference.csv"):
        if q["scope"] == "POOLS" and q["utc"][:4] == "2021":
            times[q["utc"][:10]].append((stamp(q["utc"]), lovelace(q["ada"])))
    big = {d: sorted(rt) for d, rt in times.items() if sum(v for t, v in rt) >= 10**13}
    assert len(big) == 32
    tests = read(I / "show-windows.csv")
    starts = sorted(v["a"] for v in VS)

    def pattern(d, z):
        delay = stamp(z + " 00:00:00") - stamp(d + " 00:00:00")
        distances = []
        for t, v in big[d]:
            j = bisect_left(starts, t + delay)
            distances.append((t + delay - starts[j - 1] if j else 10**10, v))
        shortest = {
            "all": min(i for i, v in distances),
            "large individual": min(
                [i for i, v in distances if v >= 10**13] or [10**10]
            ),
            "first": distances[0][0],
        }
        return bytes(shortest[q["method"]] <= 60 * int(q["minutes"]) for q in tests)

    # One byte per test is sufficient for every possible total of 0 to 32.
    def pack(v):
        return int.from_bytes(v, "little")

    def unpack(i):
        return i.to_bytes(len(tests), "little")

    assignments = []
    observed = 0
    for dd in groups.values():
        active = sorted(d for d in dd if d in big)
        if not active:
            continue
        val = {(d, z): pack(pattern(d, z)) for d in active for z in dd}
        observed += sum(val[d, d] for d in active)
        rows = Counter(
            sum(val[d, z] for d, z in zip(active, a))
            for a in permutations(dd, len(active))
        )
        assignments.append(rows)
    assert list(unpack(observed)) == [int(q["hits"]) for q in tests]
    n = prod(map(lambda a: sum(a.values()), assignments))
    marginal = []
    for j, q in enumerate(tests):
        totals = Counter({0: 1})
        for rows in assignments:
            p = Counter()
            for code, count in rows.items():
                p[unpack(code)[j]] += count
            added = Counter()
            for i, old in totals.items():
                for k, v in p.items():
                    added[i + k] += old * v
            totals = added
        tails = [sum(ways for i, ways in totals.items() if i >= a) for a in range(34)]
        assert (
            tails[0] == n
            and abs(tails[int(q["hits"])] / n - float(q["upper_tail_unadjusted"]))
            < 0.000000051
        )
        marginal.append(tails)
    cutoff = min(x[i] for i, x in zip(unpack(observed), marginal))
    assert Fraction(cutoff, n) == Fraction(3, 160)
    limits = [next(i for i, v in enumerate(x) if v <= cutoff) for x in marginal]
    # Only distinguish patterns that can change the conclusion. Eliminate tests
    # whose attainable maximum never crosses their threshold, then combine duplicates.
    relevant = [j for j, k in enumerate(limits) if marginal[j][k]]
    print(
        "tests",
        len(relevant),
        "strata",
        len(assignments),
        "joint sizes",
        [len(a) for a in assignments],
        flush=True,
    )
    # Exact union count, with recursion on strata. Memoize equivalent partial totals.
    reduced = []
    for block in assignments:
        cur = Counter()
        for i, c in block.items():
            cur[tuple(unpack(i)[j] for j in relevant)] += c
        reduced.append(cur)
    reduced.sort(key=lambda a: -sum(max(x[j] for x in a) for j in range(len(relevant))))
    bounds = [
        tuple(
            sum(max(x[j] for x in a) for a in reduced[k:]) for j in range(len(relevant))
        )
        for k in range(len(reduced) + 1)
    ]
    remaining = [
        prod(sum(q.values()) for q in reduced[k:]) for k in range(len(reduced) + 1)
    ]

    @lru_cache(None)
    def visit(k, left):
        if not any(left):
            return 0
        if any(v < 0 for v in left):
            return remaining[k]
        count = 0
        for vec, ways in reduced[k].items():
            nxt = []
            for need, delta, reach in zip(left, vec, bounds[k + 1]):
                if need and delta >= need:
                    count += ways * remaining[k + 1]
                    break
                nxt.append(0 if not need or need - delta > reach else need - delta)
            else:
                count += ways * visit(k + 1, tuple(nxt))
        return count

    favorable = visit(0, tuple(limits[j] for j in relevant))
    print(
        "selection test",
        favorable,
        n,
        float(Fraction(favorable, n)),
        visit.cache_info(),
    )
    assert cutoff <= favorable <= min(n, sum(x[k] for x, k in zip(marginal, limits)))
    save(
        "show-selection.csv",
        [
            dict(
                method=q["method"],
                minutes=q["minutes"],
                observed=q["hits"],
                unadjusted=q["upper_tail_unadjusted"],
                observed_min_p=str(Fraction(cutoff, n)),
                hits_to_reach_min_p=lim if x[lim] else "unattainable",
                assignments_at_threshold=x[lim],
                assignments=n,
                assignments_any_at_threshold=favorable,
                family_p=round(favorable / n, 9),
            )
            for q, x, lim in zip(tests, marginal, limits)
        ],
    )


if __name__ == "__main__":
    adjust()
