from model import *


def registry():
    r = []
    dd = defaultdict(list)
    for q in retirements():
        if q["update_type"] == "deregistration":
            dd[q["pool_id_bech32"]].append(q)
    for q in P:
        p = q["pool_id_bech32"]
        t = tx[q["tx_hash"]]
        c = next(
            c["info"]
            for c in t["certificates"]
            if c["type"] == "pool_update" and c["info"]["pool_id_bech32"] == p
        )
        for f in ("owners", "reward_addr", "meta_url", "meta_hash", "pledge"):
            assert c[f] == q[f], (f, p)
        ret = next(
            (d for d in dd.get(p, []) if d["block_time"] > q["block_time"]), None
        )
        if ret:
            assert any(
                c["type"] == "pool_retire" and c["info"]["pool_id_bech32"] == p
                for c in tx[ret["tx_hash"]]["certificates"]
            )
        fresh = I / "pool-files" / (q["meta_hash"] + ".json")
        ok = (
            fresh.is_file()
            and hashlib.blake2b(fresh.read_bytes(), digest_size=32).hexdigest()
            == q["meta_hash"]
        )
        r.append(
            dict(
                utc=when(t),
                pool=p,
                file=q["meta_url"],
                metadata_blake2b256=q["meta_hash"],
                file_checked=ok,
                active_epoch=q["active_epoch_no"],
                pledge_ada=amount(q["pledge"]),
                owner=q["owners"][0],
                reward=q["reward_addr"],
                registration=t["tx_hash"],
                explorer=link(t["tx_hash"]),
                retirement_announced=utc(ret["block_time"]) if ret else "",
                retirement_epoch=ret["retiring_epoch"] if ret else "",
                retirement_tx=ret["tx_hash"] if ret else "",
            )
        )
    save("pools.csv", r)
    print(
        "certificates",
        len(r),
        len(set(k["pool"] for k in r)),
        sum(k["file_checked"] for k in r),
        len(dd),
    )


def account_rows():
    allinfo = info(POOL)
    rows = []
    for a in sorted(POOL):
        ex = allinfo[a]
        rr = history(a)
        oo = [o for t in POOL_TX for o in t["outputs"] if key(o) == a]
        ii = [o for t in POOL_TX for o in t["inputs"] if key(o) == a]
        ww = [w for t in POOL_TX for w in wd(t) if w["stake_addr"] == a]
        u = sum(map(value, oo)) - sum(map(value, ii))
        assert u == int(ex["utxo"]) and sum(int(r["amount"]) for r in ww) == int(
            ex["withdrawals"]
        )
        assert int(ex["total_balance"]) == u + int(ex["rewards_available"])
        roles = sorted(
            set(
                "reward" if q["reward_addr"] == a else "owner"
                for q in P
                if a in q["owners"] or q["reward_addr"] == a
            )
        )
        pools = set(
            q["pool_id_bech32"] for q in P if a in q["owners"] or q["reward_addr"] == a
        )
        rows.append(
            dict(
                credential=a,
                role="|".join(roles),
                pools=len(pools),
                address_transactions=len(rr),
                first=utc(rr[0]["block_time"]) if rr else "",
                last=utc(rr[-1]["block_time"]) if rr else "",
                utxo_ada=amount(u),
                rewards_available_ada=amount(ex["rewards_available"]),
                total_ada=amount(ex["total_balance"]),
                withdrawals_ada=amount(ex["withdrawals"]),
                withdrawal_count=len(ww),
                delegated_pool=ex["delegated_pool"] or "",
                delegated_drep=ex["delegated_drep"] or "",
            )
        )
    save("credentials.csv", rows)
    print(
        "reconciled",
        len(rows),
        [
            (f, amount(sum(lovelace(r[f]) for r in rows)))
            for f in [
                "utxo_ada",
                "rewards_available_ada",
                "total_ada",
                "withdrawals_ada",
            ]
        ],
    )


