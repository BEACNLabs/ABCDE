"""Read-only BEACN queries and offline replay for the IOG follow-up. Amounts in lovelace."""

import io, csv, datetime as dt, hashlib, os, sys, json, gzip, time, re, zipfile
from pathlib import Path
from collections import defaultdict, Counter
from decimal import Decimal

I = Path(__file__).resolve().parent.parent / "data"
D = I / "baseline"
# Optional re-collection scripts use an external scratch directory. Replay reads the committed files.
T = Path(os.environ.get("HOSK_WORK", I.parent / ".work"))
NET = "koios.beacn.workers.dev"
PUBLIC = "api.koios.rest"


def read(n):
    with Path(n).open() as f:
        return list(csv.DictReader(f))


WRITTEN = set()


def save(n, rs):
    rs = list(rs)
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rs[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rs)
    data = output.getvalue().encode("utf-8")
    if os.environ.get("CHECK_ONLY") == "1":
        assert (I / n).read_bytes() == data, f"Offline comparison failed for {n}"
    else:
        (I / n).write_bytes(data)
    WRITTEN.add(n)


def utc(stamp):
    return dt.datetime.fromtimestamp(int(stamp), dt.timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def when(t):
    return utc(t["tx_timestamp"])


def addr(o):
    return o["payment_addr"]["bech32"]


def value(o):
    return int(o["value"])


def key(o):
    return o.get("stake_addr") or addr(o)


def ref(o):
    return (o["tx_hash"], int(o["tx_index"]))


def uid(o):
    return "%s#%d" % ref(o)


def amount(x):
    return f"{Decimal(int(x)) / 1000000:.6f}"


def lovelace(a):
    return int(Decimal(str(a)) * 1000000)


def link(h):
    return "https://cardanoscan.io/transaction/" + h


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def chunks(q, size):
    q = list(q)
    for i in range(0, len(q), size):
        yield q[i : i + size]


S = "stake1uxnwfdn9samwjqj6n3sfgtflxmca47l4dns8snkz0tp9v6c5nnhs3"
O = "stake1u8j97tdpg2m69dl9augnj9zqrh95t3dd6cuxuner6eypzpctfdkkx"
B = "stake1uycla9q3glrugp48cq2r7awemjxepvj4lxs4emw5qmpsclc4tpe52"
M = "stake1uxspyce8mzttagajlhfzwjpc7ym5vn9es2vgxgs4gq4ykxsxm6ggr"
H = "addr1qygm7m8hjqjgyd2qnrthl49g3jwzvnw8e8zfqqefrdx3d0s3hak00ypysg65pxxh0l223ryuyexu0jwyjqpjjx6dz6lq0pgy99"
V = "stake1u9c07x9z7w35zmm5tumm5lpltdjpma8gx95y9vw7e35j67gz7r8a7"
W = "stake1u90z89xl6qkgt0lpn79svmpmz9evstxy4wfp8wgpyfcgg5seurw78"
C = "stake1uy807crqvtpr0qq0ccvptgsvfvpaul2x3ae4vxlgcegrwgs4mltrr"
R = "fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62"
DS = {r["tag"]: r["address"] for r in read(D / "hub-destinations.csv")}
D5 = DS["D5"]


def name(ep, payload, provider):
    return (
        ep.split("?")[0]
        + "-"
        + sha(json.dumps([ep, payload, provider], sort_keys=True).encode())[:20]
        + ".json.gz"
    )


FROZEN = zipfile.ZipFile(I / "evidence.zip")


def fetch(ep, body=None, provider=NET):
    """Never access a live endpoint during reproduction. Match the exact recorded request."""
    return json.loads(gzip.decompress(FROZEN.read(name(ep, body, provider))))


def records(new=True):
    for filename in [
        D / "evidence/koios/responses.zip",
        D / "evidence/coinbase-week.zip",
    ] + ([I / "evidence.zip"] if new else []):
        with zipfile.ZipFile(filename) as z:
            for n in sorted(z.namelist()):
                if n.endswith("json.gz"):
                    yield n, json.loads(gzip.decompress(z.read(n)))


def transactions(new=True):
    tx = {}
    for n, rows in records(new):
        for t in rows:
            if "inputs" not in t or "outputs" not in t:
                continue
            h = t["tx_hash"]
            if h in tx:
                assert sorted(
                    (ref(i), value(i), addr(i)) for i in tx[h]["outputs"]
                ) == sorted((ref(i), value(i), addr(i)) for i in t["outputs"])
                for k in ("inputs", "outputs"):
                    previous = {ref(i): i for i in tx[h][k]}
                    assert set(previous) == {ref(i) for i in t[k]}
                    for o in t[k]:
                        i = previous[ref(o)]
                        assert value(i) == value(o) and addr(i) == addr(o)
                        if not o.get("asset_list") and i.get("asset_list"):
                            o["asset_list"] = i["asset_list"]
                for k in (
                    "withdrawals",
                    "certificates",
                    "metadata",
                    "assets_minted",
                    "voting_procedures",
                    "proposal_procedures",
                ):
                    t[k] = t.get(k) or tx[h].get(k)
            tx[h] = t
    return tx


def index(tx):
    sp = {}
    for h, t in tx.items():
        for i in t["inputs"]:
            assert ref(i) not in sp or sp[ref(i)] == h
            sp[ref(i)] = h
    return sp


def account(a, page=0, limit=1000, filters=""):
    if a.startswith("stake1"):
        ep = "account_txs?_stake_address=" + a + "&"
        body = None
    else:
        ep = "address_txs?"
        body = {"_addresses": [a]}
    return fetch(
        ep
        + filters
        + "order=block_height.asc,tx_hash.asc&limit="
        + str(limit)
        + "&offset="
        + str(page * limit),
        body,
    )


def history(a, maximum=25, filters=""):
    data = []
    for page in range(maximum):
        r = account(a, page, 1000, filters)
        data.extend(r)
        if len(r) < 1000:
            break
    else:
        raise ValueError(("history too large", a, maximum))
    assert len({t["tx_hash"] for t in data}) == len(data)
    return data
