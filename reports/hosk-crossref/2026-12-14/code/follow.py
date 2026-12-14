"""Higher-volume counterparties and explicit paths, kept outside the IOG pool boundary."""

from model import *
from routing import match_pool
from programs import releases_by_year
from labels_review import tags
from bounds import interval, run, tracecases
from functools import lru_cache
from statistics import median
import routing, programs


def series():
    t = named("76e2c3e3ed")
    rr = []
    while True:
        others = [i for i in t["outputs"] if addr(i) != ENTERPRISE]
        assert len(others) == 1 and len(t["outputs"]) <= 2
        rr.append((t, others[0]))
        change = next((o for o in t["outputs"] if addr(o) == ENTERPRISE), None)
        if not change or ref(change) not in sp:
            break
        t = tx[sp[ref(change)]]
        if len(t["inputs"]) != 1:
            break
    return rr


pair_keys = {K1, K2}


def large():
    return sorted(
        [
            (t, o)
            for t, o in exit_rows(ordered, pair_keys)
            if yr(t) == "2026" and value(o) >= 10**12
        ],
        key=lambda a: chronology(a[0]),
    )


def splits():
    return [
        (t, o)
        for t, o in exit_rows(ordered, {N})
        if key(o) in four and value(o) > 10**13
    ]


def steps():
    y = series()[:10]
    back = sorted({sp[ref(o)] for t, o in y})
    assert len(back) == 5
    return [tx[h]["outputs"][0] for h in back]


def streams():
    one = {key(o) for t, o in large()} - four
    return [
        (t, o)
        for t, o in exit_rows(ordered, one)
        if yr(t) == "2026" and value(o) >= 10**12
    ]


@lru_cache(None)
def main_receipt():
    return lookup(tx, "stake1u8ajh4g8f")


def checkset():
    return (
        [o for t, o in cf]
        + [o for t, o in splits()]
        + [o for t, o in large()]
        + steps()
        + [o for t, o in series()[:10]]
        + [out("71d683ee", 0), out("dbb94b39", 0), out("fcb79bba8", 0)]
        + returns(tx)
        + [q[-1][1] for q in walk(tx).values() if q[-1][1]]
    )


def secondary():
    return [o for t, o in streams()]


def endpoint():
    spec = sorted({uid(i) for i in checkset()})
    assert len(spec) == len(checkset())
    for part in chunks(spec, 60):
        rr = fetch("utxo_info", dict(_utxo_refs=part, _extended=False))
        assert {uid(i) for i in rr} == set(part)
        for r in rr:
            yield r


@lru_cache(None)
def hub_q():
    return lookup(tx, "stake1u926w2t")


def intermediate():
    return [i for i in secondary() if key(i) == main_receipt()]


def service_outputs():
    k = hub_q()
    return [i for i in secondary() if key(i) == k] + [
        o
        for i in intermediate()
        if ref(i) in sp
        for o in tx[sp[ref(i)]]["outputs"]
        if key(o) == k
    ]


def apr():
    rr = series()[:10]
    assert len({addr(o) for t, o in rr}) == 5
    assert gross(rr) == 14329999916315
    return rr


def invoice():
    return [
        o
        for a in auditrefs()
        if a["page"] in ("113", "114", "115", "116")
        for o in tx[a["tx"]]["outputs"]
        if key(o) == Y
    ]


