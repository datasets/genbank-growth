"""Build the size of GenBank, the public DNA sequence database, at every release since 1982 from NCBI's
GenBank and WGS statistics page: https://www.ncbi.nlm.nih.gov/genbank/statistics/
Writes data/genbank-releases.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import html
import re
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.ncbi.nlm.nih.gov/genbank/statistics/"


def main():
    page = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8")
    table = page[page.index('id="stats_table"'):]
    table = table[:table.index("</table>")]
    cells = [[html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]
             for r in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)]
    assert cells[1] == ["Release", "Date", "Bases", "Sequences", "Bases", "Sequences"], cells[:2]
    rows = []
    for rel, date, gb, gs, wb, ws in cells[2:]:
        assert re.fullmatch(r"\d+(\.\d+)?", rel), rel
        num = lambda s: s.replace(",", "") if s else ""
        assert all(re.fullmatch(r"\d*", num(x)) for x in (gb, gs, wb, ws)), (rel, gb, gs, wb, ws)
        rows.append([rel, datetime.strptime(date, "%b %Y").strftime("%Y-%m"), num(gb), num(gs), num(wb), num(ws)])
    assert len(rows) > 230 and rows[0][1] == "1982-12", (len(rows), rows[:1])
    with open(ROOT / "data" / "genbank-releases.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["release", "date", "genbank_bases", "genbank_sequences", "wgs_bases", "wgs_sequences"])
        w.writerows(rows)
    print(f"{len(rows)} releases, {rows[0][1]} to {rows[-1][1]}")


if __name__ == "__main__":
    main()
