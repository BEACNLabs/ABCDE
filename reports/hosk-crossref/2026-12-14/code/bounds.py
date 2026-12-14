"""Capacity tests. Each selected output is a terminal within its own test."""

from model import *


def interval(seeds, targets, minimum=0, allow=None):
    """Maximum outside funding, then maximum identified input under the same boundaries.
    At any previously counted output, downstream reuse is classified as outside.
    Incoming amounts, refunds and withdrawals which cannot be traced count as outside too.
    """
    seed = refset(seeds)
    end = refset(targets)
    assert not seed & end and len(targets) == len(end)
    choices = {h for h, n in end}
    # Exact reachability pruning. Every unconnected input has the same effect as
    # an unrestricted external source, since it cannot carry any nominated output.
    latest = max(chronology(tx[h]) for h in choices)
    reached = set()
    live = [sp[q] for q in seed if q in sp]
    while live:
        h = live.pop()
        if h in reached or chronology(tx[h]) > latest:
            continue
        reached.add(h)
        for o in tx[h]["outputs"]:
            if value(o) >= minimum and ref(o) not in end and ref(o) in sp:
                live.append(sp[ref(o)])
    todo = list(sorted(choices))
    visited = set()
    cap = defaultdict(Counter)
    origin = Counter()
    while todo:
        h = todo.pop()
        if h in visited:
            continue
        visited.add(h)
        t = tx[h]
        # Koios may omit withdrawals on older captures. Credit the full missing value to the outside.
        credits = sum(int(w["amount"]) for w in wd(t)) + max(0, -int(t["deposit"] or 0))
        if residual(t) < 0:
            credits -= residual(t)
        if credits:
            cap["unknown"][h] += credits
        for i in t["inputs"]:
            v = value(i)
            q = ref(i)
            prev = q[0]
            if q in seed:
                origin[h] += v
            elif (
                q not in end
                and v >= minimum
                and prev in reached
                and (allow is None or prev in allow)
            ):
                assert value(outputs[q]) == v and addr(i) == addr(outputs[q])
                todo.append(prev)
                cap[prev][h] += v
            else:
                cap["unknown"][h] += v
    for o in targets:
        cap[o["tx_hash"]]["selected"] += value(o)
    total = sum(map(value, targets))
    outside, cut = max_other(cap)
    cap["unknown"] = origin
    maximum, upcut = max_other(cap)
    lower = total - outside
    assert 0 <= lower <= maximum <= total, (lower, maximum, total)
    return lower, maximum, visited, cut, upcut


def tracecases():
    seed = [outputs[R, 0]]
    p2021 = [o for t, o in cf if yr(t) == "2021"]
    start = [o for t, o in cf if exclusive(t, {S})]
    ch = [o for t, o in cf if key(o) in CD]
    january = [o for t, o in cf if day(t) == "2026-01-09"]
    src2021 = [o for o in start if day(tx[ref(o)[0]]) < "2022"]
    mar = [o for o in start if "2021-03-16" <= day(tx[ref(o)[0]]) <= "2021-03-19"]
    rr = [o for t, o in cf]
    outgo = [o for t, o in list(exit_rows(ordered, {H}))]
    cases = [
        ("Pool payments", seed, rr, 0),
        ("Pool payments 10M threshold", seed, rr, 10**13),
        ("2021 pool payments", seed, p2021, 0),
        ("February source 2021", seed, src2021, 0),
        ("100 community credentials", seed, ch, 0),
        ("Intermediary", seed, [o for o in start if key(o) == B], 0),
        (
            "Coinbase Pro notice day",
            seed,
            [o for o in mar if day(tx[ref(o)[0]]) == "2021-03-16"],
            0,
        ),
        ("Coinbase week March 16–19", seed, mar, 0),
        ("January 2026 pool exits", seed, january, 0),
        ("Hub outside payments", seed, outgo, 0),
    ]
    invoice = [
        o
        for a in auditrefs()
        if a["page"] in ("113", "114", "115", "116")
        for o in tx[a["tx"]]["outputs"]
        if key(o) == Y
    ]
    assert len(invoice) == 8 and sum(map(value, invoice)) == 24150000 * 10**6
    cases.extend(
        [
            ("Invoice to 500k", invoice, [pick("656f55c", V)], 0),
            ("Invoice to order input", invoice, [pick("d41bdf12", V)], 0),
            ("Invoice to Minswap order", invoice, [out(ORDER, 0)], 0),
            (
                "October 2023 large credit to payment",
                [pick("02c3a6b0", V)],
                [pick("e9a7ccb2", D5)],
                0,
            ),
            (
                "October 2023 large credit to WAV10",
                [pick("02c3a6b0", V)],
                [pick("b5040d14", W)],
                0,
            ),
            (
                "October 2023 payment to WAV10",
                [pick("e9a7ccb2", D5)],
                [pick("b5040d14", W)],
                0,
            ),
        ]
    )
    j = [o for t, o in exit_rows(ordered, CD) if key(o) == J]
    assert len(j) == 100
    three = [
        o
        for t, o in exit_rows(ordered, {J})
        if day(t) == "2022-03-02" and value(o) >= 10**12
    ]
    assert len(three) == 3
    cases += [
        ("Community receipts to three transfers", j, three, 0),
        ("Community original payments to three transfers", ch, three, 0),
    ]
    for n in ["2026-01-09", "2026-01-28", "all"]:
        selected = [
            o
            for t, o in exit_rows(ordered, {N})
            if key(o) in four and value(o) > 10**13 and (day(t) == n or n == "all")
        ]
        cases.append(("January payments " + n, january, selected, 0))
    return cases


def run(cases):
    res = []
    cuts = []
    sides = []
    for title, src, dst, minimum in cases:
        low, high, nodes, cut, upper = interval(src, dst, minimum)
        n = sum(map(value, dst))
        line = dict(
            case=title,
            source_ada=amount(sum(map(value, src))),
            selected_ada=amount(n),
            minimum_identified_ada=amount(low),
            maximum_via_graph_ada=amount(high),
            max_other_ada=amount(n - low),
            threshold_ada=amount(minimum),
            transactions=len(nodes),
        )
        for name, items in [("sources", src), ("targets", dst)]:
            for i in sorted(items, key=ref):
                sides.append(
                    dict(case=title, role=name, ref=uid(i), ada=amount(value(i)))
                )
        for name, c in [("outside", cut), ("identified", upper)]:
            for i in sorted(c, key=lambda e: (e["origin"], e["destination"])):
                cuts.append(dict(case=title, network=name, **i))
        res.append(line)
        print(title, amount(n), amount(low), amount(high), len(nodes), flush=True)
    save("funding.csv", res)
    save("funding-boundaries.csv", sides)
    save("funding-cuts.csv", cuts)


if __name__ == "__main__":
    run(tracecases())
