"""Dollar-price and listing case files. Keep the timing of market observations separate from execution."""

from follow import *
import dollar, receipts
from media import stamp


def usd():
    data = dollar.load()
    daily = data[86400]
    m = data[60]
    first = stamp("2021-03-18 00:00:00")
    assert sorted(daily) == list(range(first, stamp("2026-12-14 00:00:00"), 86400))
    assert utc(min(m)) == "2021-03-18 16:05:00"
    days = [t for t, a in sorted(daily.items()) if a["high"] >= 3]
    assert [utc(t)[:10] for t in days] == ["2021-09-02", "2021-09-03"]
    for t in days:
        vv = [m[t + 60 * j] for j in range(1440)]
        assert (
            max(v["high"] for v in vv) == daily[t]["high"]
            and min(v["low"] for v in vv) == daily[t]["low"]
        )
        print(
            utc(t),
            daily[t]["high"],
            sum(x["high"] >= 3 for x in vv),
            sum(x["low"] > 3 for x in vv),
        )
    prices = []
    event = stamp("2021-09-02 05:45:52")
    stages = receipts.stages
    path = [out(h, j) for h, j in zip(stages, [0, 0, 1, 0, 1, 0, 0])]
    rr = []
    for i, o in enumerate(path):
        t = tx[ref(o)[0]]
        if i:
            assert len(t["inputs"]) == 1 and ref(t["inputs"][0]) == ref(path[i - 1])
            assert not wd(t) and not int(t["deposit"] or 0)
        rr.append(
            dict(
                step=i + 1,
                **details(t, o),
                inputs=len(t["inputs"]),
                input_sum=amount(sum(map(value, t["inputs"]))),
                other_outputs=amount(
                    sum(value(x) for x in t["outputs"] if ref(o) != ref(x))
                ),
                fee=amount(t["fee"]),
                **track(o),
            )
        )
    assert ref(path[0]) in refset(o for t, o in cf) and addr(path[-1]) == H
    assert any(
        p["registration"].startswith("c0667242")
        and p["owner"] in memberstakes(tx[ref(path[0])[0]])
        and p["file_checked"] == "True"
        for p in read(I / "pools.csv")
    )
    save("dollar-route.csv", rr)

    def context(t):
        b = t // 60 * 60
        r = m.get(b, {})
        return dict(
            market_minute=utc(b),
            seconds_from_quote=t - event,
            low_usd=r.get("low", ""),
            high_usd=r.get("high", ""),
            volume_on_pair=r.get("volume_ada", ""),
            prior_close=m.get(b - 60, {}).get("close", ""),
            all_prints_above_3=r["low"] > 3 if r else "",
            maximum_daily_rate=daily[t // 86400 * 86400]["high"],
        )

    eligible = []
    group = receipts.september()
    for t, o in group:
        price = context(t["tx_timestamp"])
        relay = sp[ref(o)]
        if price["all_prints_above_3"] and t["tx_timestamp"] > event:
            eligible.append(o)
        lo, hi, *_ = interval([path[0]], [o])
        row = dict(
            **details(t, o),
            route=next(k for k, v in DS.items() if v == addr(o)),
            **price,
            august_23_min=amount(lo),
            august_23_max=amount(hi),
            **track(o),
        )
        row.update(
            {"spend_" + k: v for k, v in context(tx[relay]["tx_timestamp"]).items()}
        )
        prices.append(row)
    save("dollar-payments.csv", prices)
    assert len(eligible) == 9 and sum(map(value, eligible)) == 9698928518745
    for t, o in group:
        if o in eligible:
            assert interval([path[0]], [o])[:2] == (value(o), value(o))
    for k, tt in [
        (
            "first minute with a trade at or above $3",
            min(t for t, r in m.items() if r["high"] >= 3),
        ),
        ("14M split", tx[ref(path[-2])[0]]["tx_timestamp"]),
        ("payment to hub", tx[ref(path[-1])[0]]["tx_timestamp"]),
        ("quote", event),
        ("first hub payment on this branch", tx[ref(eligible[0])[0]]["tx_timestamp"]),
        ("second payment", tx[ref(eligible[1])[0]]["tx_timestamp"]),
        (
            "day high minute",
            min(t for t, r in m.items() if r["high"] == daily[days[0]]["high"]),
        ),
        ("market cap reply", stamp("2021-09-02 06:52:36")),
        ("last of nine", tx[ref(eligible[-1])[0]]["tx_timestamp"]),
    ]:
        rr.append(dict(event=k, utc=utc(tt), **context(tt)))
    save("dollar-clock.csv", rr[len(path) :])
    print(
        "all nine",
        sum(
            r["volume_on_pair"]
            for r in prices
            if r["seconds_from_quote"] > 0 and r["all_prints_above_3"]
        ),
        sum(lovelace(r["ada"]) for r in prices if r["spend_all_prints_above_3"]),
        len({r["spent_tx"] for r in prices if r["spend_all_prints_above_3"]}),
    )
    return path, group, eligible


def listing():
    rows = receipts.route_outputs()
    u = out("66ef3708", 0)
    names = {a: b for b, a in DS.items()}
    q = tx[ref(u)[0]]
    line = []
    for t, o in rows:
        mi, mx, *_ = interval([u], [o])
        h = sp[ref(o)]
        line.append(
            dict(
                **details(t, o),
                route=names[addr(o)],
                floor_from_100m=amount(mi),
                ceiling_via_paths=amount(mx),
                elapsed_from_100m_s=t["tx_timestamp"] - q["tx_timestamp"],
                **track(o),
                before_first_coinbase_candle=when(tx[h]) < "2021-03-18 16:05:00",
                spend_clock_s=tx[h]["tx_timestamp"] % 7200,
            )
        )
    assert len({r["spent_tx"] for r in line}) == len(line)
    save("welcome-payments.csv", line)
    first = [
        dict(
            **details(tx[h], o),
            input_from_hub=n["tx"] + "#" + str(n["index"]),
            route=n["route"],
            script=is_script(o),
            label_match=tags().get(addr(o), tags().get(key(o), "")),
            shares_input_key=key(o) in memberstakes(tx[h]),
        )
        for n in line
        for h in [n["spent_tx"]]
        for o in raw_out(tx[h])
    ]
    save("welcome-next.csv", first)
    print(
        "welcome",
        len(first),
        len({e["address"] for e in first}),
        sum(bool(e["label_match"]) for e in first),
        sum(e["script"] for e in first),
    )
    return rows


def rhythm():
    g = list(exit_rows(ordered, {H}))
    names = {a: b for b, a in DS.items()}
    summary = []
    rr = []
    for route in ["D1", "D2", "D3", "D4", "other than D1"]:
        group = [
            (t, o)
            for t, o in g
            if names[addr(o)] == route
            or (route == "other than D1" and names[addr(o)] != "D1")
        ]
        for stage in ["payment", "next spend"]:
            seen = defaultdict(list)
            for t, o in group:
                seen[ref(o)[0] if stage == "payment" else sp[ref(o)]].append(o)
            for h in sorted(seen, key=lambda h: chronology(tx[h])):
                t = tx[h]
                p = t["tx_timestamp"] % 7200
                rr.append(
                    dict(
                        route=route,
                        stage=stage,
                        utc=when(t),
                        tx=h,
                        block=t["block_height"],
                        seconds_after_even_hour=p,
                        first_120s=p < 120,
                        rows=len(seen[h]),
                        matched_ada=amount(sum(map(value, seen[h]))),
                        total_inputs=len(t["inputs"]),
                        outputs=len(t["outputs"]),
                        explorer=link(h),
                    )
                )
            for period, lo, hi in [
                ("all", "2017", "2027"),
                ("before March 16", "2017", "2021-03-16"),
                ("March 16 to 19", "2021-03-16", "2021-03-20"),
                ("later", "2021-03-20", "2027"),
            ]:
                used = [tx[h] for h in seen if lo <= when(tx[h]) < hi]
                selected = [t for t in used if t["tx_timestamp"] % 7200 < 120]
                summary.append(
                    dict(
                        route=route,
                        stage=stage,
                        period=period,
                        transactions=len(used),
                        blocks=len({t["block_height"] for t in used}),
                        days=len(set(map(day, used))),
                        in_first_60s=sum(t["tx_timestamp"] % 7200 < 60 for t in used),
                        in_first_120s=len(selected),
                        matched_blocks=len({t["block_height"] for t in selected}),
                        matched_days=len(set(map(day, selected))),
                        matched_first=min(map(when, selected), default=""),
                        matched_last=max(map(when, selected), default=""),
                    )
                )
    save("hub-clock.csv", rr)
    save("hub-clock-summary.csv", summary)


def tests():
    receipts.check()
    rhythm()
    path, group, eligible = usd()
    march = listing()
    first = [out("66ef3708", 0)]
    mar31 = [o for t, o in cf if day(t) == "2021-03-31"]
    pool = [o for t, o in cf]
    hub = [o for t, o in exit_rows(ordered, {H})]
    gen = [outputs[R, 0]]
    selected = [o for t, o in group]
    route = [o for t, o in march]
    closed = [o for t, o in march if when(tx[sp[ref(o)]]) < "2021-03-18 16:05:00"]
    xx = [
        outputs[r["tx"], int(r["index"])]
        for r in read(I / "direct-labels.csv")
        if r["scope"] in ("Operating address", "Other operating", "Collector")
    ]
    candidates = [
        outputs[r["tx"], int(r["index"])] for r in read(I / "direct-labels.csv")
    ]
    babel = [out(h, 0) for h in ["6b1cf92f", "5e41ca7b", "611d8c3b", "cb8b46a8"]]
    babel = [
        next(o for o in tx[o["tx_hash"]]["outputs"] if addr(o) != H) for o in babel
    ]
    relay = [
        o
        for t, o in inbound(ordered, {H})
        if exclusive(t, {key(tx[ref(path[-1])[0]]["inputs"][0])})
    ]
    assert len(relay) == 4
    tests = [
        ("Babel hour from February 25 20M", [out("6df6759b", 0)], babel),
        ("Pool payments to four credits via September relay", pool, relay),
        ("Welcome 100M to all 21 payments", first, route),
        ("Welcome 100M to receipts spent before trading observations", first, closed),
        ("Welcome 100M to D1", first, [o for o in route if addr(o) == DS["D1"]]),
        ("Genesis to welcome 100M", gen, first),
        ("Genesis to September 14M credit", gen, path[-1:]),
        ("Genesis to September 2 and 3", gen, selected),
        ("Pool payments to September 2 and 3", pool, selected),
        ("March 31 to September 2 and 3", mar31, selected),
        ("August 23 leg to September 2 and 3", path[:1], selected),
        ("August 23 leg to price group", path[:1], eligible),
        ("Genesis to price group", gen, eligible),
        ("Genesis to direct label leads", gen, xx),
        ("Pool payments to direct label leads", pool, xx),
        ("Invoice receipts to direct label leads", invoice(), xx),
        ("Genesis to 57 label leads", gen, candidates),
        (
            "January to all returns",
            [o for t, o in cf if yr(t) == "2026"],
            [o for t, o in exit_rows(ordered, {common_third()})],
        ),
        ("Pool payments to hub outputs", pool, hub),
    ]
    for k, a in list(DS.items())[:4]:
        targets = [o for o in hub if addr(o) == a]
        tests.append(("Pool payments to hub " + k, pool, targets))
        tests.append(("Genesis to hub " + k, gen, targets))
    return [(h, src, dst, 0) for h, src, dst in tests]


if __name__ == "__main__":
    for n, s, d, _ in tests():
        print(n, [amount(x) for x in interval(s, d)[:2]])
