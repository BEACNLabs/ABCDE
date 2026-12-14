"""UTC calendars, adjacent source links and within-month, weekday-matched tests."""

from model import *
from media import PATTERNS, stamp
from programs import project_outputs
from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import comb
from functools import lru_cache

XBASE = "https://x.com/IOHK_Charles/status/"
YBASE = "https://www.youtube.com/watch?v="


def posts():
    with gzip.open(I / "post-times.csv.gz", "rt") as f:
        return list(csv.DictReader(f))


XS = posts()
VS = read(I / "broadcasts.csv")
for r in XS:
    r["at"] = stamp(r["utc"])
for v in VS:
    v["a"] = stamp(v["start"])
    v["b"] = stamp(v["end"])
# Simultaneous desktop and vertical streams of the same AMA began one second apart.
# Preserve both links, and count one program in the stream-level comparison.
SHOWS = [v for v in VS if v["video"] != "kYAmqrZJkmc"]


def alternates(lo):
    now = dt.datetime.fromtimestamp(lo, UTC)
    return [
        lo + j * 604800
        for j in range(-4, 5)
        if j and (now + dt.timedelta(weeks=j)).month == now.month
    ]


def legs():
    p = pair(tx)
    reg = project_outputs()
    out = {
        "POOLS": cf,
        "COMMUNITY": [(t, o) for t, o in cf if key(o) in CD],
        "SOURCE": list(exit_rows(ordered, {S})),
        "HUB": list(exit_rows(ordered, {H})),
        "PAIR": [(t, o) for t, o in cf if addr(o) in p],
        "POOL_OTHER": [(t, o) for t, o in cf if key(o) not in CD],
        "COMMUNITY_RETURN": list(exit_rows(ordered, CD)),
        "OPERATIONS": list(exit_rows(ordered, {F, VA, Y, TGT})),
        "CONTRACTS": [entry for rr in reg.values() for entry in rr],
        "DEPOSIT": [(t, o) for t, o in exit_rows(ordered, {TGT}) if key(o) == TG2],
    }
    for name, a in [
        ("OPERATING_2020", U),
        ("INTERMEDIARY", B),
        ("MONTHLY_FORWARD", M),
        ("COLLECTOR", J),
        ("IO_EXACT", VA),
        ("IO_RELATED", F),
        ("INVOICE", Y),
        ("SUCCESSOR", TGT),
        ("JANUARY", N),
        ("RELAY_L", L),
        ("RELAY_C", C),
    ]:
        out[name] = list(exit_rows(ordered, {a}))
    out["JAN_RECIPIENTS"] = list(exit_rows(ordered, four))
    out["NEXT_PAIR"] = list(exit_rows(ordered, {K1, K2}))
    from follow import service_outputs, big_later, returns_now, common_third

    out["SERVICE_IN"] = [(tx[i["tx_hash"]], i) for i in service_outputs()]
    out["SERVICE_LARGE"] = big_later()
    out["SERVICE_RETURN"] = list(exit_rows(ordered, {common_third()}))
    out["INTERMEDIARY_IN"] = [(t, o) for t, o in cf if key(o) == B]
    out["MONTHLY_IN"] = [
        (t, o) for t, o in inbound(ordered, {M}) if value(o) >= 2 * 10**13
    ]
    assert len(out["MONTHLY_IN"]) == 9
    from wallet_a import selections

    out.update(selections())
    return {
        n: sorted(rr, key=lambda z: (chronology(z[0]), ref(z[1])))
        for n, rr in out.items()
    }


def grouped(rows):
    by = defaultdict(list)
    for t, o in rows:
        by[t["tx_hash"]].append(o)
    return [(tx[h], oo) for h, oo in by.items()]


def arrays(rows):
    return [r["at"] for r in rows]


def neighbors(x, rows, times):
    b = bisect_right(times, x)
    a = bisect_left(times, x)
    y = rows[b - 1] if b else None
    z = rows[a] if a < len(rows) else None
    return [
        q for s in (y, z) for q in ((XBASE + s["id"], s["at"] - x) if s else ("", ""))
    ]


