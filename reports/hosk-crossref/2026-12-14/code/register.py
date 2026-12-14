"""Reader indexes. The short descriptions below are editorial summaries keyed to archived post IDs."""

from match import *
from settlement import change
from sources import asset
from follow import main_receipt, hub_q, common_third
from itertools import groupby

NOTES = """
1364993393307312133|Promotes payment of fees using native tokens
1365001664747302913|Endorses a post about an overlooked bird
1433305153478795269|Quotes Polymarket asking whether ADA would break $3
1433321944280190976|Questions attention to market capitalization
1433470455315267588|Afghanistan and Cryptocurrency broadcast
946210517823057920|Distinguishes the original sale from IOHK
961270432841125888|Personal sale denial and expected receipt date
961643268445421570|Distinguishes bitcoin sales from IOHK ADA
975051244896247808|Denies both personal and IOHK sales
988913709736132608|Personal sale denial
1090238682274152453|Says IOHK retained its entire allocation
1095869365340246018|Denies an IOHK sale
1132397498033745922|Denies a sale and points to holdings information
1236335821717938176|Personal sale denial
1298806924566237184|Personal sale denial during staking discussion
1358138548654866435|Bird image and comment
1360349550121132033|Another link to the Coming Birds broadcast
1369397063583227911|Turaco photo at the office
1354262473168220168|Bird wordplay in a reply
1358926086864687105|Bob Ross image and bird reference
1360695342283382785|Weekend bird image
1361041351383666694|Comment about protecting birds
1367575123096563713|Asks for patience with expected news
1378411349198303233|Ornithology and history hint
1386023862211538946|Bird reference with a link
1398635372377112576|Morning bird and coffee
1454554124817739782|Jesus bird reference
1357174833822375936|Community delegation announcement
1369307591398985728|Morning Update broadcast
1369402020067766275|Ethiopian identity hint
1371877737040814080|Welcome to Coinbase
1372039271985467395|Governance and Alonzo
1377377383049613316|D=0 milestone
1377378528702853121|D=0 broadcast
1429870380110344193|August 23 broadcast
1499079619902787584|AdaSwap and Gal Gadot welcome
1649465160002838530|Tiered pricing research
1709939654970261978|Hydra scaling broadcast
1934281072549704054|Debate over a proposed treasury conversion
1974303186531111281|Governance joke
1974308538710446183|Osaka reply about Google
2009787102951882903|New Year greeting following January 9
2061905502930694253|Says funding supports third-party companies
2131638414218850761|Discusses ownership and a proposed records review
"""


def annotated():
    notes = {r["url"].split("/")[-1]: r["summary"] for r in read(D / "key-posts.csv")}
    notes.update(dict(line.split("|", 1) for line in NOTES.strip().splitlines()))
    indexed = {v["id"]: v for v in XS}
    assert set(notes) <= set(indexed), set(notes) - set(indexed)
    assert not {
        v["id"] for v in XS if "birds" in v["topics"] and v["utc"].startswith("2021")
    } - set(notes)
    return notes


def curated():
    notes = annotated()
    rr = read(I / "cross-reference.csv")
    by = defaultdict(list)
    for q in rr:
        by[q["scope"]].append(q)
    calendar = {q["utc"]: q for q in read(I / "calendar.csv")}
    out = []
    for r in XS:
        if r["id"] not in notes:
            continue
        anchor = r["at"]
        ent = dict(
            utc=r["utc"],
            post=r["id"],
            summary=notes[r["id"]],
            kind=r["kind"],
            terms=r["topics"],
            url=XBASE + r["id"],
        )
        for name in [
            "POOLS",
            "HUB",
            "MONTHLY_IN",
            "IO_EXACT",
            "OPERATIONS",
            "CONTRACTS",
            "SERVICE_IN",
        ]:
            rows = by[name]
            a = bisect_left([q["utc"] for q in rows], r["utc"])
            ent[name + "_same_day_ada"] = calendar.get(r["utc"][:10], {}).get(
                name + "_ada", ""
            )
            for side, q in [
                ("prior", rows[a - 1] if a else None),
                ("next", rows[a] if a < len(rows) else None),
            ]:
                p = name + "_" + side
                ent[p + "_s"] = stamp(q["utc"]) - anchor if q else ""
                ent[p + "_ada"] = q["ada"] if q else ""
                ent[p + "_tx"] = q["tx"] if q else ""
        out.append(ent)
    save("statements.csv", out)
    return out


