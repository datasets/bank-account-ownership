Four in five adults worldwide (79%) had a bank or mobile-money account in 2024, up from half (51%) in 2011; in India the share rose from 35% to 89%. Account ownership in 162 economies from the World Bank's Global Findex surveys since 2011, by sex, income, age and more. Updated annually (checked monthly; the surveys come about every three years).

## What stands out

- **Half the world's adults had an account in 2011; four in five do now.** The share rose from 50.6% to 78.7% in 2024. In low-income economies it rose from 10% to 46%.
- **Leaps in India and Kenya.** India went from 35% to 89%, Kenya from 42% to 90% and Nigeria from 30% to 63%.
- **Gaps narrow but remain.** Worldwide in 2024, 77% of women had an account against 81% of men, and 72% of adults in the poorest 40% of households against 83% in the richest 60%.

## Data

### data/bank-account-ownership.csv

One row per economy (or World Bank aggregate) and survey year, 2011-2024 (770 rows, 162 economies across the available waves, 140 of them in 2024, and 12 aggregates): the share of adults with an account for everyone and for women and men, the poorest 40% and richest 60%, ages 15-24 and 25+, rural and urban, in and out of the labour force, and by education, with World Bank region and income group.

## Caveats

- **Surveys.** Findex is based on nationally representative surveys of about 1,000 adults per economy, so small changes are within the margin of error.
- **What counts changed after 2011.** From 2014 an account is one at a bank or other financial institution, held alone or jointly, or personal use of a mobile-money service in the past year; the 2011 survey counted financial-institution accounts only, so part of the rise since 2011 reflects mobile money being counted.
- **Waves every three years or so**; a few economies were surveyed in 2022 rather than 2021.

## Source and licence

Source: World Bank, Global Findex Database, account ownership (WB_FINDEX_ACCOUNT_T_D) from the Data360 API (https://data360.worldbank.org/en/dataset/WB_FINDEX), with economy names, regions and income groups from the World Bank country API, downloaded 19 December 2026.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0), as for World Bank data. Please credit the World Bank Global Findex Database.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks Data360 each month and rebuilds the CSV when a new Findex wave appears, committing it after the data gate passes.
