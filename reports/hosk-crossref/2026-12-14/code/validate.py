"""Fast file, table, link and optional PDF layout checks. No external queries."""

import csv, sys, re, zipfile, gzip, hashlib, json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from decimal import Decimal
from collections import Counter

if sys.flags.optimize:
    raise RuntimeError("Remove -O for validation")
root = Path(__file__).resolve().parent.parent
data = root / "data"


def rows(k):
    with (data / (k + ".csv")).open() as f:
        return list(csv.DictReader(f))


def check_target(t):
    q = urlsplit(t)
    if q.scheme:
        assert q.scheme == "https" and q.netloc, t
    elif q.path:
        p = (root / q.path).resolve()
        assert p.is_relative_to(root.parents[2]), p
        assert p.is_dir() if q.path.endswith("/") else p.is_file(), p


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "href" in a:
            self.links.append(a["href"])
        if "id" in a:
            self.ids.append(a["id"])


def run():
    pages = set()
    urls = set(v["url"] for v in rows("citations"))
    for n in ["REPORT.html", "brief.html", "ledger.html"]:
        src = (root / n).read_text()
        a = Links()
        a.feed(src)
        a.close()
        for t in a.links:
            check_target(t)
            if t.startswith("#"):
                assert t[1:] in a.ids
        if n == "REPORT.html":
            pages = {s for s in a.ids if re.fullmatch("p[0-9]+", s)}
            assert pages == {f"p{i}" for i in range(1, 25)}
            assert urls == {t for t in a.links if t.startswith("https:")}
        if n == "ledger.html":
            assert not set(re.findall("REPORT.html#(p[0-9]+)", src)) - pages
    for t in re.findall(r"\]\(([^)]+)\)", (root / "README.md").read_text()):
        check_target(t)
    for z in data.rglob("*.zip"):
        with zipfile.ZipFile(z) as f:
            assert f.testzip() is None
            assert len(f.namelist()) == len(set(f.namelist()))
            assert not any(
                Path(q).is_absolute() or ".." in Path(q).parts for q in f.namelist()
            )
    baseline = data / "baseline/evidence"
    for path, expected in [("koios/responses.zip", 433), ("coinbase-week.zip", 24)]:
        with zipfile.ZipFile(baseline / path) as pack:
            internal = "requests.jsonl" in pack.namelist()
            manifest = (
                pack.read("requests.jsonl")
                if internal
                else (baseline / "koios/requests.jsonl").read_bytes()
            )
            records = [json.loads(line) for line in manifest.splitlines()]
            assert len(records) == len({r["file"] for r in records}) == expected
            assert {r["file"] for r in records} == set(pack.namelist()) - {
                "requests.jsonl"
            }
            for r in records:
                raw = gzip.decompress(pack.read(r["file"]))
                assert hashlib.sha256(raw).hexdigest() == r["sha256"]
    main = {r["tx"] for r in rows("transaction-index")}
    extra = {r["tx"] for r in rows("route-supplement")}
    assert (len(main), len(extra), len(main & extra), len(main | extra)) == (
        34873,
        105,
        2,
        34976,
    )
    assert all(not Decimal(r["balance_difference"]) for r in rows("transaction-index"))
    assert len(rows("route-check")) == 85
    assert all(
        u.rsplit("/", 1)[-1] in main | extra for u in urls if "/transaction/" in u
    )
    for k, facts in {
        "statements": 62,
        "funding": 119,
        "by-year": 10,
        "movement-days": 51,
        "hub-lags": 112,
        "reference-links": 1258,
        "show-selection": 36,
        "contract-receipts": 60,
    }.items():
        assert len(rows(k)) == facts, k
    rr = rows("cross-reference")
    assert len(rr) == 5376 and len({r["tx"] for r in rr}) == 4401
    verified = [r for r in rows("pools") if r["file_checked"] == "True"]
    keys = {v[k] for v in verified for k in ["owner", "reward"]}
    assert (len(verified), len({v["pool"] for v in verified}), len(keys)) == (
        41,
        35,
        38,
    )
    group = [q for q in rows("pool-outs") if q["in_exclusive_total"] == "True"]
    assert all(
        set(r[k].split("|")) - {""} <= keys
        for r in group
        for k in ["input_credentials", "reward_credentials"]
    )
    assert sum(Decimal(q["ada"]) for q in group) == Decimal("2194789685.009696")
    assert set(r["tx"] for r in group) == set(
        r["tx"] for r in rr if r["scope"] == "POOLS"
    )
    delta = Counter()
    for q in rows("swap-ledger"):
        delta[q["role"]] += Decimal(q["ada"]) * (1 if q["side"] == "outputs" else -1)
    assert delta["pool"] == Decimal("14177.677089")
    assert delta["identified payment address"] == Decimal("-14178.562962")
    assert all(r["family_p"] == "0.06422352" for r in rows("show-selection"))
    assert len(rows("reference-sources")) == 3
    assert not any(t["label"] or t["script"] == "True" for t in rows("route-steps"))
    named = {r["address"] for r in rows("f26-addresses")}
    matches = Counter(
        (r["group"], r["hop_after_hub"])
        for r in rows("route-steps")
        if r["address"] in named
    )
    assert matches == {("Welcome 21", "1"): 15, ("Welcome 21", "2"): 18}
    first = rows("wallet-a-spends")
    assert len(first) == len({r["tx"] for r in first}) == 322
    assert sum(int(r["other_inputs"]) > 0 for r in first) == 249
    assert len({v for r in first for v in r["hub_outputs"].split("|")}) == 357
    assert all(r["address"] in named for r in first)
    assert {r["tx"] for r in first} == {
        r["tx"] for r in rr if r["scope"] == "WALLET_A_NEXT"
    }
    if "--pdf" in sys.argv:
        import pymupdf

        d = pymupdf.open(root / "REPORT.pdf")
        assert len(d) == 24
        pdf_links = set()
        for i, page in enumerate(d, 1):
            raw = page.get_text()
            assert (
                f"{i:02d} / 24" in " ".join(raw.split())
                and raw.count("ABCDE") >= 1
                and "�" not in raw
            )
            for l in page.get_links():
                if l.get("uri"):
                    pdf_links.add(l["uri"])
                if "page" in l:
                    assert 0 <= l["page"] < 24, l
            footer = page.search_for("ABCDE")[-1].y0
            for x0, y0, x1, y1, word, *_ in page.get_text("words"):
                assert (
                    39 < x0 < x1 < page.rect.width - 39
                    and 21 < y0 < y1 < page.rect.height - 21
                ), (i, word, x0, x1)
                if y0 < footer - 8:
                    assert y1 < footer - 8, (i, word, y1, footer)
        assert pdf_links == urls, (pdf_links - urls, urls - pdf_links)
    assert (root / "REPORT.pdf").read_bytes().startswith(b"%PDF-")
    print(
        "Verified 24 sections,",
        len(urls),
        "external links, local targets, receipt indexes, key totals and archives.",
    )


if __name__ == "__main__":
    run()
