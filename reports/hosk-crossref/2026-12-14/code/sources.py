"""Scopes, certificate evidence, full account histories and the exact order identifiers."""

from ledger import *
from functools import lru_cache


def updates():
    rr = [
        r
        for domain in ("iohk.io", "iog.io")
        for r in fetch("pool_updates?meta_url=like.*." + domain + "/*&limit=1000")
    ]
    assert all(
        re.match(
            "^https://(pools.iohk.io|iog(p[234]|1).cardano.iog.io)/", x["meta_url"]
        )
        for x in rr
    )
    return sorted(rr, key=lambda r: (r["block_time"], r["pool_id_bech32"]))


P = updates()

G = Counter(r["reward_addr"] for r in P).most_common(1)[0][0]

POOL = {k for r in P for k in r["owners"] + [r["reward_addr"]]}


def info(keys):
    ans = {}
    for part in chunks(sorted(keys), 12):
        rr = fetch("account_info", {"_stake_addresses": part})
        ans.update({r["stake_address"]: r for r in rr})
        assert set(part) <= set(ans)
    return ans


def histset(keys):
    return set(t["tx_hash"] for a in sorted(keys) for t in history(a))


def update_history(keys):
    rows = []
    for part in chunks(sorted(keys), 12):
        page = fetch("account_update_history", {"_stake_addresses": part})
        assert len(page) < 1000
        rows += page
    return rows


def status(oo):
    dd = {}
    for group in chunks(sorted(set(uid(o) for o in oo)), 12):
        rr = fetch("utxo_info", dict(_utxo_refs=group, _extended=False))
        assert len(rr) == len(group)
        for r in rr:
            dd[ref(r)] = r["is_spent"]
    return dd


L = "stake1uxt2ggq005kfm3uwe89emy3ka2zgdtrpxfarvz6033l3fqgve6ku2"

J = "stake1ux5rj5vpt4ctfqkwveg3zk52c2vlqau9k4jmr4gdrj70ukg6y9vml"

F = "stake1u8nynuagsfkjfsjfhm57dnyzfae8e5szh4rfdxjk2drt53qwhz039"

Y = "stake1uyrhmczh5m2va3le4qmf8gt888f39saqew69434ks6s7svg9mhcer"


N = "stake1uxrz6c2cen8856ft2q90fzd82d24ttglz93l3fwhe6k25pqzek6t9"

U = "stake1uxghu8uzc88za5r7n6kghkc6e3y4m37tfrjk4jv8eqjljacqcwrs6"

A1 = "stake1u98tv34cduv0dapxv6z0xlau7sp8ceg8glwy2fu2kzlcersf0nuh3"


def jan_recipients(tx):
    return {
        key(o)
        for t in tx.values()
        if any(key(i) == N for i in t["inputs"])
        for o in t["outputs"]
        if key(o) != N and value(o) > 30 * 10**12
    }


def batch(tx):
    return {
        key(o)
        for t in tx.values()
        if when(t)[:10] == "2021-02-04"
        and len(t["outputs"]) == 21
        and any(key(i) in POOL for i in t["inputs"])
        for o in t["outputs"]
        if value(o) == 3200000 * 10**6
    }


def keys_for(txs):
    return {r["tx_hash"] for r in txs}


K1 = "stake1uxkylt8ndurmrnvw04kqdf2gx2s9ravmvp38vcv675lzsrsjax7mt"

K2 = "stake1uyc0evfk2kj7qlaf94kh7p5w65vw3wkqduy3dvxaptgt3ngk3r78n"


def jan_second(tx):
    j = jan_recipients(tx)
    return {
        key(o)
        for t in tx.values()
        if when(t) >= "2026" and any(key(i) in j for i in t["inputs"])
        for o in t["outputs"]
        if key(o) not in j and value(o) > 7 * 10**12
    }


def pool_hashes():
    return histset(POOL) | keys_for(update_history(POOL)) | keys_for(P)


FIRST = "stake1u8520s54w57rw6pmshw3yz2p2v5wp9g2ac846qn4wm0rx5skeefny"

SECOND = "stake1uxh84mlmced4974c6vflrfxer73r8y97fgvltz48y83u4ws7ypflk"

OPS = "addr1v8vqle5aa50ljr6pu5ndqve29luch29qmpwwhz2pk5tcggqn3q8mu"

PDF = "https://www.adaredemptiontransparency.com/investigative-report.pdf"


def auditrefs():
    return read(I / "report-refs.csv")


TGT = "stake1u9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26g2dq8n9"

WW = "stake1uyjt4zyj35fpnjxwwxn46tg883nztzvvr6wx3x5e0n8388cv45cv4"


