# Christchurch housing intelligence

A descriptive comparison of nightly Airbnb asking prices for entire homes with the nightly equivalent of published median weekly House rents across Christchurch SA2 areas, from October 2025 to June 2026.

The short-stay figure is an advertised nightly price. The long-term figure is a weekly bond rent placed on a nightly scale by dividing by seven. The gap between them is a unit conversion.

**The converted difference is not profit, yield, or an investment return.** It does not show what a host was paid, and it does not show that short-term listings caused long-term rents to change.

**2025Q4 and 2026Q1 are partial price periods.** December 2025, January 2026, and February 2026 have no Airbnb prices. 2025Q4 uses October and November only. 2026Q1 uses March only. 2026Q2 uses April, May, and June. 2026Q3, July and August, has Airbnb prices and no tenancy comparison.

## Research question

How do short-term Airbnb asking prices for entire homes vary across Christchurch neighbourhoods compared with the nightly equivalent of long-term House rents, and how do these differences vary over time?

Supporting questions:

1. How do Airbnb entire-home asking prices vary across Christchurch SA2 areas?
2. How do these asking prices compare with the nightly equivalent of median weekly House rents?
3. Which neighbourhoods have the largest and smallest descriptive price differences?
4. How do private-room, hotel-room, and shared-room asking prices differ from entire-home prices?
5. How do missing data, listing coverage, and tenancy availability affect the reliability of these comparisons?

## Key findings

These figures are copied from the saved Step 7 tables.

- The primary file has 653 entire-home SA2-quarter rows. The three tenancy quarters contain 492 of them. **250** are eligible: 74 in 2025Q4, 87 in 2026Q1, and 89 in 2026Q2.
- In every eligible comparison, the entire-home nightly asking-price median is above weekly House rent divided by seven.
- The median gap across eligible areas is **$76.36** in 2025Q4, **$174.43** in 2026Q1, and **$157.00** in 2026Q2.
- 2026Q3 has 161 Airbnb-only SA2-quarters.
- Citywide entire-home medians, which are a different statistic from the median across SA2s, are $174.50, $260.00, $236.00, and $249.00 for the four quarters. Private rooms are lower. Shared rooms are four priced listings in each quarter.

Neighbourhood detail, coverage, and the room-type table are in the reports linked below.

## Reports

- [Academic research report](reports/academic_research_report.md)
- [Professional industry report](reports/professional_industry_report.md)
- [Step 7 methodology](output/Step7_methodology.md)
- [Design principles](design_principles.md)
- [Data sources and attribution](DATA_SOURCES.md)

## Repository structure

```text
code/                         pipeline scripts and tests
data/airbnb_data/             local listing extracts; not published
data/tenancy_data/            local bond extract; not published
data/stat_area_data/          local concordance; not published
output/csv/Step7_*.csv        approved aggregate tables
output/image/Step7_*.png      approved charts
output/Step7_methodology.md
reports/                      academic and industry reports
```

Listing-level files, intermediate joins, SQLite databases, and backup copies remain on the machine that ran the pipeline. They are excluded by `.gitignore`.

## Data sources

Users must obtain three source files. This repository does not contain them. Full attribution, licences, and the publisher's no-republication request are in [DATA_SOURCES.md](DATA_SOURCES.md).

