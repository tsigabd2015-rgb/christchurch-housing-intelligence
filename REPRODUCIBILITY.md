# Reproducibility guide

This guide is for someone opening the repository for the first time. It describes three different tasks. Reading the published results does not require the source datasets. Rebuilding them does.

The approved comparison is Step 7. Steps 5 and 6 are an earlier join of all Airbnb room types to the all-dwelling tenancy aggregate. They are not the source of the published tables or charts.

The saved results cannot be regenerated from the GitHub files alone. The listing extracts, the bond file, and the geographic concordance stay local because of size, licensing, and personal information in the listing files. See [DATA_SOURCES.md](DATA_SOURCES.md).

## Workflow 1: Inspect published results

No download of Inside Airbnb, Tenancy Services, or Stats NZ files is required.

From a clone of the repository, start with:

- [README.md](README.md), for the question, the headline counts, and the charts
- [reports/academic_research_report.md](reports/academic_research_report.md)
- [reports/professional_industry_report.md](reports/professional_industry_report.md)
- [output/Step7_methodology.md](output/Step7_methodology.md)

Published aggregate tables:

| File | Contents |
| --- | --- |
| [output/csv/Step7_primary_sa2_quarter.csv](output/csv/Step7_primary_sa2_quarter.csv) | One row per entire-home SA2-quarter, including ineligible rows |
| [output/csv/Step7_room_type_city_quarter.csv](output/csv/Step7_room_type_city_quarter.csv) | City medians by room type and quarter |
| [output/csv/Step7_coverage_by_quarter.csv](output/csv/Step7_coverage_by_quarter.csv) | Mutually exclusive coverage counts |
| [output/csv/Step7_price_month_coverage.csv](output/csv/Step7_price_month_coverage.csv) | Months with and without prices |
| [output/csv/Step7_house_without_entire_home.csv](output/csv/Step7_house_without_entire_home.csv) | Published House rents with no entire-home listing |
| [output/csv/Step7_validation_counts.csv](output/csv/Step7_validation_counts.csv) | Headline counts used in the reports |

Charts, also embedded in the README and the reports:

- [output/image/Step7_quarterly_price_comparison.png](output/image/Step7_quarterly_price_comparison.png)
- [output/image/Step7_sa2_converted_difference_2025Q4.png](output/image/Step7_sa2_converted_difference_2025Q4.png)
- [output/image/Step7_sa2_converted_difference_2026Q1.png](output/image/Step7_sa2_converted_difference_2026Q1.png)
- [output/image/Step7_sa2_converted_difference_2026Q2.png](output/image/Step7_sa2_converted_difference_2026Q2.png)
- [output/image/Step7_room_type_city_quarter.png](output/image/Step7_room_type_city_quarter.png)
- [output/image/Step7_coverage.png](output/image/Step7_coverage.png)

These tables contain SA2 codes, area names, counts, and medians. They do not contain host names, listing identifiers, or coordinates.

Verified headline figures in the primary and validation tables:

- 250 eligible comparisons: 74 in 2025Q4, 87 in 2026Q1, and 89 in 2026Q2
- Median converted differences of $76.36, $174.43, and $157.00
- 161 Airbnb-only SA2-quarters in 2026Q3

2025Q4 is October–November. 2026Q1 is March only. The converted difference is not profit.

## Workflow 2: Run Step 7

Step 7 reads three local files and writes the aggregate tables, charts, and methodology note. It does not call the geocoding API.

### Local inputs

| Path | What it is |
| --- | --- |
| `output/csv/Step4_listings_with_SA2.csv` | Christchurch listings with an SA2 code already attached. Listing-level. Not in the public repository |
| `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv` | Detailed quarterly bond extract. Not in the public repository |
| `data/stat_area_data/geographic-areas-table-2023.csv` | Stats NZ Geographic Areas Table 2023. Not in the public repository |

Place the bond file and the concordance at those paths. The Step 4 file is produced by Workflow 3, or it may already exist on the machine that built the published results. Do not commit it.

A bond file downloaded later from Tenancy Services can differ from the extract behind the saved tables.

### Environment

The dependency list was recorded for Python 3.14.1.

```text
python -m venv .venv
```

Windows:

```text
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

macOS or Linux:

```text
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Step 7 needs pandas, NumPy, and Matplotlib. `requests` and `python-dotenv` are installed with the same file because Step 4 imports them. Step 7 does not need an API key.

### Command

From the repository root:

```text
python code/Step7_airbnb_rental_analysis.py
```

### Outputs the script writes

