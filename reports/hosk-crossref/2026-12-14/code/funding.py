"""Integer max flow and its verifiable min cut for value attribution."""

from collections import defaultdict, Counter, deque


def max_other(cap):
    # Integer residual graph, Edmonds-Karp. Reverse arcs permit reassignment under mixing.
    g = defaultdict(Counter)
    for a, cc in cap.items():
        g[a].update(cc)
    flow = 0
    while True:
        q = deque(["unknown"])
        pred = {"unknown": None}
        while q and "selected" not in pred:
            a = q.popleft()
            for b, v in g[a].items():
                if v > 0 and b not in pred:
                    pred[b] = a
                    q.append(b)
        if "selected" not in pred:
            break
        path = []
        b = "selected"
        while b != "unknown":
            a = pred[b]
            path.append((a, b))
            b = a
        f = min(g[a][b] for a, b in path)
        flow += f
        for a, b in path:
            g[a][b] -= f
            g[b][a] += f
    # Independent upper-bound witness: total capacity separating all other funding from selected outputs.
    cuts = [
        dict(origin=a, destination=b, capacity_lovelace=v)
        for a, cc in cap.items()
        for b, v in cc.items()
        if a in pred and b not in pred and v
    ]
    assert sum(r["capacity_lovelace"] for r in cuts) == flow
    return flow, cuts
