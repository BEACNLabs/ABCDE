"""Reconcile DEX executions by payment address, including subsequent consumption."""

from model import *

USDA = ("fe7c786ab321f41c654ef6c1af7b3250a613c24e4213e0425a7ae456", "55534441")


def tokens(o, a):
    return sum(
        int(k["quantity"])
        for k in (o.get("asset_list") or [])
        if (k["policy_id"], k["asset_name"]) == a
    )


def normalize(t):
    return (
        t["block_hash"],
        t["block_height"],
        t["tx_timestamp"],
        t["metadata"],
        t["fee"],
        *[
            sorted((ref(i), value(i), addr(i), asset(i)) for i in t[k])
            for k in ("inputs", "outputs")
        ],
    )


def change(t, a, fn=value):
    return sum(fn(o) for o in t["outputs"] if addr(o) == a) - sum(
        fn(o) for o in t["inputs"] if addr(o) == a
    )


def executions(order):
    return sorted(
        {sp[ref(o)] for o in order["outputs"] if is_script(o) and ref(o) in sp},
        key=lambda h: chronology(tx[h]),
    )


def entry(t, role, a):
    return dict(
        utc=when(t),
        step=role,
        tx=t["tx_hash"],
        block=t["block_height"],
        address=a,
        ada_change=amount(change(t, a)),
        usdm_change=amount(change(t, a, asset)),
        usda_change=amount(change(t, a, lambda o: tokens(o, USDA))),
        usdcx_change=amount(change(t, a, dollars)),
        ada_withdrawn_all_inputs=amount(sum(int(w["amount"]) for w in wd(t))),
        tx_fee=amount(t["fee"]),
        metadata_674=json.dumps(
            (t.get("metadata") or {}).get("674", ""), ensure_ascii=False
        ),
        explorer=link(t["tx_hash"]),
    )


def check_sale():
    pair = fetch(
        "tx_info",
        dict(
            _tx_hashes=[ORDER, FILL],
            _inputs=True,
            _assets=True,
            _metadata=True,
            _scripts=True,
            _withdrawals=True,
        ),
        PUBLIC,
    )
    assert {r["tx_hash"] for r in pair} == {ORDER, FILL}
    for q in pair:
        assert normalize(q) == normalize(tx[q["tx_hash"]])
    order = tx[ORDER]
    fill = tx[FILL]
    assert len(order["inputs"]) == 1 and addr(order["inputs"][0]) == VA
    assert order["metadata"]["674"]["msg"] == ["Minswap: Market Order"]
    assert fill["metadata"]["674"]["msg"] == ["Minswap: Order Executed"]
    assert (
        addr(out(ORDER, 1)) == VA and is_script(out(ORDER, 0)) and sp[ORDER, 0] == FILL
    )
    assert (
        fill["block_height"] == order["block_height"] + 1
        and fill["tx_timestamp"] - order["tx_timestamp"] == 13
    )
    assert addr(out(FILL, 0)) == VA and value(out(FILL, 0)) == 72888385
    pool = addr(out(FILL, 1))
    assert (
        is_script(out(FILL, 1))
        and len([i for i in fill["inputs"] if addr(i) == pool]) == 1
    )
    sold = change(fill, pool)
    bought = change(fill, VA, asset)
    assert sold == 14177677089 and bought == -change(fill, pool, asset) == 12000000000
    assert sum(asset(i) for i in fill["inputs"]) == sum(
        asset(o) for o in fill["outputs"]
    )
    cost = -change(order, VA) - change(fill, VA)
    assert cost == 14178562962
    print(
        "sale",
        amount(sold),
        amount(bought),
        "ratio",
        round(bought / sold, 8),
        "net debit",
        amount(cost),
        "difference",
        amount(cost - sold),
    )
    rows = []
    for t in [order, fill]:
        for side in ("inputs", "outputs"):
            for i in sorted(t[side], key=ref):
                role = (
                    "identified payment address"
                    if addr(i) == VA
                    else (
                        "pool"
                        if addr(i) == pool
                        else ("order script" if ref(i) == (ORDER, 0) else "other")
                    )
                )
                rows.append(
                    dict(
                        utc=when(t),
                        tx=t["tx_hash"],
                        side=side,
                        ref=uid(i),
                        role=role,
                        ada=amount(value(i)),
                        usdm=amount(asset(i)),
                        address=addr(i),
                        block_hash=t["block_hash"],
                        explorer=link(t["tx_hash"]),
                    )
                )
    save("swap-ledger.csv", rows)
    follow = []
    o = out(FILL, 0)
    while ref(o) in sp:
        t = tx[sp[ref(o)]]
        q = [i for i in t["outputs"] if addr(i) == VA and asset(i)]
        follow.append(
            dict(
                utc=when(t),
                tx=t["tx_hash"],
                input=uid(o),
                input_usdm=amount(asset(o)),
                extra_usdm_same_address=amount(
                    sum(
                        asset(i)
                        for i in t["inputs"]
                        if ref(i) != ref(o) and addr(i) == VA
                    )
                ),
                usdm_kept=amount(sum(map(asset, q))),
                usdm_net_sent=amount(-change(t, VA, asset)),
                explorer=link(t["tx_hash"]),
            )
        )
        if not q:
            break
        assert len(q) == 1
        o = q[0]
    assert (
        follow[0]["usdm_net_sent"] == "5803.000000"
        and follow[-1]["usdm_net_sent"] == "8107.000000"
        and follow[-1]["tx"].startswith("92dd6ac")
    )
    save("stablecoin-spends.csv", follow)


def review():
    rows = []
    orders = []
    seen = set()
    for a in (V, F, Y, TGT):
        rr = full_history(a)
        for t in rr:
            h = t["tx_hash"]
            source = {addr(i) for i in t["inputs"] if key(i) == a and not is_script(i)}
            if (
                not source
                or h in seen
                or not any(is_script(i) for i in t["inputs"] + t["outputs"])
            ):
                continue
            seen.add(h)
            m = str((t.get("metadata") or {}).get("674", ""))
            match = any(w in m for w in ("SteelSwap", "Market Order", "Swap Order"))
            inputs = sorted(source)
            rows.append(
                dict(
                    utc=when(t),
                    tx=h,
                    scope=label(a),
                    addresses="|".join(inputs),
                    swap_order=match,
                    scripts_out=sum(is_script(o) for o in t["outputs"]),
                    metadata=m,
                    explorer=link(h),
                )
            )
            if not match:
                continue
            assert len(source) == 1
            pa = inputs[0]
            fills = executions(t)
            assert fills and all(
                any(addr(o) == pa for o in tx[f]["outputs"]) for f in fills
            )
            group = [t] + [tx[x] for x in fills]
            orders.extend(
                dict(order=h, **entry(r, "placement" if r == t else "settlement", pa))
                for r in group
            )
            dif = sum(change(r, pa) for r in group)
            print(
                "order",
                h[:10],
                len(fills),
                amount(dif),
                amount(sum(change(r, pa, asset) for r in group)),
                amount(sum(change(r, pa, lambda o: tokens(o, USDA)) for r in group)),
            )
            if h.startswith("92dd6ac"):
                assert dif == 22743206545 and len(fills) == 5
    save("script-review.csv", sorted(rows, key=lambda q: (q["utc"], q["tx"])))
    save(
        "order-legs.csv",
        sorted(orders, key=lambda q: (q["utc"], q["order"], q["step"], q["tx"])),
    )
    print("all candidates", len(rows))


if __name__ == "__main__":
    check_sale()
    review()
