"""Confirm which outputs moved after the known recipients spent their receipts."""

from receipts import *
from labels_review import tags
from functools import lru_cache

WORK = T / "iog/after"
ARCHIVE = I / "after.zip"


def roots():
    sep = [
        (t, o)
        for t, o in september()
        if "2021-09-02 05:53" <= when(t) <= "2021-09-02 12:54"
    ]
    assert gross(sep) == 9698928518745 and len(sep) == 9
    return {"September nine": sep, "Welcome 21": route_outputs()}


def targets(group):
    return [
        (tx[h], o)
        for h in sorted({sp[ref(i)] for t, i in group}, key=lambda h: chronology(tx[h]))
        for o in raw_out(tx[h])
    ]


LK = "https://cardano-mainnet.blockfrost.io/api/v0/txs/"


def collect():
    """Only for refreshing the documented public-chain responses in a separate working copy."""
    import requests

    WORK.mkdir(exist_ok=True, parents=True)
    client = requests.Session()
    key = Path(os.environ["CHAIN_PROJECT_FILE"]).read_text().strip()
    index = []

    def get(url, body=None):
        assert (
            url.startswith(LK)
            if body is None
            else url in ["https://" + h + "/api/v1/tx_info" for h in [NET, PUBLIC]]
        )
        n = sha(json.dumps([url, body], sort_keys=True).encode())[:22] + ".json.gz"
        f = WORK / n
        if not f.is_file():
            for i in range(4):
                try:
                    if body is None:
                        r = client.get(
                            url,
                            headers={"project_id": key},
                            allow_redirects=False,
                            timeout=20,
                        )
                    else:
                        r = client.post(url, json=body, timeout=29)
                    if r.status_code == 429:
                        time.sleep(10)
                    r.raise_for_status()
                    assert r.status_code == 200 and key.encode() not in r.content
                    assert isinstance(r.json(), dict if body is None else list)
                    f.write_bytes(gzip.compress(r.content, mtime=0))
                    break
                except requests.RequestException as e:
                    if i == 3:
                        raise
                    time.sleep(2**i)
        raw = gzip.decompress(f.read_bytes())
        index.append(
            dict(
                utc=dt.datetime.fromtimestamp(f.stat().st_mtime, UTC).isoformat(),
                url=url,
                body=body,
                file=n,
                sha256=sha(raw),
            )
        )
        return json.loads(raw)

    def spenders(roots):
        destinations = set()
        for j, h in enumerate(sorted(roots)):
            data = get(LK + h + "/utxos")
            assert data["hash"] == h
            for o in data["outputs"]:
                if o.get("consumed_by_tx"):
                    destinations.add(o["consumed_by_tx"])
        return destinations

    def details_for(hashes):
        out = {}
        for p in chunks(sorted(hashes), 13):
            body = dict(
                _tx_hashes=p,
                _inputs=True,
                _assets=True,
                _metadata=True,
                _certs=True,
                _withdrawals=True,
            )
            rr = get("https://" + NET + "/api/v1/tx_info", body)
            assert {r["tx_hash"] for r in rr} == set(p)
            out.update({r["tx_hash"]: r for r in rr})
        return out

    original = roots()
    first = {name: {sp[ref(o)] for t, o in g} for name, g in original.items()}
    second = {name: spenders(hs) for name, hs in first.items()}
    r = details_for(set.union(*second.values()))
    print("next layer", [(k, len(v)) for k, v in second.items()], flush=True)
    more = spenders(second["September nine"])
    print("one step further", len(more), flush=True)
    details_for(more - set(r))
    with zipfile.ZipFile(ARCHIVE, "w") as z:
        entries = {r["file"]: r for r in index}
        for f in entries:
            z.write(WORK / f, f)
        z.writestr("index.json", json.dumps(list(entries.values()), sort_keys=True))


if __name__ == "__main__" and "--collect" in sys.argv:
    collect()


