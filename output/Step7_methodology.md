# Step 7 methodology: Airbnb asking prices and long-term House rents

Airbnb asking prices and tenancy rents describe different rental markets. An Airbnb price in this analysis is a nightly asking price for a short stay. A tenancy rent is the published median weekly rent for active long-term bonds. The converted difference puts the weekly House rent on a nightly scale so the two published prices can be read side by side. That difference is a unit conversion and a descriptive comparison. It is not Airbnb profit, host revenue, an occupancy adjustment, or a measure of investment return.

## Data sources and periods

The analysis reads three existing files and does not change them:

- `output/csv/Step4_listings_with_SA2.csv` — Christchurch Airbnb listings with an SA2 2018 code. The month is the source file name. November 2025 is labelled `November-2025`.
- `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv` — published tenancy statistics. The latest `TimeFrame` in the file is 1 April 2026, which is 2026Q2.
- `data/stat_area_data/geographic-areas-table-2023.csv` — used to keep Christchurch City SA2 2018 codes and to attach `SA22018_name`. Codes are not recoded to SA2 2023.

Step 4 contains October 2025 through August 2026. There is no September 2026 file. December 2025, January 2026 and February 2026 have no prices for any room type. The priced months are therefore:

- 2025Q4: October and November 2025.
- 2026Q1: March 2026.
- 2026Q2: April, May and June 2026.
- 2026Q3: July and August 2026.

House rents are compared for 2025Q4, 2026Q1 and 2026Q2. 2026Q3 is an Airbnb-only quarter.

The Step 5 joined file and the SQLite database are not inputs. Step 5 matches all Airbnb room types to the all-dwelling tenancy aggregate, which is a different comparison.

## Room type

The primary comparison uses Airbnb room type `Entire home/apt` only. Private room, Hotel room and Shared room are summarised separately at city level, including 2026Q3. Those three room types are not joined to tenancy Room or to any other tenancy category, and they are not pooled into the entire-home median.

## Tenancy category

The tenancy side keeps rows with dwelling type `House` and bedroom category `ALL`. The published median weekly rent and the active bond count are both retained.

Dwelling type `ALL` is an aggregate of the specific dwelling types. Where House is unpublished, that aggregate is left unused. House is not combined with Apartment or Flat. No suppression threshold is applied: the project files do not contain an official rule, and a published cell is kept as published.

Three SA2-quarters have a House rent and no all-dwelling aggregate. The House figures are kept:

- Upper Riccarton (322000), 2026Q2: 186 active bonds and a median weekly rent of $515. Only two entire homes have a price, so the quarter is not an eligible comparison. The published House rent was $950 in 2025Q4 (204 bonds) and $770 in 2026Q1 (189 bonds). The analysis does not replace the published $515.
- Westmorland (330000), 2025Q4: 63 active bonds and a median weekly rent of $778. Nine entire homes have a price, so the quarter is eligible.
- Brookhaven-Ferrymead (331800), 2025Q4: 66 active bonds and a median weekly rent of $618. Two entire homes have a price, so the quarter stays in the primary file and is not eligible.

Christchurch Central (326600) has no House rent in 2025Q4 or 2026Q2, so those quarters are missing on the tenancy side. In 2026Q1 the House rent is $550 with 21 active bonds, and that House figure is the one used.

## Geography

The join key is the SA2 2018 code already stored on the listings and in the tenancy `Location Id`. An SA2 is included when that 2018 code appears under territorial authority `Christchurch City` in the concordance. SA2 363800, Oceanic Canterbury Region, is excluded. In this extract that removes 23 listing rows. SA2 names come from `SA22018_name`.

## Quarterly price calculation

For the SA2 comparison, each Airbnb listing is reduced to one price within a room type, SA2 and quarter:

1. Identify the listing's monthly observations in the quarter.
2. Take the median of its non-null monthly prices.
3. Take the SA2-quarter median of those listing-level medians.
4. Count the distinct listings that contributed a non-null price.

The grouping key is listing ID, room type, SA2 and quarter. A listing observed in two months of the same quarter therefore counts once in the SA2 median. A listing that falls in two SA2s during the quarter contributes to each of those SA2s. Null prices are left out of the median. They are not stored as zero and they are not imputed. A listing with only null prices in the quarter remains in the observed count and stays out of the priced count and the median.

The city room-type summary uses the same listing-level median, with the grouping key listing ID, room type and quarter. A listing seen in two SA2s is one city observation. Each room type keeps its own median.

Where a month contains more than one row for the same listing, room type and SA2, those rows are collapsed to one monthly price before the quarterly median. In the current Step 4 extract, listing ID and month already identify a single row.

## Eligibility

An SA2-quarter enters the comparison charts when all of the following are true:

- the quarter is 2025Q4, 2026Q1 or 2026Q2
- at least five distinct entire-home listings have a non-null quarterly price
- a House, all-bedroom median weekly rent is published
- the SA2 is in Christchurch City and is not 363800

