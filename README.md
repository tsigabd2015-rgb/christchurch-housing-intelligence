# Christchurch housing intelligence

A descriptive comparison of nightly Airbnb asking prices for entire homes with the nightly equivalent of published weekly House rents across Christchurch neighbourhoods.

The short-stay figure is an advertised nightly price. The long-term figure is a median weekly bond rent divided by seven. **The converted difference is not profit, revenue, yield, or an investment return.** It does not show what a guest paid, and it does not show that short-term listings caused long-term rents to change.

**2025Q4 and 2026Q1 are partial price periods.** December 2025, January 2026, and February 2026 have no Airbnb prices. 2025Q4 uses October and November only. 2026Q1 uses March only. 2026Q2 uses April, May, and June. Listings continue through August 2026, but 2026Q3 has no tenancy comparison.

## Project overview

The comparison is shown in quarterly distributions, neighbourhood-level ranked charts, a room-type comparison, and coverage charts. It does not contain a geographic map. Entire-home Airbnb asking prices are summarised by statistical area and quarter. Published median weekly rents for House bonds, all bedroom counts, are converted to a nightly figure only so the two numbers can be read together.

The work is a data-preparation and descriptive-statistics project. It does not forecast rents, rank investment opportunities, or estimate a causal effect of short-term listings.

## Research question and objectives

How do short-term Airbnb asking prices for entire homes vary across Christchurch neighbourhoods compared with the nightly equivalent of long-term House rents, and how do these differences vary over time?

The objectives are to:

1. Measure entire-home asking prices by SA2 and quarter without counting a listing once for every month it appears.
2. Attach the published House, all-bedroom median weekly rent and convert it to a nightly equivalent.
3. Rank only area-quarters with at least five priced entire homes and a published House rent.
4. Summarise private-room, hotel-room, and shared-room asking prices separately.
5. Keep partial quarters, missing prices, and missing rents visible.

Supporting questions, the full write-up, and the neighbourhood rankings are in the [academic research report](reports/academic_research_report.md) and the [professional industry report](reports/professional_industry_report.md).

## Key findings

These figures are taken from the saved Step 7 tables.

- The primary file has 653 entire-home SA2-quarter rows. Of the 492 rows in the three tenancy quarters, **250** are eligible.
- In every eligible comparison, the entire-home nightly asking-price median is above weekly House rent divided by seven.
- Citywide entire-home medians are a different statistic from the median across neighbourhoods. They are $174.50, $260.00, $236.00, and $249.00 across the four quarters. Private rooms are lower. Shared rooms describe four priced listings in each quarter.

Neighbourhood examples, including large-sample results such as Sumner and one-quarter extremes such as Heathcote Valley, are interpreted in the reports. They are descriptions of the eligible file, not evidence of host profit.

## Key performance indicators

| Indicator | Value |
| --- | --- |
| Eligible SA2-quarter comparisons | 250 |
| Eligible comparisons by quarter | 74 in 2025Q4, 87 in 2026Q1, 89 in 2026Q2 |
| Median converted difference | $76.36, $174.43, and $157.00 |
| Airbnb-only SA2-quarters in 2026Q3 | 161 |

The median difference is the median, across eligible areas, of entire-home nightly asking price minus weekly House rent / 7. The 2026Q1 median uses March prices only.

## Visual analytical results

![Eligible SA2 asking prices and House nightly equivalents by quarter](output/image/Step7_quarterly_price_comparison.png)

*Eligible neighbourhoods in 2025Q4 (October–November), 2026Q1 (March only), and 2026Q2 (April–June). House values are weekly rent / 7. The gap is not profit.*

![2025Q4 converted differences by SA2](output/image/Step7_sa2_converted_difference_2025Q4.png)

*2025Q4 converted difference for 74 eligible SA2s. Prices are October and November 2025 only.*

![2026Q1 converted differences by SA2](output/image/Step7_sa2_converted_difference_2026Q1.png)

