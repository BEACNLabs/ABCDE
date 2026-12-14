"""Historical certificates, matched outputs, delegation paths and shared setup payments."""

from model import *
from bounds import interval
from functools import lru_cache

WAVE_LABEL = pool_set()
UPDATES = sorted(extended_records(), key=lambda q: q["block_time"])


def associated(k, r):
    return k in (r.get("owners") or []) or k == r["reward_addr"]


def match_pool(t, o):
    r = [
        a
        for a in UPDATES
        if associated(key(o), a) and a["update_type"] == "registration"
    ]
    if not r:
        return None
    before = [a for a in r if a["block_time"] <= t["tx_timestamp"]]
    q = before[-1] if before else r[0]
    p = q["pool_id_bech32"]
    ep = t["epoch_no"]
    applied = [
        a
        for a in UPDATES
        if a["pool_id_bech32"] == p
        and a["block_time"] <= t["tx_timestamp"]
        and (
            a["active_epoch_no"]
            if a["update_type"] == "registration"
            else a["retiring_epoch"]
        )
        <= ep
    ]
    if not before:
        state = "later only"
    elif (
        applied
        and applied[-1]["update_type"] == "registration"
        and associated(key(o), applied[-1])
    ):
        state = "active certificate"
    elif q["active_epoch_no"] > ep:
        state = "filed before effective epoch"
    else:
        state = "earlier only"
    return dict(
        pool_label=WAVE_LABEL[p],
        pool=p,
        relation=state,
        certificate=q["tx_hash"],
        certificate_utc=utc(q["block_time"]),
        first_role=utc(r[0]["block_time"]),
        effective_epoch=q["active_epoch_no"],
        transaction_epoch=ep,
    )


def rows_to_pools():
    for scope, keys in [
        ("relay pair", {L, C}),
        ("January receiver", {N}),
        ("2023 payment address", {VA}),
        ("related operating credential", {F}),
        ("pool credentials", POOL),
    ]:
        for t, o in exit_rows(ordered, keys):
            a = match_pool(t, o)
            if a:
                yield scope, t, o, a


def payments():
    rr = []
    summary = Counter()
    cnt = Counter()
    for s, t, o, a in rows_to_pools():
        rr.append(dict(scope=s, **details(t, o), **a, **track(o)))
        summary[s, a["relation"]] += value(o)
        cnt[s, a["relation"]] += 1
    save("staking-destinations.csv", rr)
    print("staking links", [(k, cnt[k], amount(v)) for k, v in summary.items()])


def certificates():
    rr = rows()
    assert len(rr) == 40932 and len({r["pool_id_bech32"] for r in rr}) == 6180
    assert len(linked(rr)) == len(P) == 61
    assert {(r["pool_id_bech32"], r["tx_hash"]) for r in P} == {
        (r["pool_id_bech32"], r["tx_hash"]) for r in linked(rr)
    }
    good = {
        r[k]
        for r in read(I / "pools.csv")
        if r["file_checked"] == "True"
        for k in ["owner", "reward"]
    }
    assert refset(o for t, o in exit_rows(ordered, good)) == refset(o for t, o in cf)
    print("hash-verified subset", len(good))
    cc = []
    fund = []
    for r in UPDATES:
        t = tx[r["tx_hash"]]
        p = r["pool_id_bech32"]
        role = "pool_update" if r["update_type"] == "registration" else "pool_retire"
        c = next(
            q["info"]
            for q in t["certificates"]
            if q["type"] == role and q["info"]["pool_id_bech32"] == p
        )
        if role == "pool_update":
            assert all(
                c[f] == r[f] for f in ("meta_url", "owners", "reward_addr", "meta_hash")
            )
        f = I / "pool-files" / ((r["meta_hash"] or "-") + ".json")
        ok = (
            f.is_file()
            and hashlib.blake2b(f.read_bytes(), digest_size=32).hexdigest()
            == r["meta_hash"]
        )
        cc.append(
            dict(
                utc=when(t),
                pool_label=WAVE_LABEL[p],
                kind=role,
                tx=r["tx_hash"],
                pool=p,
                owner="|".join(r["owners"] or []),
                reward=r["reward_addr"] or "",
                metadata=r["meta_url"] or "",
                blake2b_256=r["meta_hash"] or "",
                digest_verified=ok,
                effective_epoch=r["active_epoch_no"]
                if role == "pool_update"
                else r["retiring_epoch"],
                explorer=link(r["tx_hash"]),
            )
        )
    for q in sorted(P + UPDATES, key=lambda r: (r["block_time"], r["pool_id_bech32"])):
        if q["update_type"] != "registration":
            continue
        t = tx[q["tx_hash"]]
        orig = q in P
        direct = exclusive(t, {OPS})
        if orig:
            assert direct
        via = all(
            i["tx_hash"] in tx and exclusive(tx[i["tx_hash"]], {OPS})
            for i in t["inputs"]
        )
        if not direct and not via:
            continue
        for i in t["inputs"]:
            fund.append(
                dict(
                    pool="IOG" if orig else WAVE_LABEL[q["pool_id_bech32"]],
                    pool_id=q["pool_id_bech32"],
                    utc=when(t),
                    pool_tx=t["tx_hash"],
                    payer=OPS,
                    connection="sole inputs" if direct else "one transaction back",
                    spent=uid(i),
                    value_ada=amount(value(i)),
                    input_address=addr(i),
                    fee_ada=amount(t["fee"]),
                    deposit_ada=amount(t["deposit"]),
                    explorer=link(t["tx_hash"]),
                )
            )
    assert len([r for r in fund if r["pool"] != "IOG"]) == 5
    stage = named("471cfa410")
    fee = named("02f08a54d")
    assert refset(stage["outputs"]) == refset(fee["inputs"]) and exclusive(fee, {OPS})
    assert len(stage["outputs"]) == len(fee["outputs"]) == 5
    assert {uid(o) for o in fee["outputs"]} == {
        r["spent"] for r in fund if r["pool"] != "IOG"
    }
    save("related-pools.csv", cc)
    save("registration-payments.csv", fund)
    print("certs", len(cc), "payer links", len(fund))


