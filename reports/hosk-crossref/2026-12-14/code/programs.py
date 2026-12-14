"""Reproduce the 13 project paths from contract metadata and exact UTxO links."""

from model import *
from bounds import interval


def active():
    return walk(tx)


def project_outputs():
    return {
        k: [
            (t, next(i for i in t["outputs"] if key(i) in (Y, TGT)))
            for t, q in states
            if meta(t)["event"] == "withdraw"
        ]
        for k, states in active().items()
    }


def releases_by_year(y):
    return sorted(
        [
            o
            for k, r in project_outputs().items()
            if k.startswith("UTXO" if y == 25 else "CTW")
            for t, o in r
        ],
        key=lambda o: chronology(tx[o["tx_hash"]]),
    )


def title(x):
    return "".join(x) if isinstance(x, list) else x


def incoming(s):
    return next(i for i in s[0][0]["inputs"] if is_script(i))


def schedule():
    schedule = {r["tx"]: r for r in releases()}
    states = active()
    assert len(states) == 13
    ret = returns(tx)
    assert len(ret) == 3 and all(not x for x in status(ret).values())
    assert sum(map(value, ret)) == 4896174000000
    ends = [q[-1][1] for q in states.values() if q[-1][1]]
    assert len(ends) == 10 and not any(status(ends).values())
    payments = project_outputs()
    events = []
    summary = []
    payout = []
    refunds = []
    for k, rr in sorted(states.items()):
        first, original = rr[0]
        name = title(meta(first)["label"])
        src = incoming(rr)
        p = tx[src["tx_hash"]]
        if k.startswith("UTXO"):
            item = meta(p)["outputs"][str(src["tx_index"])]
            assert item["identifier"] == k
            name = title(item["label"])
        verify = {t["tx_hash"]: o for t, o in payments[k]}
        returned = 0
        previous = None
        for t, o in rr:
            m = meta(t)
            event = m["event"]
            h = t["tx_hash"]
            if previous:
                assert ref(previous) in refset(t["inputs"])
            paid = verify.get(h)
            reserve = next((z for z in t["outputs"] if z in ret), None)
            if reserve:
                returned += value(reserve)
                refunds.append(
                    dict(
                        project=k,
                        **details(t, reserve),
                        unspent=True,
                        description={
                            "18ed7552": "Acropolis MS5.10 to MS5.14",
                            "50f44b5f": "Tiered pricing MS15.1 to MS15.5",
                            "fd490d7e": "Hydra and Bitcoin Lightning integration",
                        }[h[:8]],
                    )
                )
            v = value(o) if o else 0
            stable = dollars(o) if o else 0
            if previous:
                assert dollars(previous) == stable + (dollars(paid) if paid else 0)
            if paid:
                assert len([i for i in t["outputs"] if key(i) in (Y, TGT)]) == 1
                assert key(paid) == (Y if k.startswith("UTXO") else TGT)
                if k.startswith("UTXO"):
                    r = schedule[h]
                    assert (
                        r["project"] == k
                        and r["contract"] == first["tx_hash"]
                        and lovelace(r["reported_ada"]) == value(paid)
                    )
                    assert r["reported_utc"].replace("T", " ")[:19] == when(t)
                payout.append(
                    dict(
                        project=k,
                        **details(t, paid),
                        usdcx=amount(dollars(paid)),
                        milestones="|".join(m["milestones"]),
                        contract=first["tx_hash"],
                        prior_state=uid(previous),
                        **track(paid),
                    )
                )
            events.append(
                dict(
                    project=k,
                    utc=when(t),
                    tx=h,
                    action=event,
                    incoming=uid(previous or src),
                    outgoing=uid(o) if o else "",
                    state_ada=amount(v),
                    state_usdcx=amount(stable),
                    payout_ada=amount(value(paid) if paid else 0),
                    payout_usdcx=amount(dollars(paid) if paid else 0),
                    to_reserve_ada=amount(value(reserve) if reserve else 0),
                    explorer=link(h),
                )
            )
            previous = o
        paid_ada = gross(payments[k])
        paid_stable = sum(dollars(o) for t, o in payments[k])
        remaining = value(previous) if previous else 0
        stable = dollars(previous) if previous else 0
        if not dollars(original):
            assert value(original) == paid_ada + remaining + returned
        assert dollars(original) == stable + paid_stable
        summary.append(
            dict(
                project=k,
                title=name,
                prior_input=uid(src),
                prior_value_ada=amount(value(src)),
                prior_usdcx=amount(dollars(src)),
                start=when(first),
                fund_tx=first["tx_hash"],
                initial_ada=amount(value(original)),
                initial_usdcx=amount(dollars(original)),
                events=len(rr),
                withdrawals=len(payments[k]),
                paid_ada=amount(paid_ada),
                paid_usdcx=amount(paid_stable),
                to_reserve_ada=amount(returned),
                remaining_ada=amount(remaining),
                remaining_usdcx=amount(stable),
                last=when(rr[-1][0]),
                last_action=meta(rr[-1][0])["event"],
                unspent_state=uid(previous) if previous else "",
                explorer=link(first["tx_hash"]),
            )
        )
    save("programs.csv", summary)
    for n, r in [
        ("program-events", events),
        ("contract-receipts", payout),
        ("scope-reductions", refunds),
    ]:
        save(n + ".csv", sorted(r, key=lambda q: (q["utc"], q["tx"], q["project"])))
    for year in (25, 26):
        ss = [
            z
            for z in summary
            if z["project"].startswith("UTXO" if year == 25 else "CTW")
        ]
        pp = releases_by_year(year)
        print(
            year,
            len(ss),
            len(pp),
            len(set(map(addr, pp))),
            len(set(sp[ref(i)] for i in pp if ref(i) in sp)),
            len([i for i in pp if ref(i) not in sp]),
        )
        print(
            "totals",
            [
                (f, amount(sum(lovelace(r[f]) for r in ss)))
                for f in (
                    "initial_ada",
                    "paid_ada",
                    "paid_usdcx",
                    "to_reserve_ada",
                    "remaining_ada",
                    "remaining_usdcx",
                )
            ],
        )
    print(
        "events",
        len(events),
        "withdrawals",
        len(payout),
        "milestones",
        sum(
            len(q["milestones"].split("|"))
            for q in payout
            if q["project"].startswith("UTXO")
        ),
    )


