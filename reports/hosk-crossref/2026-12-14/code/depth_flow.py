"""Capacity ceilings within a depth-limited graph. The unit is one lovelace."""

from ledger import *
from collections import deque


def gzip_rows(n):
    with gzip.open(I / n, "rt") as f:
        yield from csv.DictReader(f)


def network():
    nodes = {int(r["id"]): r["tx"] for r in gzip_rows("depth-nodes.csv.gz")}
    idx = {v: k for k, v in nodes.items()}
    assert len(nodes) == len(idx) == 52244
    edges = defaultdict(list)
    refs = set()
    for r in gzip_rows("depth-edges.csv.gz"):
        a, i, b, n = map(int, r.values())
        assert a < b and (a, i) not in refs and a in nodes and b in nodes
        refs.add((a, i))
        edges[b].append((a, i, n))
    assert len(refs) == 338943
    return nodes, idx, edges


def flow(graph, s, t):
    total = 0
    while True:
        q = deque([s])
        levels = {s: 0}
        while q:
            u = q.popleft()
            if u == t:
                break
            for v, n in graph[u].items():
                if n > 0 and v not in levels:
                    levels[v] = levels[u] + 1
                    q.append(v)
        if t not in levels:
            return total, set(levels)
        neighbors = {
            u: [v for v, n in graph[u].items() if n and levels.get(v) == depth + 1]
            for u, depth in levels.items()
            if depth < levels[t]
        }

        def transfer(u, amount):
            if u == t:
                return amount
            choices = neighbors.get(u, [])
            while choices:
                v = choices[-1]
                x = transfer(v, min(graph[u][v], amount))
                if x:
                    graph[u][v] -= x
                    graph[v][u] += x
                    if not graph[u][v]:
                        choices.pop()
                    return x
                choices.pop()
            return 0

        while True:
            moved = transfer(s, 2463071701000000)
            if not moved:
                break
            total += moved


def ceiling(net, targets):
    nodes, idx, parents = net
    selected = {(idx[r["tx"]], int(r["index"])): lovelace(r["ada"]) for r in targets}
    assert len(selected) == len(targets)
    source = idx[R]
    sink = -1
    needed = set(a for a, i in selected)
    graph = defaultdict(Counter)
    for h in sorted(parents, reverse=True):
        if h not in needed:
            continue
        for p, i, v in parents[h]:
            if (p, i) in selected:
                continue
            needed.add(p)
            graph[p][h] += v
            graph[h][p] += 0
    for (a, i), v in selected.items():
        graph[a][sink] += v
        graph[sink][a] += 0
    if not graph[source]:
        return 0, [], len(needed)

    def capacity(a, b, v):
        if b == sink:
            return sum(n for (h, i), n in selected.items() if h == a)
        return sum(n for p, i, n in parents[b] if p == a and (p, i) not in selected)

    answer, reachable = flow(graph, source, sink)
    cuts = []
    for a in sorted(reachable):
        for b, v in sorted(graph[a].items()):
            if b not in reachable and (b == sink or b > a):
                n = capacity(a, b, v)
                assert not v
                if n:
                    cuts.append(
                        dict(
                            origin=nodes[a],
                            destination=nodes[b] if b != sink else "targets",
                            lovelace=n,
                        )
                    )
    assert sum(z["lovelace"] for z in cuts) == answer
    return answer, cuts, len(needed)


def compute():
    net = network()
    raw = read(I / "depth-hits.csv")
    july = read(I / "july-cohort.csv")
    labels = sorted(set(r["label"] for r in raw))
    targets = [(a, [r for r in raw if r["label"] == a]) for a in labels] + [
        ("matched outputs", raw),
        ("July subset", july),
    ]
    stats = []
    witness = []
    for name, group in targets:
        high, cut, count = ceiling(net, group)
        print(
            name,
            len(group),
            amount(sum(lovelace(x["ada"]) for x in group)),
            amount(high),
            len(cut),
            count,
            flush=True,
        )
        stats.append(
            dict(
                group=name,
                outputs=len(group),
                face_ada=amount(sum(lovelace(x["ada"]) for x in group)),
                graph_ceiling_ada=amount(high),
                nodes=count,
                cut_edges=len(cut),
            )
        )
        witness.extend(dict(group=name, **e) for e in cut)
    save("depth-ceilings.csv", stats)
    save("depth-cuts.csv", witness)


def witness_ids():
    return {
        r[k]
        for r in read(I / "depth-cuts.csv")
        for k in ["origin", "destination"]
        if r[k] != "targets"
    }


def validate(tx):
    sp = index(tx)
    nodes, idx, parents = network()
    for r in read(I / "depth-cuts.csv"):
        a, b = r["origin"], r["destination"]
        if b == "targets":
            continue
        refs = [(i, v) for p, i, v in parents[idx[b]] if p == idx[a]]
        assert sum(v for i, v in refs) == int(r["lovelace"])
        for i, v in refs:
            o = next(z for z in tx[a]["outputs"] if z["tx_index"] == i)
            assert value(o) == v and sp[(a, i)] == b
