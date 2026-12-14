from ledger import *


def build():
    rr = [
        q
        for q in read(I / "dollar-payments.csv")
        if int(q["seconds_from_quote"]) > 0 and q["all_prints_above_3"] == "True"
    ]
    keys = "utc route ada low_usd volume_on_pair spent_utc spend_low_usd spend_volume_on_pair explorer spent_explorer".split()
    assert len(rr) == 9 and all(q["spend_all_prints_above_3"] == "True" for q in rr)
    rows = [{k: q[k] for k in keys} for q in rr]
    contents = (
        Path(__file__)
        .with_name("brief-template.html")
        .read_text()
        .replace("/*PAYMENTS*/", json.dumps(rows, separators=(",", ":")))
    )
    if os.environ.get("CHECK_ONLY") == "1":
        assert (I.parent / "brief.html").read_text() == contents
    else:
        (I.parent / "brief.html").write_text(contents)


if __name__ == "__main__":
    build()
