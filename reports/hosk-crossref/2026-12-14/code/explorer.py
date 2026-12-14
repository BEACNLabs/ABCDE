"""Assemble a network-independent index. Only public hyperlinks leave the document."""

from ledger import *

ROOT = I.parent
SCOPES = {
    "POOLS": "All 76 pool credentials",
    "SOURCE": "February 2021 reward credential",
    "INTERMEDIARY_IN": "Pool → intermediary",
    "INTERMEDIARY": "Intermediary → outside",
    "PAIR": "Pool → two Byron recipients",
    "MONTHLY_IN": "Nine recurring receipts",
    "MONTHLY_FORWARD": "Monthly recipient → outside",
    "HUB": "Distribution hub → outside",
    "WALLET_A": "Hub → Wallet A (F27)",
    "WALLET_A_NEXT": "First spends → three F26 addresses",
    "COMMUNITY": "Pool → 100 delegation accounts",
    "POOL_OTHER": "Pool → other destinations",
    "COMMUNITY_RETURN": "100 delegation accounts → outside",
    "COLLECTOR": "2022 collector → outside",
    "OPERATING_2020": "2020 operating link",
    "RELAY_L": "First staking relay",
    "RELAY_C": "Second staking relay",
    "OPERATIONS": "Combined operating group",
    "IO_EXACT": "Documented IO payment address",
    "IO_RELATED": "March 2023 funding credential",
    "INVOICE": "Infrastructure invoice credential",
    "SUCCESSOR": "Later project recipient",
    "CONTRACTS": "13 contracts → project recipients",
    "DEPOSIT": "Project recipient → shared service",
    "JANUARY": "January 2026 staging credential",
    "JAN_RECIPIENTS": "Four January recipients → outside",
    "NEXT_PAIR": "Two later accounts → outside",
    "SERVICE_IN": "21 receipts at second address",
    "SERVICE_LARGE": "Next payments of at least 1M",
    "SERVICE_RETURN": "Third address → first or second",
}


def build():
    payments = read(I / "cross-reference.csv")
    edges = read(I / "transfers.csv")
    videos = read(I / "broadcasts.csv")
    statements = read(I / "statements.csv")
    chosen = {r["post"]: r["summary"] for r in statements}
    shows = {r["video"]: r for r in videos}
    orders = {q["order"]: q for q in read(I / "order-summary.csv")}
    notes = {
        q["tx"]: q["project"] + " · " + q["milestones"]
        for q in read(I / "contract-receipts.csv")
    }
    for q in read(I / "dollar-payments.csv"):
        notes[q["tx"]] = (
            "Coinbase ADA/USD range in this UTC minute was $"
            + q["low_usd"]
            + " to $"
            + q["high_usd"]
            + ". Market context only. "
            + (
                "This output traces to the August 23 pool transfer."
                if q["august_23_min"] == q["ada"]
                else "This output has mixed ancestry."
            )
        )
    for q in read(I / "welcome-payments.csv"):
        notes[q["tx"]] = (
            "From the 100M branch sent after the welcome, this output required at least "
            + q["floor_from_100m"]
            + " ADA."
        )
    for q in read(I / "wallet-a-spends.csv"):
        notes[q["tx"]] = (
            "F26 "
            + q["f26_role"]
            + " received this output. "
            + (
                "This spend includes a receipt from the 100M branch. "
                if q["from_welcome_branch"] == "True"
                else ""
            )
            + q["other_inputs"]
            + " other inputs. This is a gross output, with no record of a trade."
        )
    relevant = {
        r[q].split("/")[-1]
        for r in payments
        for q in ["prior_post", "next_post", "prior_topic", "next_topic"]
    }
    relevant.update(chosen)
    with gzip.open(I / "post-times.csv.gz", "rt") as f:
        posts = {
            r["id"]: [r["utc"], r["kind"], r["topics"], chosen.get(r["id"], "")]
            for r in csv.DictReader(f)
            if r["id"] in relevant
        }
    points = defaultdict(list)
    checked = {
        (r["tx"], r["index"]): r["is_spent"] for r in read(I / "spent-checks.csv")
    }
    for r in edges:
        state = (
            "spent"
            if r["spent_tx"]
            else (
                "unspent at check"
                if checked.get((r["tx"], r["index"])) == "False"
                else "spend absent from this selection"
            )
        )
        points[r["scope"], r["tx"]].append(
            [
                r[f]
                for f in (
                    "index",
                    "ada",
                    "address",
                    "stake",
                    "destination",
                    "spent_tx",
                    "spent_utc",
                )
            ]
            + [state]
        )
    library = []
    for r in payments:
        h = r["tx"]
        u = r["scope"]
        z = points[u, h]
        assert len(z) == int(r["outputs"]) and sum(
            lovelace(o[1]) for o in z
        ) == lovelace(r["ada"])
        video = r["nearest_video"].split("v=")[-1]
        assert video in shows
        row = dict(
            t=r["utc"],
            h=h,
            s=u,
            q=r["ada"],
            b=int(r["block"]),
            v=video,
            e=z,
            m=notes.get(h, ""),
            l=r["all_live_links"],
            p=[
                r[k].split("/")[-1]
                for k in ("prior_post", "next_post", "prior_topic", "next_topic")
            ],
        )
        library.append(row)
    assert set(SCOPES) == set(r["s"] for r in library)
    body = dict(
        rows=library,
        posts=posts,
        videos=shows,
        scopes=SCOPES,
        orders=orders,
        statements=list(chosen),
        market=read(I / "listing-events.csv"),
    )
    tpl = Path(__file__).with_name("ledger-template.html").read_text()
    html = tpl.replace(
        "<!--DATA-->",
        json.dumps(body, separators=(",", ":"), ensure_ascii=False).replace(
            "<", "\\u003c"
        ),
    )
    if os.environ.get("CHECK_ONLY") == "1":
        assert (ROOT / "ledger.html").read_text() == html
    else:
        (ROOT / "ledger.html").write_text(html)
    print(
        "Index",
        len(library),
        "rows",
        len(points),
        "groups",
        len(posts),
        "referenced posts",
    )


if __name__ == "__main__":
    build()
