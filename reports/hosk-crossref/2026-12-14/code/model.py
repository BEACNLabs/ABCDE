"""Bounded ledger and original output provenance, integer amounts throughout."""

from sources import *

from funding import max_other

UTC = dt.timezone.utc


def chronology(t):
    return (t["block_height"], t["tx_block_index"], t["tx_hash"])


def raw_out(t):
    return sorted(t["outputs"], key=ref)


def wd(t):
    return t.get("withdrawals") or []


def debit(t):
    return int(t["fee"]) + int(t["deposit"] or 0) + int(t.get("treasury_donation") or 0)


def residual(t):
    return (
        sum(map(value, t["inputs"]))
        + sum(int(w["amount"]) for w in wd(t))
        - sum(map(value, t["outputs"]))
        - debit(t)
    )


def touches(o, keys):
    return key(o) in keys or addr(o) in keys


def disbursed(t, keys):
    return any(touches(i, keys) for i in t["inputs"]) or any(
        r["stake_addr"] in keys for r in wd(t)
    )


def exclusive(t, keys):
    return (
        disbursed(t, keys)
        and all(touches(i, keys) for i in t["inputs"])
        and all(w["stake_addr"] in keys for w in wd(t))
    )


def exit_rows(ts, keys, sole=True):
    for t in ts:
        if not (exclusive(t, keys) if sole else disbursed(t, keys)):
            continue
        for o in raw_out(t):
            if not touches(o, keys):
                yield t, o


def gross(rr):
    return sum(value(o) for t, o in rr)


def inbound(ts, keys):
    return [
        (t, o)
        for t in ts
        if not disbursed(t, keys)
        for o in raw_out(t)
        if touches(o, keys)
    ]


def grouping(rr, by):
    g = defaultdict(list)
    for t, o in rr:
        g[by(t, o)].append((t, o))
    return dict(sorted(g.items(), key=lambda q: -gross(q[1])))


def money(rr):
    return amount(gross(rr))


def day(t):
    return when(t)[:10]


def yr(t):
    return when(t)[:4]


def pad(s):
    return s[:13] + "…" + s[-5:]


def details(t, o):
    return dict(
        utc=when(t),
        ada=amount(value(o)),
        tx=t["tx_hash"],
        index=o["tx_index"],
        block=t["block_height"],
        stake=o["stake_addr"] or "",
        address=addr(o),
        explorer=link(t["tx_hash"]),
    )


def memberstakes(t):
    return {key(i) for i in t["inputs"]} | {w["stake_addr"] for w in wd(t)}


def refset(oo):
    return {ref(o) for o in oo}


def stake_groups(rr):
    return grouping(rr, lambda t, o: key(o))


def named(prefix):
    matches = [k for k in tx if k.startswith(prefix)]
    if len(matches) != 1:
        raise ValueError(prefix, len(matches))
    return tx[matches[0]]


def out(h, n):
    return outputs[(named(h)["tx_hash"], n)]


def pick(h, k):
    rr = [o for o in named(h)["outputs"] if key(o) == k or addr(o) == k]
    assert len(rr) == 1, (h, k)
    return rr[0]


def check_row(o):
    if ref(o) not in sp:
        return {}
    t = tx[sp[ref(o)]]
    return dict(
        spent_utc=when(t),
        spent_tx=t["tx_hash"],
        spent_inputs=len(t["inputs"]),
        spent_outputs=len(t["outputs"]),
        seconds=t["tx_timestamp"] - tx[o["tx_hash"]]["tx_timestamp"],
        spent_explorer=link(t["tx_hash"]),
    )


def track(o):
    fields = [
        "spent_utc",
        "spent_tx",
        "spent_inputs",
        "spent_outputs",
        "seconds",
        "spent_explorer",
    ]
    return dict.fromkeys(fields, "") | check_row(o)


def label(a):
    return ROLES.get(a, "community delegation batch" if a in CD else "other")


def payers(t):
    return "|".join(sorted({key(i) for i in t["inputs"]}))


def init():
    global tx, ordered, outputs, sp, POOL_TX, cf, cp, CD, four, more, ROLES, WW3
    tx = transactions()
    ordered = sorted(tx.values(), key=chronology)
    outputs = {ref(o): o for t in ordered for o in t["outputs"]}
    sp = index(tx)
    ph = pool_hashes()
    POOL_TX = [t for t in ordered if t["tx_hash"] in ph]
    assert len(ph) == len(POOL_TX)
    cf = list(exit_rows(POOL_TX, POOL))
    cp = list(exit_rows(POOL_TX, POOL, False))
    CD = batch(tx)
    four = jan_recipients(tx)
    more = jan_second(tx)
    WW3 = lookup(tx, "addr1v85h0hrt")
    ROLES = {
        VA: "IO payment address",
        ENTERPRISE: "April settlement address",
        S: "February IOGP reward",
        G: "Shared pool reward",
        O: "February IOGP owner",
        B: "Intermediary",
        M: "Monthly recipient",
        H: "Hub",
        F: "March 2023 operations",
        V: "IO address credential",
        Y: "IOI invoice credential",
        J: "March 2022 collector",
        U: "2020 operations link",
        A1: "February staging",
        FIRST: "2020 funder 1",
        SECOND: "2020 funder 2",
        OPS: "Pool registration payer",
        W: "WAV10 historical credential",
        C: "Relay C",
        L: "Relay L",
        N: "January 2026 receiver",
        WW: "October relay 1",
        WW2: "October relay 2",
        WW3: "October relay 3",
        TGT: "Invoice successor",
        TG2: "Invoice relay",
        KR: "Unverified exchange credential",
        K1: "2026 transfer route 1",
        K2: "2026 transfer route 2",
    } | {a: n for n, a in DS.items()}
    for a in sorted(four):
        ROLES[a] = "January recipient " + str(sorted(four).index(a) + 1)


@lru_cache(None)
def by_key():
    index_ = defaultdict(list)
    for t in ordered:
        seen = {k for o in t["inputs"] + t["outputs"] for k in (key(o), addr(o))} | {
            w["stake_addr"] for w in wd(t)
        }
        for k in seen:
            index_[k].append(t)
    return index_


def ids_for(keys):
    return sorted(
        {r["tx_hash"]: r for k in keys for r in by_key()[k]}.values(), key=chronology
    )


init()
