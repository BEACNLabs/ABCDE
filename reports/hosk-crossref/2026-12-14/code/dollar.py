"""Public ADA/USD candles. Downloads are separate from the immutable offline replay."""

from ledger import *
from media import stamp
from urllib.parse import urlencode

URL = "https://api.exchange.coinbase.com/products/ADA-USD/candles"
SNAP = I / "dollar-market.zip"


def request(a, b, granularity):
    return (
        URL
        + "?"
        + urlencode(
            {
                "start": utc(a).replace(" ", "T") + "Z",
                "end": utc(b).replace(" ", "T") + "Z",
                "granularity": granularity,
            }
        )
    )


def windows(a, b, k):
    first = stamp(a + " 00:00:00")
    end = stamp(b + " 00:00:00")
    return [(i, min(i + 240 * k, end), k) for i in range(first, end, 240 * k)]


def gather():
    import requests

    path = T / "iog/dollar"
    path.mkdir(parents=True, exist_ok=True)
    index = []

    def get(a, b, k):
        url = request(a, b, k)
        filename = f"{k}-{a}-{b}.json"
        f = path / filename
        if not f.exists():
            for rep in range(4):
                try:
                    r = requests.get(url, timeout=18)
                    r.raise_for_status()
                    rows = r.json()
                    assert isinstance(rows, list) and all(len(q) == 6 for q in rows)
                    f.write_bytes(r.content)
                    break
                except requests.exceptions.RequestException:
                    if rep == 3:
                        raise
                    time.sleep(1 + rep * 2)
        raw = f.read_bytes()
        rows = json.loads(raw)
        index.append(
            dict(
                file=filename,
                url=url,
                utc_start=utc(a),
                utc_stop_exclusive=utc(b),
                granularity=k,
                sha256=sha(raw),
                rows=len(rows),
            )
        )
        return [q for q in rows if a <= q[0] < b]

    days = [
        q for slot in windows("2021-03-16", "2026-12-14", 86400) for q in get(*slot)
    ]
    peaks = [utc(q[0])[:10] for q in sorted(days) if q[2] >= 3]
    print(
        "daily",
        len(days),
        utc(min(days)[0]),
        utc(max(days)[0]),
        "peaks",
        peaks,
        flush=True,
    )
    assert 1 <= len(peaks) < 12
    for d in sorted(set(peaks + ["2021-03-18", "2021-09-02", "2021-09-03"])):
        end = (dt.date.fromisoformat(d) + dt.timedelta(days=1)).isoformat()
        rows = [q for slot in windows(d, end, 60) for q in get(*slot)]
        print(
            "minute",
            d,
            len(rows),
            utc(min(rows)[0]),
            max(q[2] for q in rows),
            flush=True,
        )
    with zipfile.ZipFile(SNAP, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for r in index:
            z.write(path / r["file"], r["file"])
        z.writestr("index.json", json.dumps(index, sort_keys=True))


def load():
    data = {60: {}, 86400: {}}
    with zipfile.ZipFile(SNAP) as z:
        index = json.loads(z.read("index.json"))
        assert {r["file"] for r in index} | {"index.json"} == set(z.namelist())
        for r in index:
            a = stamp(r["utc_start"])
            b = stamp(r["utc_stop_exclusive"])
            k = r["granularity"]
            assert r["url"] == request(a, b, k)
            raw = z.read(r["file"])
            assert sha(raw) == r["sha256"]
            rows = json.loads(raw, parse_float=Decimal)
            assert len(rows) == r["rows"]
            for t, lo, high, op, close, vol in rows:
                if a <= t < b:
                    assert (
                        t % k == 0
                        and lo <= min(op, close) <= max(op, close) <= high
                        and t not in data[k]
                        and vol >= 0
                    )
                    data[k][t] = dict(
                        utc=utc(t),
                        low=lo,
                        high=high,
                        open=op,
                        close=close,
                        volume_ada=vol,
                        source=r["file"],
                    )
    save("dollar-files.csv", index)
    for g, n in [(86400, "days"), (60, "minutes")]:
        save("dollar-" + n + ".csv", [r for t, r in sorted(data[g].items())])
    return data


if __name__ == "__main__":
    if "--collect" in sys.argv:
        gather()
    load()