def additional():
    jan = [o for t, o in cf if day(t) == "2026-01-09"]
    sept = [pick("4df927", F)]
    allfour = [o for t, o in splits()]
    billing = invoice()
    engine = releases_by_year(25)
    monthly = [o for t, o in cf if day(t) == "2021-03-31"]
    hub_out = [o for t, o in exit_rows(ordered, {H})]
    sale = [out(ORDER, 0)]
    april = [out("dbb94b39", 0)]
    january = [
        o
        for t, o in exit_rows(ordered, four)
        if key(o) in pair_keys and yr(t) == "2026"
    ]
    first = [o for o in january if day(tx[o["tx_hash"]]) <= "2026-02-28"]
    leaving = [o for t, o in large() if key(o) not in four]
    recent = [o for t, o in streams() if key(o) == main_receipt()]
    monthcredit = [o for t, o in inbound(ordered, {M}) if value(o) >= 2 * 10**13]
    # The funding question is distinct at each boundary.
    tests = [
        ("March 31 to hub payments", monthly, hub_out),
        ("Monthly series to hub payments", monthcredit, hub_out),
        (
            "February 17 to February 24",
            [out("3d756d1d", 0)],
            [max(named("d269168e")["outputs"], key=value)],
        ),
        ("September withdrawal to 5M", sept, [out("fcb79bba8", 0)]),
        ("September withdrawal to December 19M", sept, [pick("fd63058d", N)]),
        ("September withdrawal to January 212M", sept, allfour),
        ("September withdrawal to December 2026", sept, [out("71d683ee", 0)]),
        (
            "September withdrawal to January and December",
            sept,
            allfour + [out("71d683ee", 0)],
        ),
        ("Three sources to January 212M", jan + engine + sept, allfour),
        ("Invoices to November 2024 WAV1", billing, [out("63817ac10", 0)]),
        ("Invoices to April 2025 15M", billing, april),
        ("Invoices to five sweeps", billing, steps()),
        ("April 2025 15M to ten payments", april, [o for t, o in apr()]),
        ("April 2025 15M to five sweeps", april, steps()),
        ("All pool exits to Minswap order", [o for t, o in cf], sale),
        ("Genesis to Minswap order", [outputs[R, 0]], sale),
        (
            "Early reward remittances to order",
            [pick(h, VA) for h in ["b937c1d547", "b4a4cd89e9", "ce5b10316e"]],
            sale,
        ),
        ("January withdrawals to two accounts by February", jan, first),
        ("January withdrawals to two accounts", jan, january),
        ("January 212M to two accounts", allfour, january),
        ("January withdrawals via later transfers above 1M", jan, leaving),
        ("January withdrawals to October 119M", jan, [out("0c892c98c", 0)]),
        ("January withdrawals to shared high activity key", jan, recent),
        ("January 212M to shared high activity key", allfour, recent),
        ("Two accounts to shared high activity key", leaving, recent),
    ]
    return [(n, i, o, 0) for n, i, o in tests]


def addresses_map():
    return {
        "Third address credential": common_third(),
        "Operating stake": V,
        "Operating payment": VA,
        "Invoice credential": Y,
        "2023 funder": F,
        "2026 recipient": TGT,
        "January staging": N,
        "April settlement": ENTERPRISE,
        "First relay": L,
        "Second relay": C,
        "Shared service stake": TG2,
        "Registration sponsor": OPS,
        "Pool reward": S,
        "Shared reward": G,
        "2021 intermediary": B,
        "Distribution hub": H,
        "Monthly": M,
        "Collection": J,
        "Large participant A": K1,
        "Large participant B": K2,
        "Collection address credential": main_receipt(),
        "Next service credential": hub_q(),
        **{label(k): k for k in sorted(four)},
        **DS,
    }


def checkpoint_table():
    checks = {ref(r): r for r in endpoint()}
    rr = []
    for i in sorted(checkset(), key=ref):
        row = checks[ref(i)]
        assert row["address"] == addr(i) and value(row) == value(i)
        assert bool(row["is_spent"]) == (ref(i) in sp), uid(i)
        rr.append(details(tx[ref(i)[0]], i) | dict(is_spent=row["is_spent"]) | track(i))
    save("spent-checks.csv", sorted(rr, key=lambda r: (r["utc"], r["tx"], r["index"])))
    print("checked", len(rr), "unspent", sum(not r["is_spent"] for r in rr))


def histories():
    rr = []
    for n, a in addresses_map().items():
        touched = ids_for({a})
        try:
            hs = history(a)
            total = len(hs)
            missing = len(keys_for(hs) - set(tx))
        except (KeyError, FileNotFoundError, ValueError):
            total = ""
            missing = ""
        rr.append(
            dict(
                role=n,
                key=a,
                history_size_if_captured=total,
                unloaded_from_history=missing,
                observed_transactions=len(touched),
                first_observed=when(touched[0]),
                last_observed=when(touched[-1]),
                type="stake" if a.startswith("stake") else "address",
                url=(
                    "https://cardanoscan.io/stakekey/"
                    if a.startswith("stake")
                    else "https://cardanoscan.io/address/"
                )
                + a,
            )
        )
    save("address-map.csv", rr)


