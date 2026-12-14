"""Typeset the linked investigation in HTML. PDF generation uses WeasyPrint when requested."""

from ledger import *
import html
from listing import seconds
from media import stamp


ROOT = I.parent
BOOK = Path(__file__).resolve().parent
TEMPLATE = BOOK / "narrative.txt"
LINKS = {}
payment_ids = [r["tx"] for r in read(I / "transaction-index.csv")]
with gzip.open(I / "post-times.csv.gz", "rt") as f:
    post_ids = {r["id"] for r in csv.DictReader(f)}
post_ids.update(q["source"].split("/")[-1] for q in read(D / "coinbase-posts.csv"))
post_ids.update(r["post"] for r in read(I / "reference-sources.csv"))
with gzip.open(I / "reference-tags.csv.gz", "rt") as z:
    post_ids.update(row["post"] for row in csv.DictReader(z))
esc = html.escape


def anchor(target):
    if target.startswith("tx/"):
        matches = [h for h in payment_ids if h.startswith(target[3:])]
        assert len(matches) == 1, (target, len(matches))
        return link(matches[0])
    if target.startswith("x/"):
        assert target[2:] in post_ids, target
        return "https://x.com/IOHK_Charles/status/" + target[2:]
    if target.startswith("yt/"):
        return "https://www.youtube.com/watch?v=" + target[3:]
    if target.startswith("bdo/"):
        return (
            "https://www.adaredemptiontransparency.com/investigative-report.pdf#page="
            + target[4:]
        )
    if target.startswith("p/"):
        return "#p" + target[2:]
    if target.startswith("https://"):
        return target
    raise ValueError(target)


def rich(s):
    def url(m):
        label = m[1]
        ref = anchor(html.unescape(m[2]))
        LINKS[(page, label, ref)] = 1
        return '<a href="' + esc(ref) + '">' + label + "</a>"

    return re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)", url, re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(s))
    )


def table(rows):
    parts = [[s.strip() for s in q.strip("|").split("|")] for q in rows]
    numeric = {j for j, k in enumerate(parts[0]) if k.startswith(">")}
    assert len(set(map(len, parts))) == 1, parts
    content = "<table>"
    for i, values in enumerate(parts):
        tag = "td" if i else "th"
        content += (
            "<tr>"
            + "".join(
                "<"
                + tag
                + (' class="num"' if j in numeric else "")
                + ">"
                + rich(k.lstrip(">"))
                + "</"
                + tag
                + ">"
                for j, k in enumerate(values)
            )
            + "</tr>"
        )
    return content + "</table>"


def svg_text(x, y, label, size=12, color="#49606d", weight=500, align="start"):
    return f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" fill="{color}" font-size="{size}" font-weight="{weight}">{esc(label)}</text>'


def svg_line(x, y, x2, y2, c="#d7e3df", w=1, dash=""):
    return f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash or "none"}"/>'


def circle(x, y, c, r=3.6):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.4"/>'


ink = "#142e3b"
green = "#086753"
gold = "#a9571b"
gray = "#526771"


def svg(s, h, description):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="670" height="{h}" viewBox="0 0 670 {h}" font-family="Lato,Arial,sans-serif" role="img" aria-label="{esc(description)}">'
        + s
        + "</svg>"
    )