- `output/csv/Step7_primary_sa2_quarter.csv`
- `output/csv/Step7_room_type_city_quarter.csv`
- `output/csv/Step7_coverage_by_quarter.csv`
- `output/csv/Step7_price_month_coverage.csv`
- `output/csv/Step7_house_without_entire_home.csv`
- `output/csv/Step7_validation_counts.csv`
- `output/image/Step7_quarterly_price_comparison.png`
- `output/image/Step7_sa2_converted_difference_2025Q4.png`
- `output/image/Step7_sa2_converted_difference_2026Q1.png`
- `output/image/Step7_sa2_converted_difference_2026Q2.png`
- `output/image/Step7_room_type_city_quarter.png`
- `output/image/Step7_coverage.png`
- `output/Step7_methodology.md`

Running the script replaces those files. Keep a copy of the published versions if the local inputs are not the same extract.

### Checks that stop a mismatched extract

Step 7 stops when the local tenancy extract does not match a small set of published House figures used to guard this run. Those checks include:

- the three House-only SA2-quarters retained in the primary file, with their published bond counts and weekly rents
- Christchurch Central missing a House rent in 2025Q4 and 2026Q2, and using the published 2026Q1 House rent and bond count
- no `November-2026` month label in the Step 4 file
- no SA2 363800 in the primary output
- coverage categories that sum to the SA2-quarter total for each quarter

A failed check means the inputs differ from the extract behind the published tables. It does not mean the saved CSVs in a fresh clone should be overwritten.

## Workflow 3: Run the complete pipeline

The full pipeline rebuilds every generated file, including the listing-level SA2 file and the earlier Step 5 join. It is the wrong command for a casual refresh of the charts.

### Source files

Download the files in [DATA_SOURCES.md](DATA_SOURCES.md) and keep them local.

| Local path | Source |
| --- | --- |
| `data/airbnb_data/` | Inside Airbnb New Zealand listings summaries for October 2025 through August 2026. There is no September file. December 2025, January 2026, and February 2026 are present and unpriced |
| `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv` | Tenancy Services detailed quarterly bond file |
| `data/stat_area_data/geographic-areas-table-2023.csv` | Stats NZ Geographic Areas Table 2023 |

Inside Airbnb asks users not to republish listing files. This repository follows that request.

### API key and network

Steps 4 and 4b query Stats NZ layer `98970` through the Datafinder vector endpoint. They need:

- a network connection
- a Koordinates API key in the environment variable `API_KEY`

Copy `.env.example` to `.env` and set the key there. `.env` is ignored by Git. Do not commit a key. Step 7 does not read the key and does not repeat the query when `output/csv/Step4_listings_with_SA2.csv` already exists.

The query property stored on each listing is `SA22019_V1_00`. In this project those values are SA2 2018 codes.

### Command

From the repository root, after the source files and the API key are in place:

```text
python code/run_pipeline.py
```

The runner executes, in order:

1. `Step1_aggregate_listings.py` — stack the monthly Christchurch listing files
2. `Step2_cleaned_listings.py` — drop host and review fields, keep blank prices
3. `Step3_cleaning_tenancy_data.py` — clean the bond extract from 2025Q4 onward
4. `Step4_listings_with_SA2.py` — API assignment of SA2 codes
5. `Step4b_listings_with_SA2_fill_missing.py` — retry coordinates still missing an SA2
6. `Step5_joined_listings_tenancy.py` — earlier all-room-type join to the all-dwelling aggregate
7. `Step6_SQL.py` — SQLite copy of that earlier join
8. `Step7_airbnb_rental_analysis.py` — approved comparison

### Why this should not be run casually

- Steps 4 and 4b send coordinates to an external API. Repeating them is slow and depends on a personal key.
- Step 1 output and the Step 4 file contain listing-level fields. They are local working files.
- Steps 5 and 6 rebuild a different comparison from the one published in the reports. Using `output/joined.db` or `Step5_joined_listings_tenancy.csv` as if it were the Step 7 result will mix room types and use the all-dwelling rent.
- Step 7 overwrites the published aggregate CSVs, charts, and methodology note.
- A newer bond file can fail Step 7’s published-value checks and stop the run after the earlier steps have already rewritten their outputs.

Prefer Workflow 1 for review. Use Workflow 2 only when the three local inputs are the files that should define the next Step 7 run. Use Workflow 3 only when the SA2 assignment itself needs to be rebuilt.

## Tests

The tests do not read the production CSVs and do not write the Step 7 outputs.

```text
python code/tests/test_step7_analysis.py -v
```

Run that file directly. Importing the tests as `code.tests` collides with Python’s standard-library `code` module.

## What a successful reading looks like

A reader who has only the GitHub repository can check the 250 eligible comparisons, the partial-quarter limits, and the charts. A reader who wants the same numbers from a fresh Step 7 run needs the unpublished local inputs, and those inputs have to match the extract this run was checked against.