def initial():
    pure, mix, held = unmixed(tx)
    orig = outputs[R, 0]
    assert value(orig) == 2463071701000000
    spent = sum(value(i) for t, oo in mix for i in oo)
    fee = sum(int(tx[h]["fee"]) for h in pure - {R})
    assert value(orig) == spent + fee + sum(map(value, held))
    rr = []
    for h in sorted(pure, key=lambda h: chronology(tx[h])):
        t = tx[h]
        for o in raw_out(t):
            c = sp.get(ref(o))
            k = (
                "open in graph on 2020-02-20"
                if o in held
                else ("allocation only" if c in pure else "first mixed spend")
            )
            rr.append(
                details(t, o)
                | dict(status=k, originating_fee=amount(t["fee"]))
                | track(o)
            )
    save("initial-trace.csv", rr)
    print(
        "early",
        len(pure),
        len(mix),
        len(held),
        amount(spent),
        amount(fee),
        amount(sum(map(value, held))),
    )


def reconfirm():
    ty = named("949f92054")
    rr = read(I / "cohort-check.csv")
    main = out("949f92054", 1)
    other = out("949f92054", 0)
    assert len(ty["inputs"]) == 1 and len(ty["outputs"]) == 2
    diff = sum(lovelace(r["difference_ada"]) for r in rr)
    assert value(other) + int(ty["fee"]) == diff and key(main) == key(ty["inputs"][0])
    assert key(main) == next(
        r["stake"] for r in rr if lovelace(r["difference_ada"]) != 0
    )
    assert sp[ref(main)].startswith("781b19f21")
    save(
        "cohort-reconciliation.csv",
        [
            dict(
                role=k,
                **details(tx[o["tx_hash"]], o),
                reconciling_fee_ada=amount(ty["fee"]),
                claim_gap_ada=amount(diff),
                **track(o),
            )
            for k, o in [
                ("prior", ty["inputs"][0]),
                ("external", other),
                ("retained", main),
            ]
        ],
    )


def stage(n, rr):
    for t, o in rr:
        yield dict(
            stage=n,
            **details(t, o),
            source_keys=payers(t),
            input_count=len(t["inputs"]),
            total_withdrawal_ada=amount(sum(int(q["amount"]) for q in wd(t))),
            destination=label(key(o)),
            **track(o),
        )


def linked_outputs():
    xs = apr()
    back = steps()
    r = {h: tx[h] for h in {o["tx_hash"] for o in back}}
    for t, o in xs:
        p = r[sp[ref(o)]]
        assert len(p["outputs"]) == 1 and addr(p["outputs"][0]) == ENTERPRISE

    def gen(oo):
        return [(tx[o["tx_hash"]], o) for o in oo]

    sw = [(t, o) for t, o in exit_rows(ordered, {ENTERPRISE}) if key(o) in {F, V}]
    assert gross([(t, o) for t, o in sw if addr(o) == VA]) == 1610298971337
    april = [
        *stage("Invoice receipts", gen(invoice())),
        *stage("Prior payments from collection address", sw),
        *stage("Initial 15M", gen([out("dbb94b39", 0)])),
        *stage("Ten outputs", xs),
        *stage("Combined settlements", gen(back)),
    ]
    for o in sorted(back, key=ref):
        p = tx[sp[ref(o)]]
        april.extend(
            stage("First spend after settlement", [(p, i) for i in raw_out(p)])
        )
    save("april-settlement.csv", april)
    pfx = [
        "4df927",
        "80ff894",
        "fcb79bba8",
        "8f12e71d",
        "3627f8c37",
        "945a4b767",
        "69add896b",
        "c900dbd08",
        "71d683ee",
        "76d76da9",
        "fd63058d",
        "6eefada2",
    ]
    rr = gen([o for t in sorted(map(named, pfx), key=chronology) for o in raw_out(t)])
    save("reward-journey.csv", stage("Selected reward and funding transactions", rr))
    # Test the October 2023 payment and the October 2025 order independently.
    for tag in ["02c3a6b01", "e9a7ccb2", "b5040d14", "4df927", "76d76da9", "71d683ee"]:
        t = named(tag)
        print(
            tag,
            when(t),
            len(t["inputs"]),
            len(t["outputs"]),
            amount(sum(int(w["amount"]) for w in wd(t))),
        )
    later = [
        o
        for t, o in exit_rows(ordered, four)
        if key(o) in pair_keys and yr(t) == "2026"
    ]
    rr = [
        *stage("January withdrawals", [(t, o) for t, o in cf if yr(t) == "2026"]),
        *stage("Four large transfers", splits()),
        *stage("Four to two", gen(later)),
        *stage("Pair to outside 1M+", large()),
        *stage("Next accounts 1M+", streams()),
        *stage("Service arrivals", gen(service_outputs())),
    ]
    save("january-journey.csv", rr)


