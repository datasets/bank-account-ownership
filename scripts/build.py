"""Build data/bank-account-ownership.csv from the Global Findex download in archive/raw/ (run scripts/fetch.py first).
    python3 scripts/build.py        (standard library only)

One row per economy (or aggregate) and survey year: the share of adults (15+) with an account at a bank or other
financial institution or a mobile-money account, for everyone and by sex, age, income, place, work and education.
Each split is the observation where only that dimension is broken down and the others are totals.
Names, regions and income groups come from the World Bank country API (archive/raw/wb-countries.json, or the copy
in archive/). Stops on a repeated observation or a code without a name.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
DIMS = ["SEX", "AGE", "URBANISATION", "COMP_BREAKDOWN_1", "COMP_BREAKDOWN_2", "COMP_BREAKDOWN_3"]
TOTAL = {"SEX": "_T", "AGE": "Y_GE15", "URBANISATION": "_T", "COMP_BREAKDOWN_1": "_T", "COMP_BREAKDOWN_2": "_T", "COMP_BREAKDOWN_3": "_T"}
SPLITS = {None: "account_pct", ("SEX", "F"): "women_pct", ("SEX", "M"): "men_pct", ("COMP_BREAKDOWN_1", "INCOME_Q1T2"): "poorest_40_pct",
          ("COMP_BREAKDOWN_1", "INCOME_GE_Q3"): "richest_60_pct", ("AGE", "Y15T24"): "age_15_24_pct", ("AGE", "Y_GE25"): "age_25_plus_pct",
          ("URBANISATION", "RUR"): "rural_pct", ("URBANISATION", "URB"): "urban_pct", ("COMP_BREAKDOWN_2", "LFP_INWORK"): "in_work_pct",
          ("COMP_BREAKDOWN_2", "LFP_OUTWORK"): "out_of_work_pct", ("COMP_BREAKDOWN_3", "ISCED11_0T1"): "primary_or_less_pct",
          ("COMP_BREAKDOWN_3", "ISCED11_GE_2_3"): "secondary_or_more_pct"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


cpath = RAW / "wb-countries.json" if (RAW / "wb-countries.json").exists() else ROOT / "archive" / "wb-countries.json"
meta = {c["id"]: c for c in json.loads(cpath.read_text())[1]}
# Economies the country API does not list.
meta.setdefault("TWN", {"name": "Taiwan, China", "region": {"value": "East Asia & Pacific"}, "incomeLevel": {"value": "High income"}})
by, seen = {}, set()
for o in json.loads((RAW / "account.json").read_text()):
    diff = [(d, o[d]) for d in DIMS if o[d] != TOTAL[d]]
    if len(diff) > 1:
        continue
    col = SPLITS.get(diff[0] if diff else None)
    if not col:
        continue
    key = (o["REF_AREA"], o["TIME_PERIOD"], col)
    if key in seen:
        fail(f"repeated {key}")
    seen.add(key)
    a = o["REF_AREA"]
    if a not in meta:
        fail(f"no name for {a}")
    m = meta[a]
    agg = m["region"]["value"].strip() == "Aggregates"
    row = by.setdefault((a, o["TIME_PERIOD"]), {"year": o["TIME_PERIOD"], "iso3": a, "economy": m["name"], "kind": "aggregate" if agg else "economy",
                                                "region": "" if agg else m["region"]["value"].strip(), "income_group": "" if agg else m["incomeLevel"]["value"].strip()})
    row[col] = f"{float(o['OBS_VALUE']):.1f}"
rows = [r for r in by.values() if r.get("account_pct")]
rows.sort(key=lambda r: (r["kind"], r["economy"], r["year"]))
FIELDS = ["year", "iso3", "economy", "kind", "region", "income_group", *SPLITS.values()]
with open(ROOT / "data" / "bank-account-ownership.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(rows)
print(f"data/bank-account-ownership.csv: {len(rows)} rows, {len({r['iso3'] for r in rows if r['kind']=='economy'})} economies")