def combo():
    rr = []
    p = pair(tx)
    assert len(p) == 2
    for i, a in enumerate(p, 1):
        assert not keys_for(history(a)) - set(tx)
        for t, o in inbound(ordered, {a}):
            assert addr(o) == a
            rr.append(
                dict(
                    recipient=i,
                    **details(t, o),
                    source=label(key(t["inputs"][0]))
                    if len(memberstakes(t)) == 1
                    else "mixed",
                    direct_source=exclusive(t, {S}),
                    input_credentials=payers(t),
                    **track(o),
                )
            )
    save("paired-addresses.csv", sorted(rr, key=lambda x: x["utc"]))
    for i in (1, 2):
        z = [r for r in rr if r["recipient"] == i and r["direct_source"]]
        assert len(z) == 4 and sum(lovelace(r["ada"]) for r in z) == 32500010000000


def selected_outputs():
    rr = list(rows_to_pools())
    wave = [
        o
        for s, t, o, a in rr
        if s == "relay pair" and a["pool_label"].startswith("WAV")
    ]
    timely = [
        o
        for s, t, o, a in rr
        if s == "relay pair"
        and a["pool_label"].startswith("WAV")
        and a["relation"] in ("filed before effective epoch", "active certificate")
    ]
    return wave, timely


def cases():
    wave, timely = selected_outputs()
    pool = [o for t, o in cf]
    first = [o for t, o in cf if day(t) == "2021-03-17"]
    back = [o for t, o in cf if day(t) == "2021-03-31"]
    two = [out("2c73fb19", 0), out("fd597a4f", 0)]
    three = [out(x, 0) for x in ["9cfec1f7", "a372a875", "60e22f7c"]]
    assert sum(map(value, three)) == 177999999000000
    three2022 = [
        o
        for t, o in exit_rows(ordered, {J})
        if day(t) == "2022-03-02" and value(o) >= 10**12
    ]
    month = [o for t, o in inbound(ordered, {M}) if value(o) >= 2 * 10**13]
    src = [outputs[R, 0]]
    return [
        (n, z, rr, 0)
        for n, z, rr in [
            ("Relay pair to WAV credentials from genesis", src, wave),
            ("Relay pair to WAV credentials from pools", pool, wave),
            ("Relay pair to established WAV credentials", pool, timely),
            ("March 17 to two staking receipts", first, two),
            ("March 31 to three WAV receipts", back, three),
            ("March 31 to monthly series", back, month),
            ("Genesis to monthly series", src, month),
            ("March 2022 collection to WAV credentials", three2022, wave),
            (
                "August 23 pool receipts to WAV2",
                [o for t, o in cf if day(t) == "2021-08-23"],
                [pick("13a4bcce", lookup(tx, "stake1uy88uen"))],
            ),
            (
                "Pool receipts to two Byron addresses",
                src,
                [o for t, o in cf if addr(o) in pair_list()],
            ),
        ]
    ]


@lru_cache()
def pair_list():
    return pair(tx)


if __name__ == "__main__":
    certificates()
    payments()
    combo()
    for n, a, b, l in cases():
        print(n, amount(sum(map(value, b))), *[amount(x) for x in interval(a, b)[:2]])
