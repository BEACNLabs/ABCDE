"""Repeat the two price-related paths against the same two APIs. Only --collect uses the network."""

from model import *

SNAP = I / "route-check.zip"
stages = [
    "ab8df4751",
    "7afae6b14",
    "b77694059",
    "771477f12",
    "c153b59478",
    "c7428489d",
    "acaaffc38",
]


def route_outputs():
    # Follow the intermediate output. Only its change inside the distribution address may continue.
    start = out("66ef3708", 0)
    assert sp[ref(start)].startswith("b1e4b5096")
    hub = out("b1e4b509", 0)
    assert addr(hub) == H and len(tx[ref(hub)[0]]["inputs"]) == 1
    reached = {ref(hub)}
    result = []
    for t in ordered:
        if not reached.intersection(refset(t["inputs"])):
            continue
        assert exclusive(t, {H})
        for o in raw_out(t):
            if addr(o) == H:
                reached.add(ref(o))
            else:
                result.append((t, o))
    compare = {
        (r["tx"], int(r["index"]))
        for r in read(D / "hub-lineage.csv")
        if hub["tx_hash"] in r["deposit_tx"]
    }
    assert refset(o for t, o in result) == compare and len(result) == 21
    return result


def september():
    return [
        (t, o)
        for t, o in exit_rows(ordered, {H})
        if day(t) in {"2021-09-02", "2021-09-03"}
    ]


def ids():
    item = {
        named(h)["tx_hash"]
        for h in stages
        + [
            "66ef3708",
            "b1e4b509",
            "c06672426",
            "8359bb86b",
            "7eb45915c",
            "c7317458c",
            "13a4bccea",
        ]
    }
    for t, o in route_outputs() + september():
        item.add(t["tx_hash"])
        item.add(sp[ref(o)])
    return sorted(item)


def fetch_again():
    import requests

    root = T / "iog/routecheck"
    root.mkdir(parents=True, exist_ok=True)
    entries = []
    for i, part in enumerate(chunks(ids(), 12)):
        for server in [NET, PUBLIC]:
            url = "https://" + server + "/api/v1/tx_info"
            data = {
                "_tx_hashes": part,
                "_inputs": True,
                "_assets": True,
                "_certs": True,
                "_withdrawals": True,
                "_metadata": True,
            }
            f = root / name("tx_info", data, server)
            if not f.exists():
                for rep in range(5):
                    try:
                        r = requests.post(url, json=data, timeout=40)
                        if r.status_code == 429:
                            time.sleep(15)
                        r.raise_for_status()
                        assert {t["tx_hash"] for t in r.json()} == set(part)
                        f.write_bytes(gzip.compress(r.content, mtime=0))
                        break
                    except requests.exceptions.RequestException:
                        if rep == 4:
                            raise
                        time.sleep(1 + 2**rep)
            raw = gzip.decompress(f.read_bytes())
            entries.append(
                dict(
                    utc=dt.datetime.fromtimestamp(f.stat().st_mtime, UTC).isoformat(),
                    url=url,
                    body=data,
                    file=f.name,
                    sha256=sha(raw),
                    rows=len(part),
                )
            )
            print(server, i, len(part), flush=True)
    with zipfile.ZipFile(SNAP, "w") as z:
        for r in entries:
            z.write(root / r["file"], r["file"])
        z.writestr("index.json", json.dumps(entries, sort_keys=True))


def check():
    checked = defaultdict(dict)
    with zipfile.ZipFile(SNAP) as z:
        index = json.loads(z.read("index.json"))
        assert set(z.namelist()) == {"index.json"} | {r["file"] for r in index}
        for r in index:
            server = r["url"].split("/")[2]
            assert server in [NET, PUBLIC]
            assert name("tx_info", r["body"], server) == r["file"]
            raw = gzip.decompress(z.read(r["file"]))
            assert sha(raw) == r["sha256"]
            rows = json.loads(raw)
            assert {t["tx_hash"] for t in rows} == set(r["body"]["_tx_hashes"])
            for t in rows:
                h = t["tx_hash"]
                u = tx[h]
                for field in ("tx_timestamp", "block_hash", "block_height", "fee"):
                    assert t[field] == u[field]
                for side in ("inputs", "outputs"):
                    entries = lambda t: sorted(
                        (ref(i), addr(i), value(i)) for i in t[side]
                    )
                    assert entries(t) == entries(u)
                assert server not in checked[h]
                checked[h][server] = r["file"]
    assert set(checked) == set(ids())
    assert all(set(v) == {NET, PUBLIC} for v in checked.values())
    save(
        "route-check.csv",
        [
            dict(
                utc=when(tx[h]),
                tx=h,
                beacn=checked[h][NET],
                public=checked[h][PUBLIC],
                explorer=link(h),
            )
            for h in sorted(checked, key=lambda h: chronology(tx[h]))
        ],
    )
    print("both hosts", len(checked))


if __name__ == "__main__":
    if "--collect" in sys.argv:
        fetch_again()
    check()