*2026Q1 converted difference for 87 eligible SA2s. Prices are March 2026 only.*

![2026Q2 converted differences by SA2](output/image/Step7_sa2_converted_difference_2026Q2.png)

*2026Q2 converted difference for 89 eligible SA2s. Prices are April, May, and June 2026.*

![City room-type asking-price medians](output/image/Step7_room_type_city_quarter.png)

*City-level medians of listing-level quarterly asking prices. Entire homes, private rooms, hotel rooms, and shared rooms are separate series. 2026Q3 is July–August and is not matched to a bond rent.*

![Monthly price availability and coverage classes](output/image/Step7_coverage.png)

*December 2025, January 2026, and February 2026 have no prices. The lower panel uses mutually exclusive coverage classes. 2026Q3 is Airbnb-only.*

## Methodology summary

| Rule | Choice |
| --- | --- |
| Airbnb room type | Entire home/apt |
| Tenancy category | House, bedroom category ALL |
| Not used as a substitute | All-dwelling aggregate, Apartment, Flat |
| Airbnb quarterly price | Median of each listing’s non-null monthly prices, then the median of those listing medians |
| House nightly equivalent | Published median weekly House rent / 7 |
| Eligible quarters | 2025Q4, 2026Q1, 2026Q2 |
| Eligible sample | At least five priced entire homes and a published House rent |
| Other room types | Separate city medians. No tenancy match |
| Missing values | Left missing. Not filled with zero |

Step 7 is the approved comparison. Steps 5 and 6 preserve an earlier join of all room types to the all-dwelling tenancy aggregate. That earlier join is not the published result.

The full rules are in [output/Step7_methodology.md](output/Step7_methodology.md) and [design_principles.md](design_principles.md).

## Data sources and geography

The public repository does not include the source datasets. Download instructions, licences, and attribution are in [DATA_SOURCES.md](DATA_SOURCES.md).

