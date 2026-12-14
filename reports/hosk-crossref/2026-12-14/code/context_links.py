"""Supplement the author's words with separately identified quotes, reposts and reply context."""

from media import *
from bisect import bisect_left
from collections import defaultdict

WORK = I / "reference-tags.csv.gz"
RULES = {
    **PATTERNS,
    "price": r"\$\s*3(?:\.0{1,4})?\b|\bthree dollars\b|\bADA\b.{0,30}\b(?:price|ath)\b|\b(?:price|ath)\b.{0,30}\bADA\b",
}


def tagged(s):
    bare = re.sub(r"https?://\S+|@\w+", "", s or "")
    return "|".join(k for k, p in RULES.items() if re.search(p, bare, re.I))


def extract():
    db = sqlite3.connect(
        "file:" + str(T / "full/posts.db") + "?mode=ro&immutable=1", uri=True
    )
    db.row_factory = sqlite3.Row
    xx = {r["id"]: r for r in db.execute("select * from posts order by created_at,id")}
    refs = {r["id"]: r for r in db.execute("select * from refs")}
    assert (len(xx), len(refs)) == (31612, 16732)
    rows = []
    for h, r in xx.items():
        row = dict(
            utc=utc(stamp(r["created_at"])),
            post=h,
            own=""
            if r["retweeted_id"] or r["full_text"].lower().startswith("rt @")
            else tagged(r["full_text"]),
        )
        for kind, col in [
            ("quote", "quoted_id"),
            ("repost", "retweeted_id"),
            ("reply", "reply_to"),
        ]:
            rid = r[col]
            text = (
                refs[rid]["text"]
                if rid in refs
                else xx[rid]["full_text"]
                if rid in xx
                else None
            )
            row[kind] = rid or ""
            row[kind + "_available"] = "" if not rid else int(text is not None)
            row[kind + "_tags"] = tagged(text)
        rows.append(row)
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    WORK.write_bytes(gzip.compress(s.getvalue().encode(), mtime=0))
    # Cite short spans with their actual authors. Context is never assigned to the account quoting it.
    evidence = []
    for p, k, phrase in [
        ("1433305153478795269", "quoted_id", "Will $ADA break $3 by the end of 2021?"),
        (
            "1433180578917109771",
            "retweeted_id",
            "Testnet now officially supports #Plutus #smartcontracts",
        ),
        ("1365001664747302913", "quoted_id", "People keep asking for the birds"),
    ]:
        r = xx[p]
        q = refs[r[k]]
        assert phrase in q["text"]
        evidence.append(
            dict(
                utc=utc(stamp(r["created_at"])),
                post=p,
                reference=q["id"],
                relation=k,
                reference_utc=utc(stamp(q["created_at"])),
                excerpt=phrase,
                url="https://x.com/IOHK_Charles/status/" + p,
                source="https://x.com/i/status/" + q["id"],
                post_sha256=sha(r["full_text"].encode()),
                reference_sha256=sha(q["text"].encode()),
            )
        )
    save("reference-sources.csv", evidence)