| Source | Where to get it | Local path |
| --- | --- | --- |
| Inside Airbnb New Zealand listings summaries, October 2025–August 2026 | [Inside Airbnb](https://insideairbnb.com/get-the-data/) | `data/airbnb_data/` |
| Tenancy Services detailed quarterly bond file | [Rental bond data](https://www.tenancy.govt.nz/about-tenancy-services/data-and-statistics/rental-bond-data/) | `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv` |
| Stats NZ Geographic Areas Table 2023 | [Datafinder table 111243](https://datafinder.stats.govt.nz/table/111243-geographic-areas-table-2023/) | `data/stat_area_data/geographic-areas-table-2023.csv` |

Inside Airbnb licenses the public download under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and asks users **not to republish** the listing data. Credit Inside Airbnb, and download your own copy. The files contain host names and precise coordinates.

The bond statistics are published by the Ministry of Business, Innovation and Employment under [CC BY 3.0 New Zealand](https://creativecommons.org/licenses/by/3.0/nz/). Credit the Ministry. The geographic concordance is published by Stats NZ under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Stats NZ.

The analysis uses **SA2 2018** codes and SA2 2018 names, limited to the Christchurch City territorial authority. SA2 363800 is excluded. The current Tenancy Services page describes its own release as SA2-2019. This project does not recode the stored listing codes to that vintage.

Step 4 also needs a Koordinates API key in `API_KEY` to query Stats NZ layer 98970. See `.env.example`. Step 7 does not use that key.

A later bond-file download can differ from the extract behind the saved tables. Step 7 stops if published House checks in the script no longer match. The CSVs already in `output/csv/` are the published results.

## Pipeline

| Step | Script | What it does |
| --- | --- | --- |
| 1 | `code/Step1_aggregate_listings.py` | Stack the monthly Christchurch listing files |
| 2 | `code/Step2_cleaned_listings.py` | Drop host and review fields. Keep blank prices |
| 3 | `code/Step3_cleaning_tenancy_data.py` | Clean the bond extract from 2025Q4 onward |
| 4 | `code/Step4_listings_with_SA2.py` | **API step.** Assign an SA2 to each coordinate |
| 4b | `code/Step4b_listings_with_SA2_fill_missing.py` | Retry coordinates that Step 4 left missing |
| 5 | `code/Step5_joined_listings_tenancy.py` | Earlier all-room-type join. Not the approved comparison |
| 6 | `code/Step6_SQL.py` | Load that earlier join into SQLite. Not read by Step 7 |
| 7 | `code/Step7_airbnb_rental_analysis.py` | **Approved comparison** |

`code/run_pipeline.py` runs all eight scripts. Steps 4 and 4b require the API key and network access. They write the listing-level file `output/csv/Step4_listings_with_SA2.csv`, which stays local.

**Step 7 can be run without repeating the API call** when these local files already exist:

- `output/csv/Step4_listings_with_SA2.csv`
- `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv`
- `data/stat_area_data/geographic-areas-table-2023.csv`

## Approved methodology

- Airbnb room type: Entire home/apt.
- Tenancy dwelling type: House. Bedroom category: ALL.
- No substitute from the all-dwelling aggregate, Apartment, or Flat.
- Quarterly Airbnb price: median of each listing's non-null monthly prices, then the median of those listing medians in the SA2-quarter.
- House nightly equivalent: published median weekly House rent / 7.
- Eligible comparison: 2025Q4, 2026Q1, or 2026Q2, at least five priced entire homes, and a published House rent.
- Private room, hotel room, and shared room stay in separate city summaries. They are not matched to a tenancy category.

## Missing data

Blank listing prices stay blank and are omitted from medians. They are not treated as zero. A missing House rent leaves the nightly equivalent and the difference blank. Area-quarters that fail the five-listing rule, or that lack a House rent, remain in the primary table with an exclusion reason. 2026Q3 remains in the file as an Airbnb-only quarter. Months with no prices remain visible in `output/csv/Step7_price_month_coverage.csv`.

## Results and charts

Aggregate tables:

- [SA2-quarter comparison](output/csv/Step7_primary_sa2_quarter.csv)
- [City room-type medians](output/csv/Step7_room_type_city_quarter.csv)
- [Coverage by quarter](output/csv/Step7_coverage_by_quarter.csv)
- [Price coverage by month](output/csv/Step7_price_month_coverage.csv)
- [House rents without an entire home](output/csv/Step7_house_without_entire_home.csv)
- [Validation counts](output/csv/Step7_validation_counts.csv)

Charts, also embedded from the reports:

- [Quarterly price comparison](output/image/Step7_quarterly_price_comparison.png)
- [2025Q4 differences](output/image/Step7_sa2_converted_difference_2025Q4.png)
- [2026Q1 differences](output/image/Step7_sa2_converted_difference_2026Q1.png)
- [2026Q2 differences](output/image/Step7_sa2_converted_difference_2026Q2.png)
- [Room-type medians](output/image/Step7_room_type_city_quarter.png)
- [Coverage](output/image/Step7_coverage.png)

## Install

The dependency set was recorded for Python 3.14.1. Create a virtual environment, then install from the lock-style list in `requirements.txt`. This includes pandas, numpy, matplotlib, `requests`, and `python-dotenv`.

```text
python -m venv .venv
```

On Windows:

```text
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

On macOS or Linux:

```text
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`python-dotenv` is required only for Steps 4 and 4b. It is listed because those scripts import it. The Step 7 tables in this repository were produced without installing that package during the documentation update.

Copy `.env.example` to `.env` and set `API_KEY` only if you intend to rerun Step 4. Do not commit `.env`.

## Run Step 7

From the repository root, after the three local inputs listed above are in place:

```text
python code/Step7_airbnb_rental_analysis.py
```

The script overwrites the Step 7 CSVs, charts, and methodology note. It does not rebuild Steps 1–6 and it does not call the geocoding API.

## Run the tests

From the repository root:

```text
python code/tests/test_step7_analysis.py
```

The tests are synthetic checks of the Step 7 rules. They do not recompute the 250 published comparisons. Run the file directly. `python -m unittest code.tests...` fails because Python's standard-library `code` module hides this project's `code` folder.

## Limitations

- Asking prices are not prices guests paid. Occupancy, fees, and discounts are not in the comparison.
- Dividing a weekly bond rent by seven does not make the two contracts equivalent.
- 2025Q4 omits December. 2026Q1 omits January and February. 2026Q2 is the only tenancy quarter with a price in each month.
- Many eligible areas have fewer than ten priced entire homes. Ranks at the five-listing boundary can move sharply.
- House medians and Airbnb listings are not the same dwellings.
- The bond release suppresses small cells and rounds counts. This comparison does not add a second suppression rule, and a missing published rent stays missing.
- SA2 2018 areas are statistical areas, not housing submarkets.
- Reproducing Step 7 requires local source files. A newer bond extract can fail the script's published-value checks. The saved aggregate tables remain the published record.