def pool_ledger():
    rows = []
    running = 0
    for t in POOL_TX:
        assert not residual(t), (t["tx_hash"], residual(t))
        ii = [i for i in t["inputs"] if key(i) in POOL]
        oo = [o for o in t["outputs"] if key(o) in POOL]
        w = sum(int(w["amount"]) for w in wd(t) if w["stake_addr"] in POOL)
        vin = sum(map(value, ii))
        vout = sum(map(value, oo))
        running += vout - vin
        assert running >= 0
        outer = sum(value(o) for o in t["outputs"] if key(o) not in POOL)
        if not ii and not w:
            cat = "receipt" if oo else "role only"
        elif not exclusive(t, POOL):
            cat = "mixed"
        elif outer:
            cat = "outside"
        else:
            cat = "within"
        rows.append(
            dict(
                utc=when(t),
                tx=t["tx_hash"],
                block=t["block_height"],
                class_=cat,
                in_scope_input_ada=amount(vin),
                in_scope_output_ada=amount(vout),
                in_scope_withdrawal_ada=amount(w),
                outside_exclusive_ada=amount(outer if cat == "outside" else 0),
                in_scope_utxo_change_ada=amount(vout - vin),
                running_utxo_ada=amount(running),
                fee_whole_tx=amount(t["fee"]),
                deposit_whole_tx=amount(t["deposit"] or 0),
                certificates="|".join(c["type"] for c in t.get("certificates") or []),
                explorer=link(t["tx_hash"]),
            )
        )
    save("pool-ledger.csv", rows)
    assert running == sum(int(k["utxo"]) for k in info(POOL).values())
    print(
        "pool",
        len(rows),
        Counter(r["class_"] for r in rows),
        amount(running),
        money(cf),
    )
    for cat in sorted(set(r["class_"] for r in rows)):
        print(
            cat,
            amount(
                sum(
                    lovelace(r["in_scope_utxo_change_ada"])
                    for r in rows
                    if r["class_"] == cat
                )
            ),
        )
    assert sum(lovelace(r["outside_exclusive_ada"]) for r in rows) == gross(cf)
    outrows = []
    for t, o in cp:
        outrows.append(
            details(t, o)
            | dict(
                in_exclusive_total=exclusive(t, POOL),
                destination=label(addr(o)) if addr(o) in ROLES else label(key(o)),
                input_credentials=payers(t),
                reward_credentials="|".join(w["stake_addr"] for w in wd(t)),
            )
            | track(o)
        )
    save("pool-outs.csv", outrows)
    print(
        "output counts",
        len(cf),
        len(cp),
        len({t["tx_hash"] for t, o in cf}),
        len(set(day(t) for t, o in cf)),
        len(stake_groups(cf)),
    )
    for y, r in sorted(grouping(cf, lambda t, o: yr(t)).items()):
        print(y, len(r), money(r), len(set(day(t) for t, o in r)))
    for n, r in [
        (
            "source",
            [
                (t, o)
                for t, o in cf
                if any(key(i) == S for i in t["inputs"]) and key(o) != S
            ],
        ),
        ("hub", list(exit_rows(ordered, {H}))),
    ]:
        if n == "source":
            r = list(exit_rows(ordered, {S}))
        orig = read(D / ("source.csv" if n == "source" else "hub-outputs.csv"))
        assert refset(o for t, o in r) == {(q["tx"], int(q["index"])) for q in orig}
        save(n + "-spends.csv", [details(t, o) | track(o) for t, o in r])
        print(
            n,
            len(r),
            len({sp[ref(o)] for t, o in r if ref(o) in sp}),
            [uid(o) for t, o in r if ref(o) not in sp],
        )


def delegations():
    acts = update_history(CD)
    rows = []
    for a in sorted(CD):
        r = sorted(
            [q for q in acts if q["stake_address"] == a], key=lambda r: r["block_time"]
        )
        certs = [q for q in r if q["action_type"] == "delegation_pool"]
        main = [(t, o) for t, o in cf if key(o) == a]
        assert gross(main) == 3201000000000
        rr = list(exit_rows(ordered, {a}))
        assert len(rr) == 2 and key(rr[0][1]) == J and key(rr[1][1]) == V
        assert ref(rr[0][1]) in sp
        assert any(ref(i) == ref(rr[0][1]) for i in tx[sp[ref(rr[0][1])]]["inputs"])
        row = dict(
            credential=a,
            large_funding_tx=max(main, key=lambda z: value(z[1]))[0]["tx_hash"],
            registered=utc(r[0]["block_time"]),
        )
        for i in range(4):
            p = certs[i] if len(certs) > i else None
            cc = (
                next(
                    c["info"]
                    for c in tx[p["tx_hash"]]["certificates"]
                    if c["type"] == "pool_delegation"
                    and c["info"]["stake_address"] == a
                )
                if p
                else {}
            )
            row.update(
                {
                    f"delegation_{i + 1}_utc": utc(p["block_time"]) if p else "",
                    f"pool_{i + 1}": cc.get("pool_id_bech32", ""),
                    f"cert_{i + 1}": p["tx_hash"] if p else "",
                }
            )
        for d, (t, o) in zip(("collection", "reward"), rr):
            row.update(
                {
                    d + "_utc": when(t),
                    d + "_ada": amount(value(o)),
                    d + "_tx": t["tx_hash"],
                    d + "_index": o["tx_index"],
                    d + "_withdrawal": amount(
                        sum(int(w["amount"]) for w in wd(t) if w["stake_addr"] == a)
                    ),
                    d + "_spent_tx": sp.get(ref(o), ""),
                }
            )
        rows.append(row)
    save("delegations.csv", rows)
    for i in range(4):
        print(
            i,
            len({r[f"pool_{i + 1}"] for r in rows if r[f"pool_{i + 1}"]}),
            Counter(r[f"delegation_{i + 1}_utc"][:10] for r in rows),
        )
    for k in ["collection", "reward"]:
        print(
            k,
            amount(sum(lovelace(r[k + "_ada"]) for r in rows)),
            amount(sum(lovelace(r[k + "_withdrawal"]) for r in rows)),
            Counter(r[k + "_spent_tx"][:8] for r in rows).most_common(5),
        )


if __name__ == "__main__":
    account_rows()
    pool_ledger()
    delegations()
    registry()
