"""Recompute and verify the published tables against the frozen snapshots without network access."""

import os, sys

assert __debug__, "Assertions are required"
if sys.flags.optimize:
    raise RuntimeError("Remove -O for verification")
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
if "--write" not in sys.argv:
    os.environ["CHECK_ONLY"] = "1"
from model import *
import reconcile, routing, programs, settlement, legacy, depth_flow, labels_review, match, timing, shows, context, listing, follow


def integrity():
    manifest = [json.loads(line) for line in FROZEN.read("requests.jsonl").splitlines()]
    assert len({r["file"] for r in manifest}) == len(manifest) == 2689
    assert set(FROZEN.namelist()) == {r["file"] for r in manifest} | {"requests.jsonl"}
    counts = Counter()
    for r in manifest:
        path = r["url"].removeprefix("https://")
        base, ep = path.split("/api/v1/")
        assert base in (NET, PUBLIC)
        assert name(ep, r["body"], base) == r["file"]
        raw = gzip.decompress(FROZEN.read(r["file"]))
        assert sha(raw) == r["sha256"]
        assert len(json.loads(raw)) == r["rows"]
        counts[base] += 1
    assert len(tx) == 34873
    for h, t in tx.items():
        assert not residual(t), (h, residual(t))
        assert sum(map(value, t["outputs"])) == int(t["total_output"])
        for i in t["inputs"]:
            p = outputs.get(ref(i))
            if p:
                assert (value(i), addr(i)) == (value(p), addr(p))
                assert sp[ref(p)] == h
                assert chronology(tx[ref(i)[0]]) < chronology(t)
    print(
        "cached requests",
        counts,
        "ledger entries",
        len(tx),
        "through",
        when(ordered[-1]),
    )


def reports():
    reconcile.registry()
    reconcile.account_rows()
    reconcile.pool_ledger()
    reconcile.delegations()
    routing.certificates()
    routing.payments()
    routing.combo()
    programs.schedule()
    programs.remittances()
    settlement.check_sale()
    settlement.review()
    legacy.legacy()
    depth_flow.compute()
    labels_review.check()
    labels_review.check_cohort()
    panels = match.legs()
    match.crosses(panels)
    match.tests(panels)
    context.evaluate()
    listing.evaluate()
    timing.near()
    timing.robustness()
    shows.test()
    import multiple, context_links

    multiple.adjust()
    context_links.test()
    follow.review()
    import register

    register.run()
    import continuation

    continuation.check()
    import controls

    controls.controls()


def check():
    assert len(cf) == 311 and gross(cf) == 2194789685009696
    assert not any(is_script(o) for t, o in cf)
    assert not any(is_script(o) for t, o in exit_rows(ordered, {H}))
    assert len(P) == 61 and len(POOL) == 76 and len(POOL_TX) == 341
    assert len(read(I / "returned.csv")) == 31
    assert len(read(I / "show-starts.csv")) == 5
    assert len(read(I / "program-events.csv")) == 295
    assert len(read(I / "contract-receipts.csv")) == 60
    assert len(read(I / "funding.csv")) == 119
    assert (
        len({r["tx"] for r in read(I / "cross-reference.csv") if r["scope"] == "POOLS"})
        == 115
    )
    assert len({r["id"] for r in match.XS}) == 26719
    assert len(match.VS) == 651
    assert len({r["video"] for r in match.VS}) == len(match.VS)
    assert len(match.SHOWS) == 650
    assert [
        (a["video"], b["video"])
        for a, b in zip(match.VS, match.VS[1:])
        if a["b"] > b["a"]
    ] == [("6Xt5k7xHrKI", "xA3bzPcl6LQ"), ("kesrRpXsQI4", "kYAmqrZJkmc")]
    for r in read(I / "cross-reference.csv"):
        time = tx[r["tx"]]["tx_timestamp"]
        assert len(
            r["all_live_links"].split("|") if r["all_live_links"] else []
        ) == sum(v["a"] <= time < v["b"] for v in match.VS)


if __name__ == "__main__":
    integrity()
    reports()
    check()
    print("OK", len(WRITTEN), "recomputed tables")
