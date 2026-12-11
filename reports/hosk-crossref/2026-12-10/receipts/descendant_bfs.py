#!/usr/bin/env python3
"""Breadth-first count of transactions descending from IOHK's disclosed output.

Starts at fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62#0.
For each output, finds the transaction that spent it (via Koios address_txs +
tx_info), then queues that transaction's outputs. Only spends at or before the
cutoff are followed.

Usage: python3 descendant_bfs.py CUT_UNIX_SECONDS CAP
Example (cutoff 2019-04-22 00:00 UTC, cap 1000):
  python3 descendant_bfs.py 1555891200 1000

Caveat: Koios address_txs returns at most the newest 1,000 transactions of an
address, so spends from very busy addresses can be missed. The result is a
lower bound. The count includes transactions by downstream recipients, not
only transactions signed by IOHK.
"""
import sys, json, collections, time, urllib.request

K = "https://koios.beacn.workers.dev/api/v1"

def post(ep, body):
    for i in range(5):
        try:
            req = urllib.request.Request(K + "/" + ep, data=json.dumps(body).encode(),
                headers={"content-type": "application/json", "accept": "application/json",
                         "user-agent": "curl/8.5.0"})
            return json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e:
            print("retry", ep, e, file=sys.stderr); time.sleep(3 * (i + 1))
    raise RuntimeError(ep)

def txinfo(hashes, bs=20):
    out = {}
    hashes = list(dict.fromkeys(hashes))
    for i in range(0, len(hashes), bs):
        for t in post("tx_info", {"_tx_hashes": hashes[i:i+bs], "_inputs": True}):
            out[t["tx_hash"]] = t
    return out

CUT = int(sys.argv[1]); CAP = int(sys.argv[2])

def spender(txh, idx, addr, t_created):
    rows = post("address_txs", {"_addresses": [addr]})
    big = len(rows) >= 1000
    hs = [r["tx_hash"] for r in rows if r["tx_hash"] != txh and t_created <= r["block_time"] <= CUT]
    for h, t in txinfo(hs).items():
        for i in t["inputs"]:
            if i["tx_hash"] == txh and int(i["tx_index"]) == idx:
                return t, big
    return None, big

root = "fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62"
t0 = txinfo([root])[root]
q = collections.deque([(root, 0, t0["outputs"][0]["payment_addr"]["bech32"], t0["tx_timestamp"], 0)])
spends = {}; unspent = 0; seen = set(); bigaddr = set(); start = time.time()
while q and len(spends) < CAP:
    txh, idx, addr, tc, d = q.popleft()
    if (txh, idx) in seen:
        continue
    seen.add((txh, idx))
    t, big = spender(txh, idx, addr, tc)
    if big:
        bigaddr.add(addr)
    if not t:
        unspent += 1; continue
    h = t["tx_hash"]
    if h not in spends:
        spends[h] = {"time": t["tx_timestamp"], "depth": d + 1, "n_in": len(t["inputs"]),
                     "out": sum(int(o["value"]) for o in t["outputs"]) / 1e6}
        if len(spends) % 10 == 0:
            print(len(spends), "spends depth", d + 1, "queue", len(q), "elapsed", int(time.time() - start), flush=True)
        for o in t["outputs"]:
            q.append((h, int(o["tx_index"]), o["payment_addr"]["bech32"], t["tx_timestamp"], d + 1))
before = sum(1 for v in spends.values() if v["time"] < 1555718400)  # 2019-04-21 00:00 UTC
print("DONE spends", len(spends), "before_2019-04-21", before, "not_spent_by_cut_or_missing", unspent,
      "queue_left", len(q), "big_addrs", len(bigaddr), flush=True)
print(sorted(collections.Counter(v["depth"] for v in spends.values()).items()), flush=True)
json.dump({"spends": spends, "big": sorted(bigaddr)}, open(f"descendant_bfs_{CUT}.json", "w"))