def coinbase():
    a = seconds("ADAUSDT")
    z = lambda x: stamp("2021-03-16 " + x)
    left = z("16:20:00")
    right = z("18:20:00")
    X = lambda t: 42 + (t - left) * 611 / (right - left)
    Y = lambda v: 184 - (v - 1.04) * 475
    points = " ".join(
        "%.2f,%.2f" % (X(i), Y(float(a[i][4]))) for i in range(left, right + 1, 2)
    )
    s = ""
    for v in [1.05, 1.10, 1.15, 1.20, 1.25, 1.30]:
        s += svg_line(42, Y(v), 653, Y(v)) + svg_text(
            32, Y(v) + 4, f"{v:.2f}", 11, gray, 600, "end"
        )
    for h in ["16:30", "17:00", "17:30", "18:00", "18:20"]:
        s += svg_text(X(z(h + ":00")), 200, h, 11, gray, 600, "middle")
    s += f'<polyline points="{points}" fill="none" stroke="{green}" stroke-width="1.6" stroke-linejoin="round"/>'
    events = [
        ("16:34:05", "20M sent", 96, 128, ink),
        ("17:01:02", "Deposit notice", 240, 72, ink),
        ("17:35:15", "Welcome", 342, 41, gold),
        ("17:39:37", "High 1.28000", 431, 16, ink),
        ("17:41:35", "100M sent", 512, 42, gold),
        ("17:51:50", "To hub", 563, 75, ink),
    ]
    high = max(Decimal(q[2]) for q in a.values())
    assert high == Decimal("1.28") and min(
        i for i, v in a.items() if Decimal(v[2]) == high
    ) == z("17:39:37")
    for t, name, x, y, c in events:
        i = z(t)
        a1 = X(i)
        b1 = Y(1.28 if "High" in name else float(a[i - 1][4]))
        s += (
            svg_line(x, y + 4, a1, b1, c, 1)
            + circle(a1, b1, c, 4.3)
            + svg_text(x, y, name, 12.5, c, 800, "middle")
        )
    return svg(
        s,
        209,
        "ADA price rose from 1.12135 USDT at the deposit notice and peaked at 1.28 before the 100M transfer.",
    )


def comparison():
    items = [
        ("Bird language", 5, 4.9167),
        ("Products", 7, 8.8333),
        ("Any tracked topic", 12, 13.0833),
        ("Broadcast starts", 15, 17.75),
    ]
    s = svg_text(176, 14, "Observed payment days", 12, green, 800) + svg_text(
        435, 14, "Matched dates", 12, gray, 800
    )
    for i, (name, v, w) in enumerate(items):
        y = 29 + i * 35
        s += svg_text(3, y + 13, name, 13, ink, 700)
        for j, num in enumerate([v, w]):
            c = [green, "#a2b9be"][j]
            y1 = y + j * 11
            s += f'<rect x="167" y="{y1}" width="{num * 25}" height="8" fill="{c}" rx="2"/>'
            s += svg_text(
                173 + num * 25,
                y1 + 8,
                (f"{num:.2f}" if j else str(v)),
                11,
                gray if j else green,
                800,
            )
    return svg(
        s,
        165,
        "Prior 24 hours on 32 payment dates versus alternative dates in the same month and weekday.",
    )


def pricing():
    r = read(I / "market-comparison.csv")
    s = ""
    for j, x in enumerate([r[4], r[5], r[6], r[7], r[8]]):
        v = float(x["mean_gap_pp"])
        y = 16 + 29 * j
        start = 546
        s += svg_text(0, y + 3, x["window"], 12.7, ink, 750) + svg_line(
            120, y, 590, y, "#e0e9e6"
        )
        s += f'<rect x="{min(start, start + 45 * v):.2f}" y="{y - 6}" height="12" width="{abs(v) * 45:.2f}" rx="1.5" fill="{green if v > 0 else gold}"/>'
        s += svg_text(660, y + 3, f"{v:+.2f} pp", 12, ink, 800, "end")
    s += svg_line(546, 4, 546, 149, ink) + svg_text(
        546, 162, "0", 11, ink, 600, "middle"
    )
    return svg(
        s,
        170,
        "Price differences after large transfers were initially positive and negative over one day and seven days relative to controls.",
    )