def remittances():
    deposit, shared = common(tx)
    rr = [(t, o) for t, o in exit_rows(ordered, {TGT}) if addr(o) == deposit]
    sweeps = []
    for t, o in rr:
        p = tx[sp[ref(o)]]
        z = pick(p["tx_hash"], shared)
        assert dollars(o) == dollars(z)
        sweeps.append(
            dict(
                **details(t, o),
                usdcx=amount(dollars(o)),
                **track(o),
                next_address=shared,
                next_index=z["tx_index"],
                next_ada=amount(value(z)),
                next_usdcx=amount(dollars(z)),
                next_spend=sp.get(ref(z), ""),
            )
        )
    save("shared-destination.csv", sweeps)
    print("to deposit", len(sweeps), money(rr), amount(sum(dollars(o) for t, o in rr)))
    print("paired settlement", sum(lovelace(r["next_ada"]) for r in sweeps))
    funding = []
    for k, states in sorted(active().items()):
        if not k.startswith("CTW"):
            continue
        src = incoming(states)
        p = tx[src["tx_hash"]]
        linked = [i for i in p["inputs"] if addr(i) == shared]
        funding.append(
            dict(
                project=k,
                **details(p, src),
                usdcx=amount(dollars(src)),
                shared_address=shared,
                shared_inputs=len(linked),
                shared_input_ada=amount(sum(map(value, linked))),
                shared_input_usdcx=amount(sum(dollars(o) for o in linked)),
                other_inputs=len(p["inputs"]) - len(linked),
                fund_tx=states[0][0]["tx_hash"],
            )
        )
    assert sum(bool(r["shared_inputs"]) for r in funding) == 6
    save("shared-inputs.csv", funding)


def tests():
    a = releases_by_year(25)
    b = releases_by_year(26)
    out1 = [pick("76d76da9", F)]
    out2 = [pick("fd63058d", N)]
    into = [o for t, o in exit_rows(ordered, {Y}) if key(o) == TGT]
    pay = [o for t, o in exit_rows(ordered, {TGT}) if key(o) == TG2]
    janout = [
        o for t, o in exit_rows(ordered, {N}) if key(o) in four and value(o) > 10**13
    ]
    first = [
        q[0][1]
        for k, q in active().items()
        if k in ("CTW-26-0001", "CTW-26-0002", "CTW-26-0006")
    ]
    return [
        (n, i, o, 0)
        for n, i, o in [
            ("Engineering to 10M", a, out1),
            ("Engineering to 19M", a, out2),
            ("Engineering to January 212M", a, janout),
            ("Engineering to successor", a, into),
            ("Engineering to deposit", a, pay),
            ("2026 awards to deposit", b, pay),
            ("Both awards to deposit", a + b, pay),
            ("Engineering to July 2026 projects", a, first),
            ("Engineering to deposit and January", a, pay + janout),
        ]
    ]


if __name__ == "__main__":
    schedule()
    remittances()
    for n, i, o, u in tests():
        print(n, *[amount(z) for z in interval(i, o)[:2]])