| Source | Licence stated by the publisher | Role |
| --- | --- | --- |
| [Inside Airbnb](https://insideairbnb.com/get-the-data/) New Zealand listings summaries | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The publisher asks users not to republish the listing files | Local input to Steps 1–4 |
| [Tenancy Services rental bond data](https://www.tenancy.govt.nz/about-tenancy-services/data-and-statistics/rental-bond-data/) | [CC BY 3.0 New Zealand](https://creativecommons.org/licenses/by/3.0/nz/). Credit the Ministry of Business, Innovation and Employment | House rents |
| [Stats NZ Geographic Areas Table 2023](https://datafinder.stats.govt.nz/table/111243-geographic-areas-table-2023/) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Stats NZ | Christchurch City filter and SA2 names |

Geography is **SA2 2018**, limited to the Christchurch City territorial authority. SA2 363800 is excluded. Names are the 2018 names. The current Tenancy Services page describes its own release as SA2-2019, with suppression below five bonds and rounding to base 3. Those statements describe the current publisher page. This comparison does not recode the stored SA2s, and it does not add a suppression threshold. A published House rent is used as published. A missing rent stays missing.

Listing months run from October 2025 through August 2026. There is no September 2026 file. The tenancy comparison stops at the quarter starting 1 April 2026.

## Technology stack

Used in this repository:

- Python 3.14.1, as recorded for the dependency set
- pandas, for cleaning, joins, and medians
- NumPy, for array operations inside the listing and chart steps
- Matplotlib, for the Step 7 charts
- SQLite, through the Python standard library, for the Step 6 copy of the earlier join
- Requests and python-dotenv, for the Step 4 coordinate lookup only
- The Stats NZ geographic concordance and the Datafinder query used to assign SA2 codes
- Git and GitHub, for version control of the public project files
- unittest, for the 12 synthetic Step 7 checks

Step 6 SQL is not the source of the published comparison. The repository does not use Power BI, Streamlit, or a predictive model.

## Repository structure

```text
code/                         pipeline scripts and tests
data/                         local source files; not published
output/csv/Step7_*.csv        aggregate tables
output/image/Step7_*.png      charts embedded above
output/Step7_methodology.md   approved comparison rules
reports/                      academic and industry reports
DATA_SOURCES.md               licences and download instructions
REPRODUCIBILITY.md            three ways to use the project
```

Listing-level files, SQLite databases, and backup copies stay on the machine that ran the pipeline. `.gitignore` excludes them.

## Reproducibility instructions

[REPRODUCIBILITY.md](REPRODUCIBILITY.md) separates three workflows:

1. Read the published tables, charts, and reports. No source download is required.
2. Rerun Step 7 from local inputs, without repeating the geocoding API.
3. Rerun the full pipeline, which needs an API key, network access, and the source files, and which overwrites generated outputs.

A new user cannot regenerate the tables from this repository alone. The listing, bond, and concordance files have to be obtained from the publishers.

## Testing and validation

From the repository root:

```text
python code/tests/test_step7_analysis.py -v
```

The 12 tests check listing-level medians, null prices, separate room types, the House filter, division by seven, the five-listing rule, missing rent, exclusion of SA2 363800, and the refusal to substitute the all-dwelling rent. They use synthetic data. They do not recompute the 250 published comparisons.

Run the file directly. `python -m unittest code.tests...` fails because Python’s standard-library `code` module hides this project’s `code` folder.

Step 7 also stops if a small set of published House figures in the local tenancy extract no longer match the checks written for this run, including the retained House-only records and the Christchurch Central quarters. A newer bond download can fail those checks. The CSVs in `output/csv/` are the published results.

## Limitations

- Asking prices are not transaction prices. Occupancy, fees, and discounts are absent.
- Dividing a weekly bond rent by seven changes the unit. It does not make the contracts equivalent.
- 2025Q4 omits December. 2026Q1 omits January and February. 2026Q2 is the only tenancy quarter with a price in each month.
- Many eligible areas have fewer than ten priced entire homes. Ranks at the five-listing boundary can move sharply.
- House medians and Airbnb listings are not the same dwellings.
- The current bond-data page describes SA2-2019 geography, suppression below five bonds, and rounding to base 3. This comparison uses SA2 2018 and does not add that threshold. The historical extract’s own suppression behaviour is not re-estimated here.
- SA2 2018 areas are statistical areas, not housing submarkets.

## Reports and supporting documentation

- [Academic research report](reports/academic_research_report.md)
- [Professional industry report](reports/professional_industry_report.md)
- [Step 7 methodology](output/Step7_methodology.md)
- [Design principles](design_principles.md)
- [Data sources and attribution](DATA_SOURCES.md)
- [Reproducibility guide](REPRODUCIBILITY.md)
- [Coding practices](better_coding_practices.md)

Aggregate tables:

- [SA2-quarter comparison](output/csv/Step7_primary_sa2_quarter.csv)
- [City room-type medians](output/csv/Step7_room_type_city_quarter.csv)
- [Coverage by quarter](output/csv/Step7_coverage_by_quarter.csv)
- [Price coverage by month](output/csv/Step7_price_month_coverage.csv)
- [House rents without an entire home](output/csv/Step7_house_without_entire_home.csv)
- [Validation counts](output/csv/Step7_validation_counts.csv)

## Skills demonstrated

The repository is a record of applied analysis work. It shows:

- Structuring a multi-step Python pipeline with separate inputs, transforms, and outputs.
- Cleaning listing and bond files in pandas, including nullable prices and aggregate rows that must not be double-counted.
- Joining a coordinate lookup to an official geographic concordance and keeping the SA2 vintage explicit.
- Choosing a median, a minimum sample, and a unit conversion, and stating what that conversion does not mean.
- Holding partial quarters, suppressed or missing rents, and thin samples in the output instead of dropping them silently.
- Checking the comparison rules with automated tests on synthetic data.
- Writing an academic report and a shorter industry note from the same verified tables.
- Preparing a public repository that publishes aggregate results and leaves listing-level personal data local.
