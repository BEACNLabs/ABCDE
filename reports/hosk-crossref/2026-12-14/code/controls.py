"""Independent receipt-to-payment lags, selected controls and total checks."""

from model import *
from media import stamp
from statistics import median


def controls():
    incoming = inbound(ordered, {H})
    assert len(incoming) == 112
    # Walk only later outputs returned to the same address. Once they leave the address, stop.
    roots = {ref(o): {ref(o)} for t, o in incoming}
    reachable = defaultdict(list)
    branches = {}
    for t in ordered:
        if not exclusive(t, {H}):
            continue
        used = set().union(*(roots.get(ref(i), set()) for i in t["inputs"]))
        assert used
        for o in raw_out(t):
            if addr(o) == H:
                roots[ref(o)] = used
            else:
                branches[ref(o)] = used
                for k in used:
                    reachable[k].append((t, o))
    rr = read(D / "hub-lineage.csv")
    assert len(rr) == len(branches) == 713
    for r in rr:
        q = (r["tx"], int(r["index"]))
        assert {h for h, n in branches[q]} == set(r["deposit_tx"].split("|"))
    data = []
    for t, o in incoming:
        g = reachable[ref(o)]
        assert g
        u, p = g[0]
        lag = u["tx_timestamp"] - t["tx_timestamp"]
        data.append(
            dict(
                **details(t, o),
                first_spend_utc=when(tx[sp[ref(o)]]),
                first_external_utc=when(u),
                first_external_tx=u["tx_hash"],
                first_external_ada=amount(value(p)),
                first_external_roots=len(branches[ref(p)]),
                possible_downstream_outputs=len(g),
                lag_s=lag,
                above_10m=value(o) >= 10**13,
                within_26m16s=lag <= 1576,
            )
        )
    save("hub-lags.csv", data)
    large = [r for r in data if r["above_10m"] and not r["tx"].startswith("acaaffc38")]
    assert len(large) == 40 and sum(r["lag_s"] <= 1576 for r in large) == 17
    assert median(r["lag_s"] for r in large) == 3178
    late = [r for r in large if r["utc"] >= "2021-04"]
    assert (
        len(late) == 11
        and median(r["lag_s"] for r in late) == 948
        and sum(r["within_26m16s"] for r in late) == 9
    )
    assert (
        len(
            {
                r["address"]
                for r in read(I / "last-transfers.csv")
                if r["stake"].startswith("stake1u8lzur")
            }
        )
        == 1
    )
    n = [
        v
        for v in read(I / "dollar-payments.csv")
        if v["all_prints_above_3"] == "True" and int(v["seconds_from_quote"]) > 0
    ]
    assert len(n) == 9 and sum(lovelace(r["ada"]) for r in n) == 9698928518745
    assert sum(Decimal(r["volume_on_pair"]) for r in n) == Decimal("803746.72")
    assert sum(Decimal(r["spend_volume_on_pair"]) for r in n) == Decimal("475927.22")
    assert (
        len(set(r["market_minute"] for r in n))
        == len(set(r["spend_market_minute"] for r in n))
        == 9
    )
    assert min(Decimal(r["low_usd"]) for r in n) == Decimal("3.0126") and min(
        Decimal(r["spend_low_usd"]) for r in n
    ) == Decimal("3.0125")
    assert all(
        len({addr(o) for o in tx[r["tx"]]["outputs"] if addr(o) != H}) == 1 for r in n
    )
    credited = defaultdict(Counter)
    for c in read(I / "funding-cuts.csv"):
        credited[c["case"]][c["network"]] += int(c["capacity_lovelace"])
    for c in read(I / "funding.csv"):
        k = credited[c["case"]]
        assert k["identified"] == lovelace(c["maximum_via_graph_ada"])
        assert lovelace(c["selected_ada"]) - k["outside"] == lovelace(
            c["minimum_identified_ada"]
        )
    assert len(credited) == 119
    print(
        "112 hub deposits, 713 individual payments, 119 pairs of cuts and two sets of nine price minutes verified"
    )


if __name__ == "__main__":
    controls()