def functions(name):
    if name == "totals":
        r = read(I / "by-year.csv")
        first = ["|Year|>Days|>Transactions|>Outputs|>Gross ADA|>Rewards drawn|"]
        for q in r[3:]:
            first.append(
                "|%s|%s|%s|%s|%s|%s|"
                % (
                    q["year"],
                    q["days"],
                    q["transactions"],
                    q["outputs"],
                    f"{float(q['outgoing_ada']):,.2f}",
                    f"{float(q['withdrawn_ada']):,.2f}",
                )
            )
        return table(first + ["|Total|51|115|311|2,194,789,685.01|85,582,515.63|"])
    if name == "monthly":
        rr = [r for r in read(I / "transfers.csv") if r["scope"] == "MONTHLY_IN"]
        cells = ["|Date in 2021|>ADA received|Time received|Forwarded to hub|"]
        for q in rr:
            d = dt.datetime.fromisoformat(q["utc"])
            cells.append(
                f"|{d.strftime('%b %d · %a')}|[{float(q['ada']):,.2f}](tx/{q['tx']})|{q['utc'][11:]}|[{q['spent_utc'][5:]}](tx/{q['spent_tx']})|"
            )
        return table(cells)
    if name == "tape":
        return (
            '<figure><div class="charttitle">ADA/USDT on Binance · 16 March 2021 · UTC</div>'
            + coinbase()
            + "<figcaption>Every other one-second close. Event markers use the last completed second. The intrasecond high is shown separately. The three intervening transfers appear in the table below.</figcaption></figure>"
        )
    if name == "dollar":
        items = [
            r
            for r in read(I / "dollar-payments.csv")
            if int(r["seconds_from_quote"]) > 0 and r["all_prints_above_3"] == "True"
        ]
        assert len(items) == 9 and all(
            r["spend_all_prints_above_3"] == "True" for r in items
        )
        base = ["|Sept 2 UTC|To|>ADA|>USD in minute|>First spend|>Spend low|"]
        for v in items:
            base.append(
                "|[%s](tx/%s)|%s|%s|%s–%s|[%s](tx/%s)|%s|"
                % (
                    v["utc"][11:],
                    v["tx"],
                    v["route"],
                    f"{Decimal(v['ada']):,.2f}",
                    v["low_usd"],
                    v["high_usd"],
                    v["spent_utc"][11:],
                    v["spent_tx"],
                    v["spend_low_usd"],
                )
            )
        return table(base)
    if name == "compare":
        return (
            '<figure><div class="charttitle">How often did a post or broadcast precede a transfer by up to 24 hours?</div>'
            + comparison()
            + "<figcaption>Green shows observed days. Gray shows the average on alternative dates at the same times. Each of the 32 large-transfer days contributes at most one hit per row.</figcaption></figure>"
        )
    if name == "pricing":
        return (
            '<figure><div class="charttitle">Average ADA return minus matched weekdays · percentage points</div>'
            + pricing()
            + "<figcaption>Positive bars show higher returns on transfer dates. A negative gap can occur even when ADA rose. Comparisons for the first hour use 31 complete dates.</figcaption></figure>"
        )
    if name == "tranches":
        rr = read(I / "listing-events.csv")
        names = [
            "First transfer",
            "Coinbase Pro notice",
            "Hoskinson repost",
            "Second transfer",
            "First paired payment",
            "Second paired payment",
            "Welcome post",
            "Largest transfer",
            "Forward to hub",
        ]
        amounts = ["20M", "—", "—", "40M", "15M", "15M", "—", "100M", "≈100M"]
        rows = ["|Time UTC|Event|>ADA|>USDT before|>5 min later|"]
        for i, r in enumerate(rr):
            rows.append(
                f"|{r['utc'][11:]}|[{names[i]}]({r['url']})|{amounts[i]}|{float(r['ADA_USDT']):.5f}|{float(r['ADA_5m_pct']):+.2f}%|"
            )
        return table(rows)
    raise ValueError(name)