def onwards():
    dest = hub_q()
    source = intermediate()
    addr0 = {addr(o) for o in source}
    assert len(addr0) == 1
    resolved = []
    for o in source:
        t = tx[sp[ref(o)]]
        assert len(t["inputs"]) == 1 and len(t["outputs"]) == 1
        q = t["outputs"][0]
        assert key(q) == dest and value(q) == value(o) - int(t["fee"])
        resolved.append(
            dict(
                **details(tx[o["tx_hash"]], o),
                **track(o),
                to_address=addr(q),
                sent_ada=amount(value(q)),
                fee_ada=amount(t["fee"]),
            )
        )
    save("sweeps.csv", resolved)
    z = service_outputs()
    print(
        "service",
        len(resolved),
        len(z),
        amount(sum(map(value, z))),
        len({addr(i) for i in z}),
        min(r["seconds"] for r in resolved),
        median(r["seconds"] for r in resolved),
        max(r["seconds"] for r in resolved),
    )
    ck = status(secondary() + steps() + z)
    rows = []
    for o in sorted(z, key=ref):
        assert (ref(o) in sp) == ck[ref(o)]
        p = tx.get(sp.get(ref(o)))
        outs = [v for v in p["outputs"] if key(v) != dest] if p else []
        rows.append(
            dict(
                **details(tx[o["tx_hash"]], o),
                **track(o),
                is_spent=ck[ref(o)],
                outside_outputs=len(outs),
                outside_addresses="|".join(addr(v) for v in outs),
                outside_ada=amount(sum(map(value, outs))),
                next_label_hits=len(
                    [i for i in outs if key(i) in tags() or addr(i) in tags()]
                ),
            )
        )
    save("service-arrivals.csv", sorted(rows, key=lambda r: r["utc"]))
    print(
        "swept",
        len(rows),
        len(set(r["spent_tx"] for r in rows)),
        sum(r["spent_inputs"] == 1 for r in rows),
        sum(r["next_label_hits"] for r in rows),
    )


def extras():
    jan = [o for t, o in cf if yr(t) == "2026"]
    second = service_outputs()
    return [
        ("January withdrawals to final service", jan, second, 0),
        ("January 212M to final service", [o for t, o in splits()], second, 0),
    ]


def later():
    k = hub_q()
    hs = {sp[ref(o)] for o in service_outputs() if ref(o) in sp}
    return [
        (t, o)
        for t in sorted((tx[h] for h in hs), key=chronology)
        for o in raw_out(t)
        if key(o) != k
    ]


def big_later():
    return [(t, o) for t, o in later() if value(o) >= 10**12]


