"""Turn the Google Takeout HTML files into one table of events."""
import csv
import html
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "interim" / "events.csv"

SOURCES = {
    "search": "Takeout-2/Etkinliğim/Arama/Etkinliğim.html",
    "youtube_watch": "Takeout/YouTube ve YouTube Music/geçmiş/izleme geçmişi.html",
    "youtube_search": "Takeout/YouTube ve YouTube Music/geçmiş/arama geçmişi.html",
}
MONTHS = "Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split()
DATE = re.compile(
    r"(\d{1,2}) (" + "|".join(MONTHS) + r")\w* (\d{4})[ ,]+(\d\d):(\d\d):(\d\d) ?(GMT[+-]\d\d:\d\d|[A-Z]+)?"
)


def parse(path):
    text = path.read_text(encoding="utf-8")
    for cell in text.split('class="outer-cell')[1:]:
        body = cell.split('mdl-typography--body-1">', 1)[-1].split("</div>", 1)[0]
        dates = list(DATE.finditer(body))
        if not dates:
            continue
        m = dates[-1]  # the date is always at the end of the text
        day, mon, year, hh, mm, ss, tz = m.groups()
        when = datetime(int(year), MONTHS.index(mon) + 1, int(day), int(hh), int(mm), int(ss))
        content = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body[: m.start()])).split())
        yield when, tz or "", "Google Reklamlar" in cell, content


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["time", "tz", "source", "is_ad", "text"])
        for source, rel in SOURCES.items():
            rows = sorted(set(parse(RAW / rel)))
            w.writerows((t.isoformat(sep=" "), tz, source, int(ad), txt) for t, tz, ad, txt in rows)
            print(source, len(rows), "records | ads:", sum(r[2] for r in rows),
                  "| time zone:", dict(Counter(r[1] for r in rows)))


if __name__ == "__main__":
    main()