def nearby(q, lo, hi):
    return bisect_left(q, hi) > bisect_left(q, lo)


def crosses(legs):
    theme = [
        r
        for r in XS
        if set(r["topics"].split("|"))
        & {"birds", "products", "listing", "ethiopia", "work"}
    ]
    pts = arrays(XS)
    ctx = arrays(theme)
    rows = []
    edges = []
    live = []
    stream_stats = []
    series = []
    for n, rr in legs.items():
        grouped_tx = grouped(rr)
        times = [t["tx_timestamp"] for t, o in grouped_tx]
        observed = 0
        expect = 0.0
        for v in SHOWS:
            lo, hi = v["a"], v["b"]
            inside = nearby(times, lo, hi)
            match = sum(nearby(times, d, d + hi - lo) for d in alternates(lo)) / len(
                alternates(lo)
            )
            observed += inside
            expect += match
            if inside or match:
                series.append(
                    dict(
                        scope=n,
                        start=v["start"],
                        end=v["end"],
                        title=v["title"],
                        url=v["url"],
                        inside=int(inside),
                        matched=round(match, 6),
                    )
                )
        stream_stats.append(
            dict(
                scope=n, streams=len(SHOWS), overlaps=observed, matched=round(expect, 4)
            )
        )
        for t, oo in grouped_tx:
            x = t["tx_timestamp"]
            h = t["tx_hash"]
            a, b, c, d = neighbors(x, XS, pts)
            e, f, g, j = neighbors(x, theme, ctx)
            overlaps = [v for v in VS if v["a"] <= x < v["b"]]
            nearest = min(
                overlaps or SHOWS,
                key=lambda s: (max(s["a"] - x, x - s["b"], 0), -s["a"]),
            )
            overlap = nearest if overlaps else None
            item = dict(
                scope=n,
                utc=when(t),
                tx=h,
                ada=amount(sum(map(value, oo))),
                outputs=len(oo),
                block=t["block_height"],
                explorer=link(h),
                prior_post=a,
                prior_post_delta_s=b,
                next_post=c,
                next_post_delta_s=d,
                prior_topic=e,
                prior_topic_delta_s=f,
                next_topic=g,
                next_topic_delta_s=j,
                nearest_video=nearest["url"],
                title=nearest["title"],
                start_delta_s=nearest["a"] - x,
                end_delta_s=nearest["b"] - x,
                during_link=overlap["url"] + "&t=" + str(x - overlap["a"]) + "s"
                if overlap
                else "",
            )
            item["all_live_links"] = "|".join(
                v["url"] + "&t=" + str(x - v["a"]) + "s" for v in overlaps
            )
            rows.append(item)
            if overlap:
                live.append(item)
            for o in oo:
                edges.append(
                    dict(
                        scope=n,
                        **details(t, o),
                        destination=label(addr(o))
                        if addr(o) in ROLES
                        else label(key(o)),
                        **track(o),
                    )
                )
    save(
        "cross-reference.csv",
        sorted(rows, key=lambda z: (z["utc"], z["tx"], z["scope"])),
    )
    save(
        "broadcast-overlap.csv",
        sorted(live, key=lambda z: (z["utc"], z["tx"], z["scope"])),
    )
    save("broadcast-tests.csv", stream_stats)
    save("broadcast-controls.csv", series)
    save(
        "transfers.csv",
        sorted(edges, key=lambda z: (z["utc"], z["tx"], z["index"], z["scope"])),
    )
    print(
        len(rows),
        len(edges),
        "overlaps",
        [
            (r["scope"], r["overlaps"], r["matched"])
            for r in stream_stats
            if r["overlaps"]
        ],
    )
    print(
        [
            (r["scope"], r["utc"], r["ada"], r["title"])
            for r in live
            if r["scope"] in ("POOLS", "OPERATIONS", "CONTRACTS", "DEPOSIT")
        ][:15]
    )


