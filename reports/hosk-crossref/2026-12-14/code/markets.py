"""Download archived spot candles for context only. Never price an unknown trade."""

from ledger import *
from media import stamp
import io, statistics

SPOT = T / "iog/spot"


def spot_url(symbol, month):
    return f"https://data.binance.vision/data/spot/monthly/klines/{symbol}/1m/{symbol}-1m-{month}.zip"


def local(symbol, month):
    return SPOT / spot_url(symbol, month).rsplit("/", 1)[-1]


def download(symbol, month):
    import requests

    url = spot_url(symbol, month)
    file = local(symbol, month)
    for suffix in [".CHECKSUM", ""]:
        dest = Path(str(file) + suffix)
        if dest.is_file():
            continue
        for n in range(4):
            try:
                rr = requests.get(url + suffix, timeout=40)
                rr.raise_for_status()
                dest.write_bytes(rr.content)
                break
            except requests.RequestException:
                if n == 3:
                    raise
                time.sleep(2**n)
    digest = Path(str(file) + ".CHECKSUM").read_text().split()[0]
    assert sha(file.read_bytes()) == digest
    print(symbol, month, digest[:10])
    return dict(
        symbol=symbol, month=month, sha256=digest, url=url, checksum=url + ".CHECKSUM"
    )


def collect():
    SPOT.mkdir(exist_ok=True, parents=True)
    months = (
        ["2020-12"]
        + ["2021-%02d" % m for m in range(1, 13)]
        + [
            "2022-01",
            "2022-02",
            "2022-03",
            "2023-09",
            "2023-10",
            "2023-11",
            "2025-08",
            "2025-09",
            "2025-10",
            "2025-11",
            "2025-12",
            "2026-01",
            "2026-02",
        ]
    )
    rr = [download(s, m) for m in months for s in ["ADAUSDT", "BTCUSDT"]]
    save("market-files.csv", rr)


if __name__ == "__main__":
    collect()
