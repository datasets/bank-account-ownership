# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/bank-account-ownership.csv')))
g=lambda a,y,c='account_pct': next((x[c] for x in r if x['iso3']==a and x['year']==y), None)
print([g('WLD',y) for y in ('2011','2014','2017','2021','2024')], g('LIC','2011'), g('LIC','2024'))
for a in ('IND','KEN','NGA'): print(a, g(a,'2011'), g(a,'2024'))
print(g('WLD','2024','women_pct'), g('WLD','2024','men_pct'), g('WLD','2024','poorest_40_pct'), g('WLD','2024','richest_60_pct'))
print(len(r), len({x['iso3'] for x in r if x['kind']=='economy'}), len({x['iso3'] for x in r if x['kind']=='aggregate'}))
PY
```

Expected: World 50.6, 61.7, 69.3, 73.8, 78.7; low income 10.4 -> 46.4; India 35.2 -> 89.0; Kenya 42.3 -> 90.1; Nigeria 29.7 -> 63.3; women 76.6, men 80.9; poorest 40% 72.4, richest 60% 83.0. 770 rows, 162 economies, 12 aggregates.