@lru_cache(None)
def branches():
    rr = list(exit_rows(ordered, {H}))
    totals = []
    out = []
    tests = []
    for n, a in DS.items():
        incoming = [o for t, o in rr if addr(o) == a]
        funded = refset(incoming)
        assert len(funded) == len(incoming)
        hs = sorted({sp[q] for q in funded}, key=lambda h: chronology(tx[h]))
        payments = [(tx[h], o) for h in hs for o in raw_out(tx[h]) if addr(o) != a]
        if not payments:
            continue
        top, credits = max(stake_groups(payments).items(), key=lambda q: gross(q[1]))
        target = [o for t, o in credits]
        mi, mx, *_ = interval(incoming, target)
        tests.append(
            ("Hub " + n + " receipts to largest subsequent key", incoming, target, 0)
        )
        for h in hs:
            t = tx[h]
            direct = [i for i in t["inputs"] if ref(i) in funded]
            for o in raw_out(t):
                outside = addr(o) != a
                out.append(
                    dict(
                        route=n,
                        **details(t, o),
                        funded_inputs=len(direct),
                        identified_input_ada=amount(sum(map(value, direct))),
                        other_inputs=len(t["inputs"]) - len(direct),
                        outside_address=outside,
                        most_value_by_key=key(o) == top,
                        return_to_input=key(o) in memberstakes(t),
                        claimed_label=tags().get(addr(o), tags().get(key(o), "")),
                    )
                )
        totals.append(
            dict(
                route=n,
                from_hub_ada=amount(sum(map(value, incoming))),
                receipts=len(incoming),
                spending_transactions=len(hs),
                single_address_inputs=sum(exclusive(tx[h], {a}) for h in hs),
                next_keys=len(stake_groups(payments)),
                largest_next_key=top,
                payments_to_key=len(target),
                spends_paying_key=len({ref(o)[0] for o in target}),
                spends_using_key=sum(top in memberstakes(tx[h]) for h in hs),
                next_key_face_ada=money(credits),
                from_hub_min_ada=amount(mi),
                from_hub_max_via_paths=amount(mx),
            )
        )
    return totals, out, tests


def terminal_cases():
    jan = [o for t, o in cf if yr(t) == "2026"]
    receipt = service_outputs()
    all_large = [o for t, o in big_later()]
    major = [o for t, o in big_later() if key(o).startswith("stake1u8lzur")]
    tests = [
        ("January to next large payments", jan, all_large, 0),
        ("January to largest onward address", jan, major, 0),
        ("Service receipts to largest onward address", receipt, major, 0),
    ]
    return tests


def hub_and_later():
    sums, rows, _ = branches()
    save("hub-branches.csv", sums)
    save("hub-next-outputs.csv", rows)
    print("hub next recipients", len(rows), sum(bool(r["claimed_label"]) for r in rows))
    statuses = status([o for t, o in big_later()])
    assert len(statuses) == 15 and all(statuses.values())
    kk = tags()

    def row(t, o):
        p = tx[sp[ref(o)]]
        assert (ref(o) in sp) == statuses[ref(o)]
        return dict(
            **details(t, o),
            prior_key=hub_q(),
            **track(o),
            returned_to_input=key(o) in memberstakes(t),
            claimed_label=kk.get(addr(o), kk.get(key(o), "")),
            next_script_outputs=sum(is_script(i) for i in p["outputs"]),
            next_label_hits=sum(key(i) in kk or addr(i) in kk for i in p["outputs"]),
            next_outside_addresses="|".join(
                addr(i) for i in raw_out(p) if key(i) != key(o)
            ),
            next_outside_ada=amount(
                sum(value(i) for i in p["outputs"] if key(i) != key(o))
            ),
        )

    r = [row(t, o) for t, o in big_later()]
    save("last-transfers.csv", r)
    print(
        "terminal",
        len(r),
        sum(x["next_script_outputs"] for x in r),
        sum(x["next_label_hits"] for x in r),
    )
    print("address repeats", Counter(q["address"][:14] for q in r))
    print(
        "last stage",
        [
            (
                key(o)[:15],
                len(tx[sp[ref(o)]]["inputs"]),
                len(tx[sp[ref(o)]]["outputs"]),
                when(tx[sp[ref(o)]])[:10],
            )
            for t, o in big_later()
        ][:3],
    )


@lru_cache(None)
def common_third():
    return lookup(tx, "stake1u8lzurx")


def follow():
    paid = refset(o for t, o in big_later())
    ids = {sp[x] for x in paid}
    return [
        (tx[h], o)
        for h in sorted(ids, key=lambda h: chronology(tx[h]))
        for o in raw_out(tx[h])
    ]


def returns_now():
    return [(t, o) for t, o in follow() if key(o) in (main_receipt(), hub_q())]


def return_cases():
    major = [o for t, o in big_later() if key(o) == common_third()]
    init = [o for t, o in cf if yr(t) == "2026"]
    all_outputs = [o for t, o in exit_rows(ordered, {common_third()})]
    own = [o for t, o in returns_now()]
    return [
        ("13 receipts to first returns", major, own, 0),
        ("13 receipts to all returns", major, all_outputs, 0),
        ("21 arrivals to first returns", service_outputs(), own, 0),
        ("January withdrawals to first returns", init, own, 0),
    ]