def totals():
    calendar = {q["utc"]: q for q in read(I / "calendar.csv")}
    payment_days = grouping(cf, lambda t, o: day(t))
    assert len(payment_days) == 51
    rows = []
    for d, rr in sorted(payment_days.items()):
        c = calendar[d]
        posts = [p for p in XS if p["utc"][:10] == d]
        videos = [v for v in SHOWS if v["start"][:10] == d]
        primary = max(rr, key=lambda z: value(z[1]))
        rows.append(
            dict(
                day=d,
                ada=money(rr),
                outputs=len(rr),
                transactions=len(set(t["tx_hash"] for t, o in rr)),
                first=when(rr[0][0]),
                last=when(rr[-1][0]),
                largest=amount(value(primary[1])),
                largest_tx=primary[0]["tx_hash"],
                largest_recipient=label(key(primary[1])),
                posts=len(posts),
                bird_links="|".join(
                    XBASE + r["id"] for r in posts if "birds" in r["topics"]
                ),
                topic_links="|".join(XBASE + r["id"] for r in posts if r["topics"]),
                shows="|".join(v["url"] for v in videos),
                hub_ada=c["HUB_ada"],
            )
        )
    save("movement-days.csv", rows)
    yearly = []
    for y in range(2017, 2027):
        rr = [(t, o) for t, o in cf if yr(t) == str(y)]
        u = [t for t in POOL_TX if yr(t) == str(y)]
        yearly.append(
            dict(
                year=y,
                days=len({day(t) for t, o in rr}),
                transactions=len({t["tx_hash"] for t, o in rr}),
                outputs=len(rr),
                outgoing_ada=money(rr),
                withdrawn_ada=amount(
                    sum(
                        int(w["amount"])
                        for t in u
                        for w in wd(t)
                        if w["stake_addr"] in POOL
                    )
                ),
                onward_known_spent=sum(ref(o) in sp for t, o in rr),
                onward_known_spent_ada=amount(
                    sum(value(o) for t, o in rr if ref(o) in sp)
                ),
            )
        )
    save("by-year.csv", yearly)


def longrun():
    rr = []
    for q in read(I / "order-legs.csv"):
        if q["step"] != "placement":
            continue
        t = tx[q["tx"]]
        pa = q["address"]
        hs = [
            r["tx"]
            for r in read(I / "order-legs.csv")
            if r["order"] == q["order"] and r["step"] == "settlement"
        ]
        group = [t] + [tx[h] for h in hs]
        net = sum(change(p, pa) for p in group)
        usdm = sum(change(p, pa, asset) for p in group)
        balances = Counter()
        for j in group:
            for side, sign in [("inputs", -1), ("outputs", 1)]:
                for o in j[side]:
                    if addr(o) != pa:
                        continue
                    for a in o.get("asset_list") or []:
                        balances[a["policy_id"] + "." + a["asset_name"]] += sign * int(
                            a["quantity"]
                        )
        rr.append(
            dict(
                token_changes_raw=json.dumps(
                    {k: v for k, v in balances.items() if v}, sort_keys=True
                ),
                utc=when(t),
                order=t["tx_hash"],
                role=label(key(next(i for i in t["inputs"] if addr(i) == pa))),
                address=pa,
                exact_payment_address=pa == VA,
                settlements=len(hs),
                ada_wallet_delta=amount(net),
                usdm_delta=amount(usdm),
                last_settlement=max(map(when, group)),
                fills="|".join(hs),
                url=link(t["tx_hash"]),
            )
        )
    save("order-summary.csv", sorted(rr, key=lambda q: q["utc"]))
    print("orders", len(rr))


def inventory():
    manifest = [json.loads(line) for line in FROZEN.read("requests.jsonl").splitlines()]
    rr = []
    for x in manifest:
        p = x["url"].split("/api/v1/")
        rr.append(
            dict(
                utc=x["utc"],
                service=p[0],
                endpoint=p[1].split("?")[0],
                rows=x["rows"],
                file=x["file"],
                response_sha256=x["sha256"],
            )
        )
    save("queries.csv", rr)
    seen = defaultdict(set)
    for r in manifest:
        if r["file"].startswith("tx_info-"):
            for t in json.loads(gzip.decompress(FROZEN.read(r["file"]))):
                seen[t["tx_hash"]].add(r["file"])
    for filename in [
        D / "evidence/koios/responses.zip",
        D / "evidence/coinbase-week.zip",
    ]:
        with zipfile.ZipFile(filename) as pack:
            for q in pack.namelist():
                if not q.endswith("json.gz"):
                    continue
                for t in json.loads(gzip.decompress(pack.read(q))):
                    if "inputs" in t and "outputs" in t:
                        seen[t["tx_hash"]].add(filename.name + "/" + q)
    assert set(seen) == set(tx)
    rr = [
        dict(
            tx=t["tx_hash"],
            utc=when(t),
            block=t["block_height"],
            input_count=len(t["inputs"]),
            output_count=len(t["outputs"]),
            total_output_ada=amount(t["total_output"]),
            balance_difference=amount(residual(t)),
            evidence="|".join(sorted(seen[t["tx_hash"]])),
        )
        for t in ordered
    ]
    save("transaction-index.csv", rr)


def run():
    totals()
    curated()
    longrun()
    inventory()


if __name__ == "__main__":
    run()