def get_days(start, end):
    return [
        utc(z)[:10]
        for z in range(stamp(start + " 00:00:00"), stamp(end + " 00:00:00") + 1, 86400)
    ]


def distribution(groups):
    # Conditional on the count of topic days within each month-weekday group.
    form = {0: Fraction(1)}
    for m, k, n in groups:
        prob = {
            i: Fraction(comb(k, i) * comb(m - k, n - i), comb(m, n))
            for i in range(max(0, n + k - m), min(n, k) + 1)
        }
        nxt = defaultdict(Fraction)
        for i, a in form.items():
            for j, b in prob.items():
                nxt[i + j] += a * b
        form = nxt
    assert sum(form.values()) == 1
    return form


def qtile(p, q):
    tot = 0
    for z in sorted(p):
        tot += p[z]
        if tot >= q:
            return z


def tests(legs):
    daily = {
        d: dict(utc=d, weekday=dt.date.fromisoformat(d).strftime("%a"))
        for d in get_days("2017-09-27", "2026-12-13")
    }
    indicators = {
        "any_post": {r["utc"][:10] for r in XS},
        **{
            name: {r["utc"][:10] for r in XS if name in r["topics"]}
            for name in PATTERNS
        },
        "broadcast": {r["start"][:10] for r in VS},
    }
    for name, series in indicators.items():
        for d, k in daily.items():
            k[name] = int(d in series)
    by = {}
    for n, rr in legs.items():
        amounts = Counter()
        for t, o in rr:
            amounts[day(t)] += value(o)
        by[n] = amounts
        for d, k in daily.items():
            k[n + "_ada"] = amount(amounts[d])
    save("calendar.csv", daily.values())
    out = []
    suites = [
        (
            "2021-01-01",
            "2021-12-31",
            [
                ("SOURCE", 0),
                ("POOLS", 0),
                ("POOLS", 10),
                ("POOLS", 100),
                ("POOL_OTHER", 10),
                ("HUB", 0),
                ("INTERMEDIARY_IN", 0),
            ],
        ),
        ("2023-01-01", "2026-11-30", [("OPERATIONS", 1), ("OPERATIONS", 10)]),
        ("2025-12-01", "2026-11-30", [("CONTRACTS", 0), ("DEPOSIT", 1)]),
    ]
    for first, last, series in suites:
        dd = get_days(first, last)
        groups = defaultdict(set)
        for d in dd:
            groups[(d[:7], daily[d]["weekday"])].add(d)
        for n, lim in series:
            moved = {d for d in dd if by[n][d] >= max(1, lim * 10**12)}
            for theme, dates in indicators.items():
                topic = set(dd) & dates
                if not topic:
                    continue
                combos = [
                    (len(m), len(m & moved), len(m & topic))
                    for m in groups.values()
                    if m & topic
                ]
                p = distribution(combos)
                x = len(moved & topic)
                leave_out = sum(
                    (k * n - len(m & topic & moved)) / (len(m) - 1)
                    for m in groups.values()
                    for k, n in [(len(m & moved), len(m & topic))]
                )
                item = dict(
                    start=first,
                    end=last,
                    scope=n,
                    minimum_daily_millions=lim,
                    topic=theme,
                    topic_days=len(topic),
                    movement_days=len(moved),
                    observed=x,
                    alternative_weekday_mean=round(leave_out, 4),
                    conditional_mean=round(float(sum(i * q for i, q in p.items())), 4),
                    low_95=qtile(p, Fraction(1, 40)),
                    high_95=qtile(p, Fraction(39, 40)),
                    upper_tail=round(float(sum(q for i, q in p.items() if i >= x)), 6),
                )
                out.append(item)
                if theme == "birds" and first == "2021-01-01":
                    print(
                        n,
                        lim,
                        x,
                        round(leave_out, 2),
                        item["low_95"],
                        item["high_95"],
                        item["upper_tail"],
                    )
    save("timing-tests.csv", out)


if __name__ == "__main__":
    panels = legs()
    crosses(panels)
    tests(panels)