def verify_returns():
    a = common_third()
    ids = keys_for(account(a))
    assert len(ids) == 84 and ids <= set(tx)
    rr = list(exit_rows(ordered, {a}, False))
    assert all(exclusive(t, {a}) for t, o in rr)
    assert {key(i) for t, i in rr} == {main_receipt(), hub_q()}
    targets = {addr(i) for i in intermediate() + service_outputs()}
    print(
        "addresses",
        len(targets),
        len({addr(i) for t, i in rr}),
        {addr(i)[:12] for t, i in rr if addr(i) not in targets},
    )
    assert {addr(i) for t, i in rr} == targets
    assert len(rr) == 31 and len(returns_now()) == 10
    print("return", money(returns_now()), money(rr))
    amt = sum(
        value(i) for t in ids_for({a}) for i in t["outputs"] if key(i) == a
    ) - sum(value(i) for t in ids_for({a}) for i in t["inputs"] if key(i) == a)
    assert amt == int(info({a})[a]["utxo"])
    direct = refset(i for t, i in returns_now())
    target = [o for t, o in big_later() if key(o) == a]
    assert len(target) == 13 and len({addr(o) for o in target}) == 1
    src = refset(target)
    save(
        "returned.csv",
        [
            dict(
                **details(t, o),
                from_address=addr(t["inputs"][0]),
                direct_spend=ref(o) in direct,
                selected_inputs=len(src & refset(t["inputs"])),
                input_count=len(t["inputs"]),
                return_to="first" if key(o) == main_receipt() else "second",
                **track(o),
            )
            for t, o in rr
        ],
    )
    save("return-spends.csv", stage("Large output spends", follow()))
    assert len({r["tx_hash"] for r in ids_for({a})}) == 84
    print("state", amount(amt), "tx", len(tx))
    for case, s, d, thr in return_cases() + terminal_cases():
        print(case, [amount(w) for w in interval(s, d)[:2]])


def more_public():
    picks = (
        "9fc7e9135",
        "d269168e",
        "b4a4cd89",
        "ce5b1031",
        "dbb94b39",
        "76e2c3e3e",
        "6ac879755",
        "cfaca3f074",
        "67070f49",
        "9a2e7aee6d",
        "8f988b6ad2",
        "80ff8942",
        "fcb79bba",
        "8f12e71d",
        "3627f8c37",
        "945a4b76",
        "69add896b",
        "c900dbd08",
        "71d683ee",
        "c7d2a3df",
        "7fa5e8ef",
        "b9be36b5",
        "f48c56aa",
        "79268ec",
        "aebed9a31",
        "592d5a6e",
        "c53e89c",
        "3c27eb64",
        "cbed28ac",
    )
    h = sorted({named(k)["tx_hash"] for k in picks})
    for part in chunks(h, 8):
        args = dict(
            _tx_hashes=part,
            _inputs=True,
            _certs=True,
            _withdrawals=True,
            _assets=True,
            _metadata=True,
        )
        for api in (PUBLIC, NET):
            rr = fetch("tx_info", args, api)
            assert keys_for(rr) == set(part)
            for t in rr:
                u = tx[t["tx_hash"]]
                for field in ("tx_timestamp", "block_hash", "block_height", "fee"):
                    assert t[field] == u[field]
                for k in ("inputs", "outputs"):
                    assert sorted((ref(i), addr(i), value(i)) for i in t[k]) == sorted(
                        (ref(i), addr(i), value(i)) for i in u[k]
                    )
    print("public checks", len(h))


def close():
    for name in (NET, PUBLIC):
        r = fetch("tip?select=block_height,block_time,hash,epoch_no", provider=name)
        print(name, r[0]["block_height"], utc(r[0]["block_time"]))


def cases():
    import casework, wallet_a

    return (
        tracecases()
        + routing.cases()
        + programs.tests()
        + additional()
        + extras()
        + terminal_cases()
        + return_cases()
        + branches()[2]
        + casework.tests()
        + wallet_a.tests()
    )


def review():
    checkpoint_table()
    initial()
    reconfirm()
    histories()
    linked_outputs()
    onwards()
    hub_and_later()
    verify_returns()
    assert compare(tx) == 33
    more_public()
    close()
    run(cases())