def test():
    with gzip.open(WORK, "rt") as f:
        tags = list(csv.DictReader(f))
    assert len(tags) == len(set(z["post"] for z in tags)) == 31612
    ret = []
    for k in ["quote", "repost", "reply"]:
        for y in ["all", "2021"]:
            rr = [v for v in tags if v[k] and (y == "all" or v["utc"].startswith(y))]
            ret.append(
                dict(
                    link=k,
                    year=y,
                    links=len(rr),
                    available=sum(v[k + "_available"] == "1" for v in rr),
                    missing=sum(v[k + "_available"] == "0" for v in rr),
                )
            )
    save("reference-coverage.csv", ret)
    original = {v["post"]: v for v in tags}
    for r in read(I / "reference-sources.csv"):
        row = original[r["post"]]
        k = {"quoted_id": "quote", "retweeted_id": "repost"}[r["relation"]]
        assert row["utc"] == r["utc"] and row[k] == r["reference"]
        # Timestamps independently encoded in the two X IDs.
        for field, ts in [("post", "utc"), ("reference", "reference_utc")]:
            assert utc(((int(r[field]) >> 22) + 1288834974657) // 1000) == r[ts]
    assert "price" in original["1433305153478795269"]["quote_tags"]
    full = [
        r for r in tags if any(r[k + "_tags"] for k in ["quote", "repost", "reply"])
    ]
    panels = defaultdict(dict)
    for name in ("POOLS", "HUB", "OPERATIONS", "CONTRACTS", "DEPOSIT"):
        rr = sorted(
            (stamp(r["utc"]), r["tx"], r["ada"])
            for r in read(I / "cross-reference.csv")
            if r["scope"] == name
        )
        panels[name] = [v[0] for v in rr], rr
    out = []
    for p in full:
        t = stamp(p["utc"])
        row = dict(**p, url="https://x.com/IOHK_Charles/status/" + p["post"])
        for name, (times, rr) in panels.items():
            j = bisect_left(times, t)
            for side, z in [
                ("prior", rr[j - 1] if j else None),
                ("next", rr[j] if j < len(rr) else None),
            ]:
                stem = name + "_" + side
                valid = z is not None and abs(z[0] - t) <= 7 * 86400
                row[stem + "_s"] = z[0] - t if valid else ""
                row[stem + "_tx"] = z[1] if valid else ""
                row[stem + "_ada"] = z[2] if valid else ""
        out.append(row)
    save("reference-links.csv", out)
    stats = []
    groups = {
        "author words": ["own"],
        "plus quotes": ["own", "quote_tags"],
        "plus quotes and reposts": ["own", "quote_tags", "repost_tags"],
        "include reply parents": ["own", "quote_tags", "repost_tags", "reply_tags"],
    }
    for key in RULES:
        for name, cols in groups.items():
            subjects = [r for r in tags if any(key in r[k].split("|") for k in cols)]
            tt = [stamp(r["utc"]) for r in subjects]
            dd = {r["utc"][:10] for r in subjects if r["utc"].startswith("2021")}
            for scope in ["POOLS", "HUB"]:
                periods = defaultdict(list)
                for t, h, ada in panels[scope][1]:
                    if utc(t).startswith("2021"):
                        periods[utc(t)[:10]].append((t, lovelace(ada)))
                for cutoff in [0, 10]:
                    shift_total = earlier = dates = shift_day = real_day = 0
                    for d, events in periods.items():
                        if sum(i for _, i in events) < cutoff * 10**12:
                            continue
                        dates += 1
                        z = events[0][0]
                        offsets = [
                            i * 604800
                            for i in range(-4, 5)
                            if i and utc(z + i * 604800)[:7] == d[:7]
                        ]

                        def before(shift):
                            return int(
                                any(
                                    bisect_left(tt, t + shift)
                                    > bisect_left(tt, t + shift - 86400)
                                    for t, n in events
                                )
                            )

                        earlier += before(0)
                        shift_total += sum(map(before, offsets)) / len(offsets)
                        real_day += int(d in dd)
                        shift_day += sum(utc(z + s)[:10] in dd for s in offsets) / len(
                            offsets
                        )
                    stats.append(
                        dict(
                            topic=key,
                            year=2021,
                            words=name,
                            topic_days=len(dd),
                            scope=scope,
                            minimum_millions=cutoff,
                            days=dates,
                            same_day=real_day,
                            alternative_same_day=round(shift_day, 4),
                            prior_24h=earlier,
                            alternative_prior=round(shift_total, 4),
                        )
                    )
    save("reference-tests.csv", stats)
    print("reference-tagged", len(out))


if __name__ == "__main__":
    if "--extract" in sys.argv:
        extract()
    test()