def check():
    """Separate supplemental ledger. One direct spent-by lookup per parent transaction."""
    seen = {}
    bodies = {}
    links = {}
    files = {}
    with zipfile.ZipFile(ARCHIVE) as z:
        raw = json.loads(z.read("index.json"))
        assert {r["file"] for r in raw} | {"index.json"} == set(z.namelist())
        for r in raw:
            u = r["url"]
            f = r["file"]
            blob = gzip.decompress(z.read(f))
            assert sha(blob) == r["sha256"]
            assert (
                sha(json.dumps([u, r["body"]], sort_keys=True).encode())[:22]
                + ".json.gz"
                == f
            )
            item = json.loads(blob)
            if u.startswith(LK):
                assert u == LK + item["hash"] + "/utxos" and r["body"] is None
                links[item["hash"]] = item
                files[item["hash"]] = f
            else:
                assert u == "https://" + NET + "/api/v1/tx_info"
                assert {j["tx_hash"] for j in item} == set(r["body"]["_tx_hashes"])
                for j in item:
                    h = j["tx_hash"]
                    assert residual(j) == 0
                    assert sum(map(value, j["outputs"])) == int(j["total_output"])
                    if h in tx:
                        for s in ["inputs", "outputs"]:
                            assert sorted(
                                (ref(o), addr(o), value(o)) for o in j[s]
                            ) == sorted((ref(o), addr(o), value(o)) for o in tx[h][s])
                    bodies[h] = j
                    seen[h] = f
    extension = {**tx, **bodies}
    idx = index(extension)
    for h, j in bodies.items():
        for i in j["inputs"]:
            if ref(i)[0] in extension:
                p = extension[ref(i)[0]]
                assert chronology(p) < chronology(j)
                (o,) = [o for o in p["outputs"] if ref(o) == ref(i)]
                assert (value(o), addr(o)) == (value(i), addr(i))
    for h, m in links.items():
        j = extension[h]
        assert {
            (
                int(o["output_index"]),
                o["address"],
                int(
                    next(k["quantity"] for k in o["amount"] if k["unit"] == "lovelace")
                ),
            )
            for o in m["outputs"]
        } == {(ref(o)[1], addr(o), value(o)) for o in j["outputs"]}
        for o in m["outputs"]:
            assert idx.get((h, o["output_index"])) == o.get("consumed_by_tx")
    labels = tags()
    used = set()
    names = {v: k for k, v in DS.items()}
    freq = Counter()
    rr = []
    found = []
    summary = []
    for title, group in roots().items():
        printed = {sp[ref(o)] for t, o in group}
        for hop in range(1, 4 if title.startswith("September") else 3):
            outside = []
            next_spend = set()
            for h in sorted(printed, key=lambda h: chronology(extension[h])):
                used.add(h)
                t = extension[h]
                for o in raw_out(t):
                    k = idx.get(ref(o), "") if h in links else None
                    if k:
                        next_spend.add(k)
                    stamp = when(extension[k]) if k else ""
                    label = labels.get(addr(o), labels.get(key(o), ""))
                    row = dict(
                        group=title,
                        hop_after_hub=hop,
                        **details(t, o),
                        inputs=len(t["inputs"]),
                        outputs=len(t["outputs"]),
                        route=names.get(addr(o), ""),
                        script=is_script(o),
                        label=label,
                        key_used_as_input=key(o) in memberstakes(t),
                        known_spent_by=k or "",
                        known_spent_utc=stamp,
                        lookup="checked" if h in links else "boundary",
                        koios_file=seen.get(h, "see transaction-index.csv"),
                        blockfrost_file=files.get(h, ""),
                    )
                    rr.append(row)
                    outside.append(row)
                    if label:
                        found.append(row)
            val = dict(
                group=title,
                hop_after_hub=hop,
                spending_transactions=len(printed),
                outputs=len(outside),
                unique_addresses=len({v["address"] for v in outside}),
                label_hits=sum(bool(v["label"]) for v in outside),
                scripts=sum(v["script"] for v in outside),
                spent=sum(bool(v["known_spent_by"]) for v in outside)
                if next_spend
                else "",
                distinct_next=len(next_spend) if next_spend else "",
                start=outside[0]["utc"],
                end=outside[-1]["utc"],
            )
            print("step", list(val.values()))
            summary.append(val)
            printed = next_spend
    assert set(bodies) <= used and set(links) <= used
    print(
        "supplemental",
        len(bodies),
        len(set(bodies) - set(tx)),
        len(extension),
        "links",
        len(links),
        "matches",
        len(found),
    )
    save("route-steps.csv", rr)
    save("route-stats.csv", summary)
    save(
        "route-supplement.csv",
        [
            dict(
                utc=when(bodies[h]),
                tx=h,
                block=bodies[h]["block_height"],
                fee=amount(bodies[h]["fee"]),
                already_indexed=h in tx,
                source=seen[h],
                explorer=link(h),
            )
            for h in sorted(bodies, key=lambda h: chronology(bodies[h]))
        ],
    )
    return extension, idx


if __name__ == "__main__":
    check()
