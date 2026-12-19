"""Download the Global Findex account ownership indicator (WB_FINDEX_ACCOUNT_T_D) from the World Bank Data360 API,
and World Bank country names, regions and income groups, into archive/raw/ (not committed).
    python3 scripts/fetch.py        (standard library only)
"""
import json, pathlib, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://data360api.worldbank.org/data360/data?DATABASE_ID=WB_FINDEX&INDICATOR=WB_FINDEX_ACCOUNT_T_D&top=1000&skip={}"


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
        return json.load(r)


RAW.mkdir(parents=True, exist_ok=True)
rows, skip = [], 0
while True:
    page = get(API.format(skip))
    rows += page["value"]
    skip += 1000
    if skip >= page["count"] or not page["value"]:
        break
    time.sleep(0.5)
if len(rows) != page["count"]:
    raise SystemExit(f"fetch: got {len(rows)} of {page['count']}")
(RAW / "account.json").write_text(json.dumps(rows))
# Country names, regions and income groups: the World Bank country API (falls back to the copy in archive/ if down).
try:
    (RAW / "wb-countries.json").write_text(json.dumps(get("https://api.worldbank.org/v2/country?format=json&per_page=400")))
except Exception as e:
    print("country API unavailable, using archive/wb-countries.json:", e)
print(len(rows), "observations")