Every other entire-home SA2-quarter remains in `Step7_primary_sa2_quarter.csv` with an exclusion reason. Missing House rent and an insufficient Airbnb sample are separate flags, and a quarter can have both. 2026Q3 is marked as an Airbnb-only quarter. A blank rent in 2026Q3 is not counted as a missing-House exclusion, because the tenancy series has no 2026Q3.

## Weekly-to-nightly conversion

For every SA2-quarter with a published House rent:

- House nightly equivalent = median weekly House rent / 7
- converted price difference = Airbnb median nightly asking price − House nightly equivalent

The primary file keeps the Airbnb nightly median and the weekly House rent beside those converted figures. If either price is missing, the nightly equivalent and the difference are missing too.

## Missing data and coverage

The primary file is one row per Christchurch entire-home SA2-quarter from 2025Q4 through 2026Q3, including rows that fail eligibility. Coverage is also written to:

- `output/csv/Step7_coverage_by_quarter.csv`
- `output/csv/Step7_price_month_coverage.csv`
- `output/csv/Step7_house_without_entire_home.csv`
- `output/image/Step7_coverage.png`

Nine published House SA2-quarters have no entire-home listing, so they have no Airbnb row to join. They are listed in the House coverage file rather than filled with a zero price: Islington and Wainoni and Bromley South in 2025Q4; Belfast East, Wainoni and Bromley South in 2026Q1; Belfast East, Rawhiti and Bromley South in 2026Q2.

## This run

Entire-home SA2-quarters in the three comparison quarters, before eligibility: 492. Eligible comparisons: 250.

| Quarter | Entire-home SA2-quarters | Eligible | Fewer than five priced | No House rent | Both exclusions |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025Q4 | 166 | 74 | 73 | 42 | 23 |
| 2026Q1 | 163 | 87 | 64 | 25 | 13 |
| 2026Q2 | 163 | 89 | 58 | 34 | 18 |
| 2026Q3 | 161 | 0 | — | — | — |

The "fewer than five" and "no House rent" columns overlap. Across 2025Q4–2026Q2, 195 SA2-quarters have fewer than five priced entire homes, and 101 have no published House rent. Fifty-four have both. The other 141 small samples have a published House rent, and the other 47 missing-House quarters have at least five priced entire homes.

2026Q3 has 161 Airbnb-only SA2-quarters: 99 with at least five priced entire homes, and 62 with fewer.

In every one of the 250 eligible SA2-quarters, the Airbnb nightly asking price is above the House nightly equivalent. The median converted difference is about $76 in 2025Q4, $174 in 2026Q1 and $157 in 2026Q2. The higher 2026Q1 level is calculated from March alone.

City-level medians of listing-level quarterly prices, with the number of priced listings:

| Room type | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 |
| --- | ---: | ---: | ---: | ---: |
| Entire home/apt | $174.50 (2,368) | $260.00 (2,424) | $236.00 (2,682) | $249.00 (2,594) |
| Private room | $83.00 (613) | $115.00 (601) | $109.00 (699) | $110.50 (673) |
| Hotel room | $255.50 (30) | $299.00 (28) | $220.00 (23) | $249.00 (23) |
| Shared room | $50.00 (4) | $57.50 (4) | $57.50 (4) | $57.50 (4) |

## Limitations

The two prices are offers in different markets. Dividing a weekly bond rent by seven does not turn it into a short-stay asking price. The comparison does not account for occupancy, fees, cleaning charges, minimum stays, or how many nights a listing is available.

2025Q4 does not include December, and 2026Q1 does not include January or February, because those source files have no prices. 2026Q3 does not include September, and it has no tenancy comparison. Shared-room medians describe four listings. Hotel-room medians describe 23 to 30 listings.

The Christchurch boundary is the territorial authority on the 2023 concordance, applied to SA2 2018 codes. The Airbnb field `neighbourhood_group` is a different boundary; the 23 excluded rows are the oceanic SA2 that sits outside the territorial authority.

## Outputs

- `output/csv/Step7_primary_sa2_quarter.csv` — one row per entire-home SA2-quarter, with prices, sample size, eligibility and exclusion reason
- `output/csv/Step7_room_type_city_quarter.csv` — city medians by room type and quarter
- `output/csv/Step7_coverage_by_quarter.csv` — exclusion counts
- `output/csv/Step7_price_month_coverage.csv` — priced and unpriced months
- `output/csv/Step7_house_without_entire_home.csv` — published House rents with no entire-home listing
- `output/csv/Step7_validation_counts.csv` — machine-readable counts from this run
- `output/image/Step7_quarterly_price_comparison.png` — eligible SA2 price distributions
- `output/image/Step7_sa2_converted_difference_2025Q4.png`, `2026Q1` and `2026Q2` — eligible SA2 differences and sample sizes
- `output/image/Step7_room_type_city_quarter.png` — four room types, kept separate
- `output/image/Step7_coverage.png` — price availability and exclusion classes

`output/image/airbnb_vs_rental_price.png` is the earlier chart of listing counts and bond counts. It is not a result of this comparison.
