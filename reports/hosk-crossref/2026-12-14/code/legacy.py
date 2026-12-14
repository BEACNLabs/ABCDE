from bounds import *


def legacy():
    hh = old_graph()
    for e in read(I / "legacy-paths.csv"):
        parent = outputs[e["parent"], int(e["index"])]
        assert value(parent) == lovelace(e["ada"]) and addr(parent) == e["address"]
        assert sp[ref(parent)] == e["child"]
    rr = read(I / "legacy-targets.csv")
    known = {q["address"] for q in rr}
    already = {(r["tx"], int(r["index"])) for r in rr}
    rr.extend(
        dict(
            tx=r["tx"],
            index=r["index"],
            ada=r["ada"],
            depth="outside",
            utc=r["utc"],
            address=r["address"],
        )
        for r in read(D / "older-labels.csv")
        if (r["tx"], int(r["index"])) not in already
    )
    credits = []
    dest = []
    for q in sorted(rr, key=lambda r: r["utc"]):
        t = tx[q["tx"]]
        o = outputs[q["tx"], int(q["index"])]
        assert addr(o) == q["address"] and value(o) == lovelace(q["ada"])
        mn, mx, n, c, u = interval([outputs[R, 0]], [o], allow=hh)
        credits.append(
            q
            | dict(
                inputs=len(t["inputs"]),
                possible_min_ada=amount(mn),
                via_observed_paths_ceiling_ada=amount(mx),
                labelled_inputs=sum(addr(i) in known for i in t["inputs"]),
                tx_url=link(q["tx"]),
            )
        )
        if q["depth"] != "outside":
            dest.append(o)
    save("historical-labels.csv", credits)
    print("all", len(credits), len(dest), Counter(q["depth"] for q in credits))
    print("positive floor", sum(lovelace(r["possible_min_ada"]) > 0 for r in credits))
    print(
        "joint",
        [
            (amount(n) if isinstance(n, int) else len(n))
            for n in interval([outputs[R, 0]], dest, allow=hh)[:3]
        ],
    )
    for q in sorted(
        credits, key=lambda r: -lovelace(r["via_observed_paths_ceiling_ada"])
    )[:4]:
        print(
            q["utc"],
            q["tx"][:9],
            q["ada"],
            q["inputs"],
            q["possible_min_ada"],
            q["via_observed_paths_ceiling_ada"],
        )
    for q in credits:
        if q["tx"] in {q["tx"] for q in read(D / "older-labels.csv")}:
            print(
                "previous",
                q["tx"][:10],
                q["depth"],
                q["via_observed_paths_ceiling_ada"],
            )


if __name__ == "__main__":
    legacy()