def contents(raw, number):
    global page
    page = number
    items = [k.strip() for k in raw.splitlines() if k.strip()]
    group, name = items[0].split(" / ", 1)
    part = f'<section class="page" id="p{number}"><header><span>BEACN   /   ADA research</span><span>14 December 2026   ·   UTC</span></header><article><div class="kicker">{number:02d}  {esc(group)}</div><h1>{esc(name)}</h1>'
    i = 1
    while i < len(items):
        q = items[i]
        i += 1
        if q[0] == "|":
            block = [q]
            while i < len(items) and items[i].startswith("|"):
                block.append(items[i])
                i += 1
            part += table(block)
        elif q.startswith("## "):
            part += "<h2>" + rich(q[3:]) + "</h2>"
        elif q.startswith("> "):
            part += '<p class="lead">' + rich(q[2:]) + "</p>"
        elif q.startswith("+ "):
            part += "<aside>" + rich(q[2:]) + "</aside>"
        elif q.startswith("! "):
            part += '<aside class="caution">' + rich(q[2:]) + "</aside>"
        elif q.startswith("~ "):
            part += '<p class="small">' + rich(q[2:]) + "</p>"
        elif q.startswith("^ "):
            links = []
            for key in q[2:].split():
                key = key + ".csv"
                assert (I / key).is_file(), key
                links.append('<a class="local" href="data/' + key + '">' + key + "</a>")
            part += (
                '<div class="refs"><span>Evidence files</span>'
                + " · ".join(links)
                + "</div>"
            )
        elif q.startswith("= "):
            part += '<div class="stats">'
            for spec in q[2:].split("|"):
                v, k = spec.strip().split(" / ", 1)
                part += (
                    '<div class="stat"><b>'
                    + esc(v)
                    + "</b><span>"
                    + esc(k)
                    + "</span></div>"
                )
            part += "</div>"
        elif q.startswith("@ "):
            part += functions(q[2:])
        else:
            part += "<p>" + rich(q) + "</p>"
    part += f"</article><footer><span>ABCDE  /  Input Output</span><b>{number:02d} / 24</b></footer></section>"
    return name, part


def build():
    pages = TEMPLATE.read_text().strip().split("\n# ")
    assert len(pages) == 24, len(pages)
    front = [contents(s, i) for i, s in enumerate(pages, 1)]
    options = "".join(
        f'<option value="p{i}">{i:02d} · {esc(k)}</option>'
        for i, (k, _) in enumerate(front, 1)
    )
    nav = (
        '<nav><div><span>BEACN</span><select aria-label="Choose a report section" onchange="location.hash=this.value">'
        + options
        + '</select><a href="ledger.html">Search ledger</a><a href="REPORT.pdf">PDF</a></div></nav>'
    )
    source = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="BEACN"><title>Where the ADA went · Input Output, 2017–2026</title><style>'
        + (BOOK / "paper.css").read_text()
        + "</style></head><body>"
        + nav
        + "".join(s for k, s in front)
        + "</body></html>"
    )
    if os.environ.get("CHECK_ONLY") == "1":
        assert (ROOT / "REPORT.html").read_text() == source
    else:
        (ROOT / "REPORT.html").write_text(source)
    save(
        "citations.csv",
        [dict(page=n, label=k, url=v) for n, k, v in LINKS if not v.startswith("#")],
    )
    print("Reader pages", len(front), "cited links", len(LINKS))
    if "--pdf" in sys.argv:
        from weasyprint import HTML

        # Relative CSV links remain functional in the HTML copy. The standalone PDF names its evidence files.
        source = re.sub(r'<a class="local" href="[^"]+">([^<]+)</a>', r"\1", source)
        out = HTML(string=source).render()
        for j, p in enumerate(out.pages, 1):
            words = [
                box
                for box in p._page_box.descendants()
                if box.element_tag == "article" and type(box).__name__ == "BlockBox"
            ]
            y = max([box.position_y + box.height for box in words] + [0])
            print(
                j,
                round(p.height - y - 82, 2),
                [
                    k.element.get("id")
                    for k in p._page_box.descendants()
                    if k.element_tag == "section"
                ],
            )
        assert len(out.pages) == len(pages)
        out.write_pdf(ROOT / "REPORT.pdf")


if __name__ == "__main__":
    build()
