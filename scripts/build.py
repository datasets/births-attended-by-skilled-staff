"""Build births attended by skilled health staff, by country and year, from the World Bank's World Development
Indicators, which republish the UNICEF/WHO joint database under CC BY 4.0.

Writes data/births-attended.csv. Standard library only. Run: python3 scripts/build.py
Add --archive to also save the raw API answers, gzipped, in archive/.
"""
import csv
import datetime
import gzip
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.worldbank.org/v2"
MEASURES = {"skilled_attendant_percent": "SH.STA.BRTC.ZS", "antenatal_visit_percent": "SH.STA.ANVC.ZS"}
# The World Bank has some 80 overlapping country groups. Keep the world, its seven regions and four income groups.
GROUPS = {"WLD": "World", "EAS": "Region", "ECS": "Region", "LCN": "Region", "MEA": "Region", "NAC": "Region",
          "SAS": "Region", "SSF": "Region", "HIC": "Income group", "UMC": "Income group", "LMC": "Income group",
          "LIC": "Income group"}
TYPES = ["World", "Region", "Income group", "Country"]


def fetch(path, name):
    url = f"{API}/{path}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "DataHub (datahub.io)"})
            raw = urllib.request.urlopen(req, timeout=180).read()
            meta, rows = json.loads(raw)
            break
        except (OSError, ValueError):
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))
    assert meta["pages"] == 1 and len(rows) == meta["total"], (url, meta)
    if "--archive" in sys.argv:
        (ROOT / "archive" / f"{name}.json.gz").write_bytes(gzip.compress(raw, 9, mtime=0))
    return rows


def main():
    places, iso3 = {}, {}
    for c in fetch("country?format=json&per_page=1000", "countries"):
        iso3[c["iso2Code"]] = c["id"]
        if c["region"]["value"] != "Aggregates":
            places[c["id"]] = {"code": c["id"], "name": c["name"].strip(), "type": "Country",
                               "region": c["region"]["value"].strip(), "income_group": c["incomeLevel"]["value"]}
        elif c["id"] in GROUPS:
            places[c["id"]] = {"code": c["id"], "name": c["name"].strip(), "type": GROUPS[c["id"]],
                               "region": "", "income_group": ""}
    assert set(GROUPS) <= set(places), set(GROUPS) - set(places)

    def series(indicator):
        # The answer leaves the three-letter code blank for income groups, so match on the two-letter one.
        rows = fetch(f"country/all/indicator/{indicator}?format=json&per_page=30000"
                     f"&date=1970:{datetime.date.today().year}", indicator)
        out = {}
        for r in rows:
            assert r["indicator"]["id"] == indicator, r
            code = iso3[r["country"]["id"]]
            if r["value"] is not None and code in places:
                assert (code, r["date"]) not in out, r
                assert 0 <= r["value"] <= 100, r
                out[code, r["date"]] = round(r["value"], 2)
        return out

    values = {m: series(i) for m, i in MEASURES.items()}
    births = values["skilled_attendant_percent"]
    assert "1980" <= min(y for _, y in births) <= "1986", min(y for _, y in births)

    keys = sorted(set().union(*values.values()),
                  key=lambda k: (TYPES.index(places[k[0]]["type"]), places[k[0]]["name"], k[1]))
    rows = [{**places[c], "year": y, **{m: v.get((c, y), "") for m, v in values.items()}} for c, y in keys]

    countries = {c for c, _ in births if places[c]["type"] == "Country"}
    assert len(countries) >= 195 and len(births) >= 2900 and len(rows) >= 3000, (len(countries), len(births), len(rows))
    assert {"IND", "WLD", "NGA", "NPL", "SOM"} <= {c for c, _ in births}
    with open(ROOT / "data" / "births-attended.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(countries)} countries, {len(rows)} rows, {min(r['year'] for r in rows)} to {max(r['year'] for r in rows)}")


if __name__ == "__main__":
    main()