KR = "stake1u833p40y8cm07ra9wgrqgp70z6khc5pttrena97c6en6p8c7pzxda"

WW2 = "stake1uyx5y52u38x385y3ad0x3fn3kr26t43rr5e757sc0kftycg688gpn"

TG2 = "stake1uxkqftsxpwwx4c905z953xk6nz34ngpxv07hxwka4n97qggxjyw03"


def is_script(o):
    return addr(o).startswith(("addr1z", "addr1r", "addr1w", "addr1x"))


VA = "addr1qy2qmzemzpx4w3sz0z8fp0x2xwnttksn655uc5sxml2yaznsluv29uarg9hhghehhf7r7kmyrh6wsvtgg2caanrf94us0j0w0n"

POL = "c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad"

USDM = (POL, "0014df105553444d")

ORDER = "3d8d6c5fea69f52801d36f30ae6334a33071998d67d2a1e7907fdfdebad737a5"

FILL = "766f75bff57d9f88a051a11a0ce9df984863591a60985db6fae429fddd67517d"


def full_history(a):
    ids = sorted(keys_for(history(a)))
    ret = {}
    for part in chunks(ids, 19):
        rr = fetch(
            "tx_info",
            dict(
                _tx_hashes=part,
                _inputs=True,
                _certs=True,
                _withdrawals=True,
                _metadata=True,
                _assets=True,
            ),
        )
        assert keys_for(rr) == set(part)
        ret.update({x["tx_hash"]: x for x in rr})
    return sorted(ret.values(), key=lambda t: (t["block_height"], t["tx_block_index"]))


def asset(o):
    return sum(
        int(a["quantity"])
        for a in o.get("asset_list") or []
        if a["policy_id"] == POL and a["asset_name"] == USDM[1]
    )


def lookup(tx, s):
    a = {key(o) for t in tx.values() for o in t["outputs"] if key(o).startswith(s)}
    assert len(a) == 1, (s, len(a))
    return next(iter(a))


def retirements():
    return [
        r
        for a in sorted(set(x["pool_id_bech32"] for x in P))
        for r in fetch("pool_updates?_pool_bech32=" + a)
    ]


ENTERPRISE = "addr1vxtfsxwrcq4w5ujggvdk6klqt3kt9hux9m7hdrrrfelsv4s6rfrd8"


def pair(tx):
    return sorted(
        {
            addr(o)
            for t in tx.values()
            if when(t).startswith("2021-03-16")
            and any(key(i) == S for i in t["inputs"])
            for o in t["outputs"]
            if value(o) == 15 * 10**12
        }
    )


def releases():
    return read(I / "engineering-ids.csv")


def meta(t):
    return (t.get("metadata") or {}).get("1694", {}).get("body", {})


USDCX = ("1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34", "5553444378")


def dollars(o):
    return sum(
        int(a["quantity"])
        for a in o.get("asset_list") or []
        if (a["policy_id"], a["asset_name"]) == USDCX
    )


def project_names(tx):
    return {
        meta(t)["identifier"]: t["tx_hash"]
        for t in tx.values()
        if meta(t).get("event") == "fund"
        and re.fullmatch(
            "UTXO-EC-0002-25-0[1-6]|CTW-26-00(0[1-6]|23)", meta(t)["identifier"]
        )
    }


def walk(tx):
    sp = index(tx)
    funds = project_names(tx)
    ret = {}
    for k, h in sorted(funds.items()):
        t = tx[h]
        states = []
        while True:
            found = [
                o
                for o in t["outputs"]
                if key(o).startswith(("stake17xyzewe", "stake179d6k9z"))
            ]
            assert len(found) < 2
            o = found[0] if found else None
            states.append((t, o))
            if o is None or ref(o) not in sp:
                break
            t = tx[sp[ref(o)]]
        ret[k] = states
    return ret


def returns(tx):
    return [
        o
        for rr in walk(tx).values()
        for t, z in rr
        if meta(t).get("event") == "modify"
        for o in t["outputs"]
        if key(o).startswith("stake17xzc8pt") and value(o) > 1000 * 10**6
    ]


def common(tx):
    direct = [
        o
        for t in tx.values()
        if any(key(i) == TGT for i in t["inputs"])
        for o in t["outputs"]
        if key(o) == TG2
    ]
    sp = index(tx)
    out2 = [o for i in direct for o in tx[sp[ref(i)]]["outputs"] if key(o) == TG2]
    assert (
        len(out2) == len(direct) == 19
        and len(set(map(addr, out2))) == len(set(map(addr, direct))) == 1
    )
    return addr(direct[0]), addr(out2[0])


def original():
    return read(I / "july-cohort.csv")


