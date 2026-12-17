# Design principles

This document describes the implemented pipeline. The approved comparison is Step 7. Steps 5 and 6 preserve an earlier join. They are not the source of the published results. How to read or rerun the work is in [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

## 1. Question the pipeline answers

The published comparison describes how nightly Airbnb asking prices for entire homes vary across Christchurch SA2 areas, and how those prices sit against the nightly equivalent of published median weekly House rents.

The converted difference is the entire-home nightly asking-price median minus weekly House rent divided by seven. It is a unit conversion. It is not profit, yield, or an investment return.

## 2. Geography and period

- Geographic codes are SA2 2018. Names come from `SA22018_name` in the geographic concordance.
- The study area is the Christchurch City territorial authority (`TA2023_name`).
- SA2 363800, Oceanic Canterbury Region, is outside that boundary and is excluded.
- The Airbnb neighbourhood-group label "Christchurch City" is not the territorial-authority boundary. Step 7 applies the concordance after Step 1 has filtered on the neighbourhood group.
- Step 4 queries Stats NZ layer 98970. The API property `SA22019_V1_00` stores the SA2 2018 code. The analysis does not recode results to SA2 2023.
- Listing files run from October 2025 through August 2026. There is no September 2026 file.
- Tenancy quarters used in the comparison start on 1 October 2025, 1 January 2026, and 1 April 2026.
- December 2025, January 2026, and February 2026 have no Airbnb prices. 2025Q4 uses October and November. 2026Q1 uses March only. 2026Q2 uses April, May, and June. 2026Q3 uses July and August and has no tenancy comparison.

## 3. Inputs

Paths are relative to the repository root. The pipeline reads local files and does not modify `data/`.

The public repository does not include these source files. Download instructions are in [README.md](README.md) and [DATA_SOURCES.md](DATA_SOURCES.md).

| Input | Local path | Used by |
| --- | --- | --- |
| Monthly listing extracts | `data/airbnb_data/` | Step 1 |
| Tenancy bond extract | `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv` | Step 3 and Step 7 |
| Geographic concordance | `data/stat_area_data/geographic-areas-table-2023.csv` | Step 3 and Step 7 |
| Koordinates API key | environment variable `API_KEY` | Step 4 and Step 4b only |

Step 7 reads the tenancy extract and the concordance directly. It also reads `output/csv/Step4_listings_with_SA2.csv`. It does not read the Step 5 join and it does not call the API.

## 4. Steps

1. **Aggregate listings** (`code/Step1_aggregate_listings.py`). Read each monthly file, keep rows whose neighbourhood group is Christchurch City, label the month from the filename, and write `output/csv/Step1_aggregate_listings.csv`. This file still contains host names and coordinates. It stays local.
2. **Clean listings** (`code/Step2_cleaned_listings.py`). Drop host, review, and licence fields. Keep `minimum_nights`, coordinates, room type, and price. Blank prices stay blank.
3. **Clean tenancy data** (`code/Step3_cleaning_tenancy_data.py`). Keep quarters from 2025Q4 onward, drop the national location code `-99`, and keep bedroom category ALL. Write one file for the all-dwelling aggregate and one file that keeps specific dwelling types.
4. **Assign SA2** (`code/Step4_listings_with_SA2.py` and `code/Step4b_listings_with_SA2_fill_missing.py`). This is the only external-API stage. It sends coordinates to the Stats NZ query service and writes `output/csv/Step4_listings_with_SA2.csv`. That file is listing-level and stays local. A later Step 7 run can reuse it and does not repeat the API calls.
5. **Earlier join** (`code/Step5_joined_listings_tenancy.py`). Aggregate all room types to an SA2-quarter median and left-join the all-dwelling tenancy file. This is not the approved comparison.
6. **SQLite copy** (`code/Step6_SQL.py`). Load Step 4, the all-dwelling tenancy file, and the Step 5 join into `output/joined.db`. Step 7 does not read this database. Database files stay local.
7. **Approved comparison** (`code/Step7_airbnb_rental_analysis.py`). Build the SA2 and city results, coverage tables, methodology checks, and charts described below.

`code/run_pipeline.py` runs the eight scripts in this order. Steps 4 and 4b stop without an API key. Step 7 can be run on its own when the three local inputs already exist.

## 5. Approved Step 7 methodology

Primary comparison:

- Airbnb room type: Entire home/apt.
- Tenancy dwelling type: House.
- Tenancy bedroom category: ALL.
- No fallback to the all-dwelling row, Apartment, or Flat.
- A listing-quarter price is the median of that listing's non-null monthly prices in the quarter.
- The SA2-quarter price is the median of those listing-level medians.
- The House nightly equivalent is the published median weekly House rent divided by seven.
- The converted difference subtracts that nightly equivalent from the Airbnb median.
- An SA2-quarter is eligible in 2025Q4, 2026Q1, or 2026Q2 when it has at least five priced entire homes and a published House rent.
- Missing prices and missing rents stay missing. They are not filled with zero.

Secondary comparison:

- Private room, hotel room, and shared room are summarised separately at city level.
- They are not matched to a tenancy category.
- 2026Q3 is reported as Airbnb-only.

The script checks that a small set of published House figures, including the retained House-only records and the Christchurch Central quarters, still match the tenancy extract. A later bond file can fail those checks. The saved tables are the published results.

## 6. Public outputs

Step 7 writes aggregate tables to `output/csv/` and charts to `output/image/`. The public set is:

- `Step7_primary_sa2_quarter.csv`
- `Step7_room_type_city_quarter.csv`
- `Step7_coverage_by_quarter.csv`
- `Step7_price_month_coverage.csv`
- `Step7_house_without_entire_home.csv`
- `Step7_validation_counts.csv`
- `Step7_quarterly_price_comparison.png`
- `Step7_sa2_converted_difference_2025Q4.png`
- `Step7_sa2_converted_difference_2026Q1.png`
- `Step7_sa2_converted_difference_2026Q2.png`
- `Step7_room_type_city_quarter.png`
- `Step7_coverage.png`
- `output/Step7_methodology.md`

These tables contain SA2 codes, area names, counts, and published medians. They do not contain host names, listing identifiers, or coordinates.

Listing-level files, intermediate tenancy extracts, databases, backup copies, and the older count chart `airbnb_vs_rental_price.png` stay local.

## 7. Tests

`code/tests/test_step7_analysis.py` checks the Step 7 rules on synthetic data: listing-level medians, null prices, distinct counts, separate room types, the House filter, the division by seven, the difference, the five-listing rule, missing rent, exclusion of SA2 363800, quarter coverage, and the refusal to substitute the all-dwelling rent.

The tests do not recompute the published Christchurch counts. Run them with:

```text
python code/tests/test_step7_analysis.py
```

## 8. Code organisation

- Each numbered script has one pipeline job and a description at the top.
- Input and output paths are declared from `Path(__file__)`, so they do not depend on the shell's current directory. `run_pipeline.py` still starts each script with `code/` as the working directory.
- The API key is read from the environment. It is not written into source.
- Missing prices are kept in the cleaned listing file and dropped only inside price calculations.
