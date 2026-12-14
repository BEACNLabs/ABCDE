"""Build an ID-only post calendar and the timed video register. Requires private SQLite sources."""

from ledger import *
import sqlite3, io

PATTERNS = {
    "birds": r"\b(?:birds?|turacos?|ornitholog\w*)\b",
    "ethiopia": r"\b(?:ethiopi\w*|atala|prism)\b",
    "listing": r"\bcoinbase\w*\b",
    "products": r"\b(?:dapps?|alonzo|goguen|iele|babel|voltaire|daedalus|hydra|plutus|erc.?20|smart contracts?)\b",
    "sale_terms": r"\b(?:sold|sell(?:ing|s)?|liquidat\w*|dump(?:ed|ing|s)?|vest(?:ed|ing)?|divest\w*|payroll|buyout)\b",
    "work": r"\b(?:acropolis|tiered (?:pric\w*|fees?)|leios|lightning|core development|engineering proposal)\b",
}


def stamp(s):
    return int(
        dt.datetime.fromisoformat(s.replace(" ", "T")[:19] + "+00:00").timestamp()
    )


def topics(s):
    s = re.sub(r"https?://\S+|@\w+", "", s)
    return "|".join(k for k, p in PATTERNS.items() if re.search(p, s, re.I))


def index_posts():
    db = sqlite3.connect(
        "file:" + str(T / "full/posts.db") + "?mode=ro&immutable=1", uri=True
    )
    db.row_factory = sqlite3.Row
    old = sqlite3.connect(
        "file:" + str(T / "posts.db") + "?mode=ro&immutable=1", uri=True
    )
    for c in [db, old]:
        assert c.execute("pragma integrity_check").fetchone()[0] == "ok"
    prior = set(x[0] for x in old.execute("select id from posts"))
    new = set(x[0] for x in db.execute("select id from posts"))
    assert len(new) == 31612 and len(prior) == 1588 and prior < new
    keep = []
    for r in db.execute("select * from posts order by created_at,id"):
        if r["retweeted_id"] or r["full_text"].lower().startswith("rt @"):
            continue
        start = stamp(r["created_at"])
        keep.append(
            dict(
                utc=utc(start),
                id=r["id"],
                kind="reply"
                if r["reply_to"]
                else "quote"
                if r["quoted_id"]
                else "post",
                topics=topics(r["full_text"]),
            )
        )
    assert len(keep) == 26719
    prev = {r["id"]: r for r in read(D / "post-index.csv")}
    for r in keep:
        if r["id"] in prev:
            assert r["utc"] == prev[r["id"]]["utc"]
            assert (
                "|".join(k for k in r["topics"].split("|") if k != "work")
                == prev[r["id"]]["topics"]
            )
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=list(keep[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(keep)
    (I / "post-times.csv.gz").write_bytes(gzip.compress(f.getvalue().encode(), mtime=0))
    print(len(new), len(keep), len(prior), len(prev))


def video_times():
    src = [json.loads(x) for x in (T / "iog/streams.jsonl").read_text().splitlines()]
    prior = {r["video"]: r for r in read(D / "streams.csv")}
    rr = []
    for q in src:
        if q["channel"] != "Charles Hoskinson" or q["live_status"] != "was_live":
            continue
        v = q["id"]
        lo = q["release_timestamp"]
        hi = lo + q["duration"]
        method = "start+duration"
        if v in prior:
            assert utc(lo) == prior[v]["start"]
            hi = stamp(prior[v]["end"])
            method = prior[v]["end_source"]
        assert hi > lo
        rr.append(
            dict(
                start=utc(lo),
                end=utc(hi),
                method=method,
                video=v,
                title=q["title"],
                url="https://www.youtube.com/watch?v=" + v,
            )
        )
    assert len(rr) == len({q["video"] for q in rr}) == 651 and set(prior) <= {
        q["video"] for q in rr
    }
    save("broadcasts.csv", sorted(rr, key=lambda r: r["start"]))
    print(len(rr), Counter(q["method"] for q in rr))


if __name__ == "__main__":
    index_posts()
    video_times()
