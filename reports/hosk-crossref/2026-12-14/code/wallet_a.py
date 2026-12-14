"""Join F26 and F27 by exact payment address. Labels never enter the funding calculation."""

from receipts import route_outputs
from model import (
    I,
    DS,
    H,
    R,
    Decimal,
    Counter,
    addr,
    amount,
    cf,
    details,
    exit_rows,
    key,
    ordered,
    out,
    outputs,
    raw_out,
    read,
    ref,
    refset,
    save,
    sp,
    tx,
    uid,
    value,
)


def f26_addresses():
    # Use complete payment addresses only. A related stake key alone is insufficient.
    findings = I.parents[3] / "findings"
    lines = (
        (findings / "F26_exchange_operator_chain_binance.md").read_text().splitlines()
    )
    names = {}
    for line in lines:
        if not line.startswith("| "):
            continue
        role, cell = (v.strip() for v in line.split("|")[1:3])
        address = cell.split()[0]
        if address.startswith(("DdzFF", "Ae2td", "addr1")):
            assert address not in names
            names[address] = role.split(" (")[0]
    assert len(names) == 10
    return names


def selections():
    """Reconstruct the two non-additive ledger views from the frozen transaction inputs."""
    names = f26_addresses()
    incoming = [(t, o) for t, o in exit_rows(ordered, {H}) if addr(o) == DS["D1"]]
    spends = {sp[ref(o)] for _, o in incoming}
    following = [
        (t, o)
        for t in ordered
        if t["tx_hash"] in spends
        for o in raw_out(t)
        if addr(o) in names
    ]
    return {"WALLET_A": incoming, "WALLET_A_NEXT": following}


def tests():
    f26 = f26_addresses()
    prior = I.parents[1] / "2026-12-10/receipts/f27/exact_totals.csv"
    (row,) = [
        r
        for r in read(prior)
        if r["entity"] == "Wallet A"
        and r["direction"] == "received"
        and r["counterparty"].startswith("hub ")
    ]
    a = row["address"]
    assert a == DS["D1"]
    payments = [o for _, o in exit_rows(ordered, {H}) if addr(o) == a]
    receipts = refset(payments)
    assert len(receipts) == len(payments) == 357
    assert {key(i) for o in payments for i in tx[ref(o)[0]]["inputs"]} == {
        row["counterparty"].split()[1]
    }
    assert Decimal(amount(sum(map(value, payments)))).quantize(
        Decimal("0.01")
    ) == Decimal(row["ada"])

    welcome = [o for _, o in route_outputs() if addr(o) == a]
    assert len(welcome) == 15 and refset(welcome) <= receipts
    welcome_spends = {sp[ref(o)] for o in welcome}
    all_spends = {sp[r] for r in receipts}
    assert len(welcome_spends) == 15 and len(all_spends) == 322

    # One row per matching OUTPUT, even when a transaction spends several receipts.
    later, rows = [], []
    for t in ordered:
        if t["tx_hash"] not in all_spends:
            continue
        inputs = [i for i in t["inputs"] if ref(i) in receipts]
        hits = [o for o in raw_out(t) if addr(o) in f26]
        assert len(hits) == 1
        o = hits[0]
        later.append(o)
        rows.append(
            dict(
                **details(t, o),
                f26_role=f26[addr(o)],
                hub_outputs="|".join(sorted(map(uid, inputs))),
                hub_input_ada=amount(sum(map(value, inputs))),
                other_inputs=len(t["inputs"]) - len(inputs),
                from_welcome_branch=t["tx_hash"] in welcome_spends,
            )
        )
    assert Counter(r["f26_role"] for r in rows) == {
        "Hot wallet 2": 311,
        "Hot wallet 3": 8,
        "Hot wallet 4": 3,
    }
    assert sum(len(r["hub_outputs"].split("|")) for r in rows) == 357
    save("wallet-a-spends.csv", rows)

    direct = [(t, o) for t, o in cf if addr(o) in f26]
    assert len(direct) == 6 and sum(value(o) for t, o in direct) == 4000003000000
    assert {f26[addr(o)] for t, o in direct} == {"IOHK-lineage deposit address"}
    save(
        "f26-direct.csv",
        [dict(**details(t, o), f26_role=f26[addr(o)]) for t, o in direct],
    )
    save("f26-addresses.csv", [dict(role=v, address=k) for k, v in f26.items()])

    march = [o for o in later if ref(o)[0] in welcome_spends]
    assert len(march) == 15 and {f26[addr(o)] for o in march} == {"Hot wallet 2"}
    assert all(
        r["utc"] < "2021-03-18 16:05:00" for r in rows if r["from_welcome_branch"]
    )
    day_one = [o for o in march if tx[ref(o)[0]]["tx_hash"].startswith("e0530c328")]
    assert len(day_one) == 1 and ref(day_one[0]) == ref(march[0])
    genesis = [outputs[R, 0]]
    start = [out("66ef3708", 0)]
    return [
        ("Genesis to six F26 direct payments", genesis, [o for t, o in direct], 0),
        ("Hub D1 to F26 first spends", payments, later, 0),
        ("Genesis to D1 first-spend F26 outputs", genesis, later, 0),
        ("Welcome 100M to first-spend F26 outputs", start, march, 0),
        ("Welcome 100M to March 16 first-spend F26 output", start, day_one, 0),
    ]