def candidates():
    return read(I / "depth-hits.csv")


def old_targets():
    rr = read(I / "legacy-paths.csv")
    return {r[col] for r in rr for col in ("child", "parent")}


def old_graph():
    return old_targets() | {q["tx"] for q in read(D / "older-labels.csv")}


def unmixed(tx, limit="2020-02-20"):
    pure = {R}
    touch = []
    seen = set()
    for t in sorted(
        tx.values(), key=lambda t: (t["block_height"], t["tx_block_index"])
    ):
        if when(t) >= limit or t["tx_hash"] == R:
            continue
        q = [o for o in t["inputs"] if o["tx_hash"] in pure]
        if not q:
            continue
        seen.update(map(ref, q))
        if len(q) == len(t["inputs"]):
            pure.add(t["tx_hash"])
        else:
            touch.append((t, q))
    held = [o for h in pure for o in tx[h]["outputs"] if ref(o) not in seen]
    return pure, touch, held


def important(tx):
    starts = [
        "66ef370858",
        "b1e4b5096",
        "17765cd56",
        "f8e16c02",
        "326da021",
        "471cfa410",
        "02f08a54d",
        "9cfec1f7",
        "a372a875",
        "60e22f7c",
        "88c41540b",
        "02c3a6b0",
        "b5040d14",
        "4df927",
        "c1fb8f46",
        "92dd6ac",
        "76d76da9",
        "fd63058d",
        "f26d2aee",
        "89875b731",
        "741ec518",
        "1459ea6a",
        "4a2d1c8b",
        "ff9ae4c",
        "b885e48",
        "48d484",
        "18ed7552",
        "fd490d7e",
        "50f44b5f",
        "5a8a82d4",
        "d86ff9fa",
        "23d9a81e",
        "949f920543",
    ]
    picked = [h for h in tx if h.startswith(tuple(starts))]
    assert len(picked) == len(starts)
    return sorted(picked)


def compare(tx):
    hh = important(tx)
    for group in chunks(hh, 8):
        rr = fetch(
            "tx_info",
            dict(
                _tx_hashes=group,
                _inputs=True,
                _withdrawals=True,
                _certs=True,
                _assets=True,
                _metadata=True,
            ),
            PUBLIC,
        )
        assert keys_for(rr) == set(group)
        for item in rr:
            t = tx[item["tx_hash"]]
            assert (item["block_hash"], item["tx_timestamp"], item["block_height"]) == (
                t["block_hash"],
                t["tx_timestamp"],
                t["block_height"],
            )
            for k in ("inputs", "outputs"):
                assert sorted((ref(o), addr(o), value(o)) for o in item[k]) == sorted(
                    (ref(o), addr(o), value(o)) for o in t[k]
                )
    return len(hh)


def register(page):
    tip = fetch("tip")[0]
    end = tip["block_time"]
    fields = "pool_id_bech32,tx_hash,owners,reward_addr,meta_url,meta_hash,block_time,update_type,retiring_epoch,active_epoch_no"
    return fetch(
        "pool_updates?select="
        + fields
        + "&block_time=lte."
        + str(end)
        + "&order=block_time.asc,tx_hash.asc,pool_id_bech32.asc&limit=1000&offset="
        + str(page * 1000)
    )


@lru_cache(None)
def rows():
    ret = []
    for n in range(150):
        q = register(n)
        ret.extend(q)
        if len(q) < 1000:
            break
    else:
        raise RuntimeError("incomplete")
    ids = {(r["tx_hash"], r["pool_id_bech32"], r["update_type"]) for r in ret}
    # One transaction can update the same pool twice. Check the full fields here.
    assert len({json.dumps(r, sort_keys=True) for r in ret}) == len(ret)
    assert all((p["tx_hash"], p["pool_id_bech32"], p["update_type"]) in ids for p in P)
    return ret


def linked(rr):
    return [
        r
        for r in rr
        if r["update_type"] == "registration"
        and any(k in POOL for k in [r["reward_addr"]] + r["owners"])
    ]


def pool_name(r):
    url = r.get("meta_url") or ""
    x = re.search(
        r"^https://(?:monitoring\.wavelovelace\.com/p/|meta\.wavepool\.digital/|raw\.githubusercontent\.com/wavemkr/wf/master/)(w|WAV|CFD)(\d+)\.json$",
        url,
    )
    return (("CFD" if x[1] == "CFD" else "WAV") + x[2]) if x else None


def pool_set():
    return {q["pool_id_bech32"]: pool_name(q) for q in rows() if pool_name(q)}


def extended_records():
    pools = pool_set()
    return [r for r in rows() if r["pool_id_bech32"] in pools]
