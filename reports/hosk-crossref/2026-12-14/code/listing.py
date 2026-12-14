"""Use the completed second preceding each March 16 event, with BTC as context."""

from markets import *

SOURCES = ["ADAUSDT", "BTCUSDT"]


def file(s):
    return SPOT / f"{s}-1s-2021-03-16.zip"


def url(s):
    return f"https://data.binance.vision/data/spot/daily/klines/{s}/1s/{file(s).name}"


def acquire():
    import requests

    for s in SOURCES:
        for suffix in [".CHECKSUM", ""]:
            f = Path(str(file(s)) + suffix)
            if not f.exists():
                r = requests.get(url(s) + suffix, timeout=55)
                r.raise_for_status()
                f.write_bytes(r.content)
        assert (
            sha(file(s).read_bytes())
            == Path(str(file(s)) + ".CHECKSUM").read_text().split()[0]
        )
    with zipfile.ZipFile(I / "listing-tape.zip", "w") as pack:
        for s in SOURCES:
            for suffix in [".CHECKSUM", ""]:
                f = Path(str(file(s)) + suffix)
                pack.write(f, f.name)


def seconds(s):
    with zipfile.ZipFile(I / "listing-tape.zip") as pack:
        raw = pack.read(file(s).name)
        assert sha(raw) == pack.read(file(s).name + ".CHECKSUM").decode().split()[0]
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            rows = list(csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))))
    out = {int(r[0]) // 1000: r for r in rows}
    assert len(out) == 86400
    return out


def cohort():
    for q in read(I / "cross-reference.csv"):
        if q["scope"] == "POOLS" and q["utc"].startswith("2021-03-16"):
            yield (
                "Pool • " + str(round(float(q["ada"]) / 1e6)) + "M",
                q["utc"],
                q["explorer"],
            )
    yield (
        "Coinbase Pro deposit notice",
        "2021-03-16 17:01:02",
        "https://x.com/CoinbasePro/status/1371869126600368128",
    )
    yield (
        "Repost",
        "2021-03-16 17:05:12",
        "https://x.com/IOHK_Charles/status/1371870174186401793",
    )
    yield (
        "Welcome post",
        "2021-03-16 17:35:15",
        "https://x.com/IOHK_Charles/status/1371877737040814080",
    )
    yield (
        "Forward to hub",
        "2021-03-16 17:51:50",
        "https://cardanoscan.io/transaction/b1e4b5096c9ff7574cbe9ff39b4d6ed9ae2d30070d2c69cc3a64a6e847ebd640",
    )


def evaluate():
    ada, btc = map(seconds, SOURCES)
    prices = read(I / "spot-sample.csv")
    for p in prices:
        if p["utc"].startswith("2021-03-16"):
            z = int(p["min_start"]) + 59
            assert ada[z][4] == p["ADAUSDT"] and btc[z][4] == p["BTCUSDT"]
    events = []
    for k, date, source in sorted(cohort(), key=lambda k: k[1]):
        z = stamp(date)
        pr = float(ada[z - 1][4])

        def pct(s, series=ada):
            return round(
                (float(series[z + s - 1][4]) / float(series[z - 1][4]) - 1) * 100, 6
            )

        print(k, date, pr, pct(300), pct(900), pct(3600))
        events.append(
            dict(
                event=k,
                utc=date,
                url=source,
                prior_second_utc=utc(z - 1),
                ADA_USDT=ada[z - 1][4],
                BTC_USDT=btc[z - 1][4],
                ADA_5m_pct=pct(300),
                ADA_15m_pct=pct(900),
                ADA_60m_pct=pct(3600),
                BTC_5m_pct=pct(300, btc),
                BTC_15m_pct=pct(900, btc),
                BTC_60m_pct=pct(3600, btc),
                volume_5m_ada=sum(Decimal(ada[i][5]) for i in range(z, z + 300)),
            )
        )
    save("listing-events.csv", events)
    lo = stamp("2021-03-16 17:41:35")
    end = stamp("2021-03-16 17:51:50")
    print(
        "between",
        sum(Decimal(ada[x][5]) for x in range(lo, end)),
        sum(Decimal(ada[x][9]) for x in range(lo, end)),
    )
    peak = max(ada, key=lambda t: float(ada[t][2]))
    print(
        "peak",
        utc(peak),
        ada[peak][2],
        max(ada[z][2] for z in range(lo - 3600, end + 3600)),
    )
    print("high and forward", float(ada[end - 1][4]) / float(ada[lo - 1][4]) - 1)


if __name__ == "__main__":
    if "--acquire" in sys.argv:
        acquire()
    evaluate()
