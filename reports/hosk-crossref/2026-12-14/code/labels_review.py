"""Label checks distinguish whole addresses from stake credentials and change."""

from model import *
from depth_flow import validate
from bounds import interval


def tags():
    return {r["key"]: r["label"] for r in read(I / "label-keys.csv")}


def check():
    ab = tags()
    validate(tx)
    out = []
    stats = Counter()
    for q in candidates():
        o = outputs[q["tx"], int(q["index"])]
        t = tx[q["tx"]]
        assert (
            value(o) == lovelace(q["ada"])
            and addr(o) == q["address"]
            and (o["stake_addr"] or "") == q["stake"]
        )
        matched = addr(o) if addr(o) in ab else key(o)
        assert q["matched_key"] == matched and ab[matched] == q["label"]
        same = sum(1 for i in t["inputs"] if touches(i, {matched}))
        out.append(
            dict(
                **q,
                input_count=len(t["inputs"]),
                inputs_same_key=same,
                match="payment address" if matched == addr(o) else "stake only",
                explorer=link(q["tx"]),
            )
        )
        stats[(q["label"], "same input" if same else "no same input")] += value(o)
    save("exchange-screen.csv", out)
    print("label amounts", [(k, amount(v)) for k, v in stats.items()])
    scopes = {
        "Pool": POOL,
        "Operating address": {VA},
        "Other operating": {F},
        "Invoice": {Y},
        "Next": {TGT},
        "Collector": {J},
        "Receiver": {N},
        "Jan recipients": four,
        "Hub": {H},
        "Monthly": {M},
        "First intermediary": {B},
        "2020 operating": {U},
        "Registration payer": {OPS},
        "Delegations": CD,
        "Feb-Mar recipients": set(pair(tx)),
        "L and C": {L, C},
        "Shared deposit and sweeps": {TG2},
        "Four large recipients": {DS["D" + str(j)] for j in range(1, 5)},
    }
    seen = defaultdict(list)
    for s, keys in scopes.items():
        for t, o in exit_rows(ordered, keys):
            target = addr(o) if addr(o) in ab else key(o)
            if target not in ab:
                continue
            seen[s].append(
                dict(
                    scope=s,
                    **details(t, o),
                    matched_key=target,
                    tag=ab[target],
                    match="payment address" if addr(o) == target else "stake only",
                    **track(o),
                )
            )
    save("direct-labels.csv", [r for g in seen.values() for r in g])
    print(
        "other matches",
        [
            (s, len(g), amount(sum(lovelace(z["ada"]) for z in g)))
            for s, g in seen.items()
        ],
    )
    print(
        "identified",
        len([z for g in seen.values() for z in g if z["match"] == "payment address"]),
    )
    for z in ("Coinbase", "Kraken", "KuCoin"):
        rr = [r for r in out if r["label"] == z]
        print(
            z,
            len(rr),
            sum(r["inputs_same_key"] > 0 for r in rr),
            rr[0]["utc"],
            rr[-1]["utc"],
        )
    ga = [
        r
        for v in ["Operating address", "Other operating", "Collector"]
        for r in seen[v]
    ]
    print(
        "subset",
        len(ga),
        amount(sum(lovelace(r["ada"]) for r in ga)),
        min(r["utc"] for r in ga),
        max(r["utc"] for r in ga),
    )


def check_cohort():
    rows = original()
    allinfo = info({r["stake"] for r in rows})
    oo = [outputs[r["tx"], int(r["index"])] for r in rows]
    check = status(oo)
    by = defaultdict(list)
    for r, o in zip(rows, oo):
        assert key(o) == r["stake"] and lovelace(r["ada"]) == value(o)
        if ref(o) in sp:
            assert check[ref(o)]
        by[r["stake"]].append((r, o))
    groups = []
    for a, g in sorted(by.items()):
        ex = allinfo[a]
        total = sum(value(o) for r, o in g)
        r = g[0][0]
        groups.append(
            dict(
                stake=a,
                old_claim=r["reported_ada"],
                located_ada=amount(total),
                difference_ada=amount(lovelace(r["reported_ada"]) - total),
                outputs=len(g),
                spent=sum(check[ref(o)] for r, o in g),
                same_unspent_ada=amount(
                    sum(value(o) for r, o in g if not check[ref(o)])
                ),
                full_credential_balance_ada=amount(ex["total_balance"]),
                pool_role=a in POOL,
            )
        )
    save("cohort-check.csv", groups)
    save(
        "cohort-status.csv",
        [dict(**r, spent=check[ref(o)], **track(o)) for r, o in zip(rows, oo)],
    )
    for field in [
        "old_claim",
        "located_ada",
        "difference_ada",
        "same_unspent_ada",
        "full_credential_balance_ada",
    ]:
        print(field, amount(sum(lovelace(r[field]) for r in groups)))
    print("spent", sum(check.values()), sum(ref(o) in sp for o in oo))


def tests():
    dd = {r["label"] for r in candidates()}
    return [
        (
            "Ledger subset to " + a,
            [outputs[R, 0]],
            [
                outputs[r["tx"], int(r["index"])]
                for r in candidates()
                if r["label"] == a
            ],
            0,
        )
        for a in sorted(dd)
    ]


if __name__ == "__main__":
    check()
    check_cohort()
    for n, a, b, l in tests():
        print(n, [amount(k) for k in interval(a, b)[:2]])
