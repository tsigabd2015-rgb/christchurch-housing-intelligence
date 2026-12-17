"""Tests for the Step 7 entire-home and House-rent comparison."""

import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import Step7_airbnb_rental_analysis as analysis


def _listing(**kwargs):
    return kwargs


class Step7AnalysisTests(unittest.TestCase):
    def test_01_listing_level_quarterly_median(self):
        listings = pd.DataFrame(
            [
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=100),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="November-2025", price=100),
                _listing(id="b", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=400),
            ]
        )
        summary = analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings))
        self.assertEqual(len(summary), 1)
        self.assertEqual(int(summary.iloc[0]["priced_listings"]), 2)
        # Two months at 100 must count once. Pooling the monthly rows would give median(100, 100, 400) = 100.
        self.assertAlmostEqual(float(summary.iloc[0]["airbnb_median_nightly"]), 250.0)

    def test_02_null_prices_excluded_from_price_calculation(self):
        listings = pd.DataFrame(
            [
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=100),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="November-2025", price=None),
                _listing(id="b", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=None),
                _listing(id="b", room_type="Entire home/apt", sa2="100", month_year="November-2025", price=None),
            ]
        )
        listing_medians = analysis.listing_quarter_medians(listings)
        listing_a = listing_medians.loc[listing_medians["id"].eq("a"), "listing_median_price"].iloc[0]
        listing_b = listing_medians.loc[listing_medians["id"].eq("b"), "listing_median_price"].iloc[0]
        self.assertAlmostEqual(float(listing_a), 100.0)
        self.assertTrue(pd.isna(listing_b))
        summary = analysis.summarise_sa2_quarters(listing_medians)
        self.assertEqual(int(summary.iloc[0]["observed_listings"]), 2)
        self.assertEqual(int(summary.iloc[0]["priced_listings"]), 1)
        self.assertAlmostEqual(float(summary.iloc[0]["airbnb_median_nightly"]), 100.0)
        self.assertNotEqual(float(summary.iloc[0]["airbnb_median_nightly"]), 0.0)

    def test_03_distinct_listing_counts(self):
        listings = pd.DataFrame(
            [
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=100),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="November-2025", price=140),
                _listing(id="b", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=200),
                _listing(id="c", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=80),
                _listing(id="c", room_type="Entire home/apt", sa2="200", month_year="November-2025", price=80),
            ]
        )
        summary = analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings))
        sa2_100 = summary.loc[summary["sa2"].eq("100")].iloc[0]
        sa2_200 = summary.loc[summary["sa2"].eq("200")].iloc[0]
        self.assertEqual(int(sa2_100["priced_listings"]), 3)
        self.assertEqual(int(sa2_200["priced_listings"]), 1)
        self.assertAlmostEqual(float(sa2_100["airbnb_median_nightly"]), 120.0)
        city = analysis.city_room_type_summary(listings)
        self.assertEqual(len(city), 1)
        self.assertEqual(int(city.iloc[0]["priced_listings"]), 3)
        self.assertAlmostEqual(float(city.iloc[0]["median_nightly_asking_price"]), 120.0)

    def test_04_room_types_stay_separate(self):
        listings = pd.DataFrame(
            [
                _listing(id="home", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=500),
                _listing(id="room", room_type="Private room", sa2="100", month_year="October-2025", price=50),
            ]
        )
        summary = analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings))
        self.assertEqual(set(summary["room_type"]), {"Entire home/apt", "Private room"})
        entire = summary.loc[summary["room_type"].eq("Entire home/apt")].iloc[0]
        private = summary.loc[summary["room_type"].eq("Private room")].iloc[0]
        self.assertAlmostEqual(float(entire["airbnb_median_nightly"]), 500.0)
        self.assertAlmostEqual(float(private["airbnb_median_nightly"]), 50.0)
        city = analysis.city_room_type_summary(listings)
        self.assertEqual(len(city), 2)
        primary = analysis.build_primary_comparison(
            summary,
            pd.DataFrame(
                [
                    {
                        "sa2": "100",
                        "year_quarter": "2025Q4",
                        "active_house_bonds": 10,
                        "median_weekly_house_rent": 700,
                    }
                ]
            ),
            pd.DataFrame([{"sa2": "100", "sa2_name": "Example"}]),
        )
        self.assertEqual(len(primary), 1)
        self.assertAlmostEqual(float(primary.iloc[0]["airbnb_median_nightly_asking_price"]), 500.0)

    def test_05_house_all_bed_filter(self):
        tenancy = pd.DataFrame(
            [
                self._tenancy("1", "House", "ALL", 10, 700),
                self._tenancy("1", "ALL", "ALL", 12, 650),
                self._tenancy("1", "Apartment", "ALL", 2, 500),
                self._tenancy("1", "Flat", "ALL", 3, 450),
                self._tenancy("2", "House", "2", 4, 400),
                self._tenancy("-99", "House", "ALL", 9, 300),
                self._tenancy("3", "ALL", "ALL", 20, 999),
            ]
        )
        house = analysis.filter_house_all_beds(tenancy)
        self.assertEqual(len(house), 1)
        self.assertEqual(house.iloc[0]["sa2"], "1")
        self.assertEqual(house.iloc[0]["year_quarter"], "2025Q4")
        self.assertEqual(int(house.iloc[0]["active_house_bonds"]), 10)
        self.assertEqual(int(house.iloc[0]["median_weekly_house_rent"]), 700)

    def test_06_weekly_to_nightly_conversion(self):
        self.assertAlmostEqual(analysis.weekly_to_nightly(700), 100.0)
        self.assertAlmostEqual(float(analysis.weekly_to_nightly(580)), 580 / 7)
        self.assertNotEqual(float(analysis.weekly_to_nightly(580)), 580 // 7)
        rents = pd.Series([700, pd.NA], dtype="Float64")
        converted = analysis.weekly_to_nightly(rents)
        self.assertAlmostEqual(float(converted.iloc[0]), 100.0)
        self.assertTrue(pd.isna(converted.iloc[1]))

    def test_07_price_difference(self):
        self.assertAlmostEqual(analysis.converted_price_difference(150, 100), 50.0)
        airbnb = pd.Series([150.0, 80.0])
        house = pd.Series([100.0, pd.NA], dtype="Float64")
        difference = analysis.converted_price_difference(airbnb, house)
        self.assertAlmostEqual(float(difference.iloc[0]), 50.0)
        self.assertTrue(pd.isna(difference.iloc[1]))

    def test_08_five_listing_threshold(self):
        primary = self._primary_with_counts({ "100": 5, "200": 4 })
        eligible = primary.loc[primary["sa2"].eq("100")].iloc[0]
        ineligible = primary.loc[primary["sa2"].eq("200")].iloc[0]
        self.assertTrue(bool(eligible["eligible"]))
        self.assertEqual(eligible["exclusion_reason"], "")
        self.assertFalse(bool(ineligible["eligible"]))
        self.assertEqual(ineligible["exclusion_reason"], "insufficient_airbnb_sample")
        self.assertFalse(bool(ineligible["missing_house_rent"]))

    def test_09_missing_house_rent(self):
        listings = self._priced_listings("100", 6, price=140)
        lookup = pd.DataFrame([{"sa2": "100", "sa2_name": "No published rent"}])
        house = pd.DataFrame(columns=["sa2", "year_quarter", "active_house_bonds", "median_weekly_house_rent"])
        primary = analysis.build_primary_comparison(
            analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings)),
            house,
            lookup,
        )
        row = primary.iloc[0]
        self.assertFalse(bool(row["eligible"]))
        self.assertTrue(bool(row["missing_house_rent"]))
        self.assertEqual(row["exclusion_reason"], "missing_house_rent")
        self.assertTrue(pd.isna(row["median_weekly_house_rent"]))
        self.assertTrue(pd.isna(row["house_nightly_equivalent"]))
        self.assertTrue(pd.isna(row["converted_price_difference"]))

        zero_house = pd.DataFrame(
            [
                {
                    "sa2": "100",
                    "year_quarter": "2025Q4",
                    "active_house_bonds": 8,
                    "median_weekly_house_rent": 0,
                }
            ]
        )
        zero_primary = analysis.build_primary_comparison(
            analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings)),
            zero_house,
            lookup,
        )
        zero_row = zero_primary.iloc[0]
        self.assertEqual(float(zero_row["median_weekly_house_rent"]), 0.0)
        self.assertTrue(bool(zero_row["eligible"]))
        self.assertAlmostEqual(float(zero_row["converted_price_difference"]), 140.0)

    def test_10_excludes_sa2_363800(self):
        geography = pd.DataFrame(
            [
                {"SA22018_code": "100", "SA22018_name": "Example", "TA2023_name": "Christchurch City"},
                {
                    "SA22018_code": "363800",
                    "SA22018_name": "Oceanic Canterbury Region",
                    "TA2023_name": "Christchurch City",
                },
                {"SA22018_code": "999", "SA22018_name": "Elsewhere", "TA2023_name": "Somewhere Else"},
            ]
        )
        lookup = analysis.christchurch_sa2_lookup(geography)
        self.assertEqual(set(lookup["sa2"]), {"100"})
        listings = pd.concat(
            [
                self._priced_listings("100", 5, price=100),
                self._priced_listings("363800", 8, price=300),
            ],
            ignore_index=True,
        )
        house = pd.DataFrame(
            [
                {"sa2": "100", "year_quarter": "2025Q4", "active_house_bonds": 10, "median_weekly_house_rent": 700},
                {"sa2": "363800", "year_quarter": "2025Q4", "active_house_bonds": 4, "median_weekly_house_rent": 200},
            ]
        )
        passed_lookup = pd.DataFrame(
            [
                {"sa2": "100", "sa2_name": "Example"},
                {"sa2": "363800", "sa2_name": "Oceanic Canterbury Region"},
            ]
        )
        primary = analysis.build_primary_comparison(
            analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings)),
            house,
            passed_lookup,
        )
        self.assertNotIn("363800", set(primary["sa2"]))
        self.assertEqual(set(primary["sa2"]), {"100"})

    def test_11_quarter_coverage(self):
        self.assertEqual(
            analysis.assign_year_quarter(pd.Series(["November-2025"])).iloc[0],
            "2025Q4",
        )
        quarters = set(analysis.assign_year_quarter(pd.Series(["November-2025", "August-2026"])))
        self.assertNotIn("2026Q4", quarters)
        listings = pd.DataFrame(
            [
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="October-2025", price=100),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="November-2025", price=200),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="December-2025", price=None),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="January-2026", price=None),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="February-2026", price=None),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="March-2026", price=80),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="April-2026", price=90),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="May-2026", price=None),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="June-2026", price=110),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="July-2026", price=70),
                _listing(id="a", room_type="Entire home/apt", sa2="100", month_year="August-2026", price=90),
            ]
        )
        medians = analysis.listing_quarter_medians(listings).set_index("year_quarter")["listing_median_price"]
        self.assertAlmostEqual(float(medians["2025Q4"]), 150.0)
        self.assertAlmostEqual(float(medians["2026Q1"]), 80.0)
        self.assertAlmostEqual(float(medians["2026Q2"]), 100.0)
        self.assertAlmostEqual(float(medians["2026Q3"]), 80.0)
        self.assertNotIn("2026Q4", set(medians.index))

        q3_listings = self._priced_listings("100", 5, price=90, month_year="August-2026")
        primary = analysis.build_primary_comparison(
            analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(q3_listings)),
            pd.DataFrame(columns=["sa2", "year_quarter", "active_house_bonds", "median_weekly_house_rent"]),
            pd.DataFrame([{"sa2": "100", "sa2_name": "Example"}]),
        )
        row = primary.iloc[0]
        self.assertEqual(row["year_quarter"], "2026Q3")
        self.assertFalse(bool(row["eligible"]))
        self.assertTrue(bool(row["airbnb_only_quarter"]))
        self.assertFalse(bool(row["missing_house_rent"]))
        self.assertEqual(row["exclusion_reason"], "airbnb_only_no_tenancy_quarter")

    def test_12_no_tenancy_all_fallback(self):
        tenancy = pd.DataFrame(
            [
                self._tenancy("1", "House", "ALL", 10, 700),
                self._tenancy("2", "ALL", "ALL", 33, 508),
                self._tenancy("2", "Apartment", "ALL", 5, 480),
            ]
        )
        house = analysis.filter_house_all_beds(tenancy)
        self.assertEqual(set(house["sa2"]), {"1"})
        listings = pd.concat(
            [
                self._priced_listings("1", 5, price=120),
                self._priced_listings("2", 6, price=200),
            ],
            ignore_index=True,
        )
        primary = analysis.build_primary_comparison(
            analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings)),
            house,
            pd.DataFrame(
                [
                    {"sa2": "1", "sa2_name": "Has House"},
                    {"sa2": "2", "sa2_name": "All dwelling only"},
                ]
            ),
        )
        house_row = primary.loc[primary["sa2"].eq("1")].iloc[0]
        all_only = primary.loc[primary["sa2"].eq("2")].iloc[0]
        self.assertEqual(int(house_row["median_weekly_house_rent"]), 700)
        self.assertTrue(bool(house_row["eligible"]))
        self.assertTrue(pd.isna(all_only["median_weekly_house_rent"]))
        self.assertTrue(bool(all_only["missing_house_rent"]))
        self.assertFalse(bool(all_only["eligible"]))
        self.assertNotEqual(all_only["median_weekly_house_rent"], 508)

    def _tenancy(self, location, dwelling, beds, bonds, rent):
        return {
            "TimeFrame": "2025-10-01",
            "Location Id": location,
            "Dwelling Type": dwelling,
            "Number Of Beds": beds,
            "Active Bonds": bonds,
            "Median Rent": rent,
        }

    def _priced_listings(self, sa2, count, price, month_year="October-2025"):
        return pd.DataFrame(
            [
                _listing(
                    id=f"{sa2}-{index}",
                    room_type="Entire home/apt",
                    sa2=sa2,
                    month_year=month_year,
                    price=price,
                )
                for index in range(count)
            ]
        )

    def _primary_with_counts(self, counts):
        frames = [self._priced_listings(sa2, count, price=100 + index) for index, (sa2, count) in enumerate(counts.items())]
        listings = pd.concat(frames, ignore_index=True)
        house = pd.DataFrame(
            [
                {
                    "sa2": sa2,
                    "year_quarter": "2025Q4",
                    "active_house_bonds": 12,
                    "median_weekly_house_rent": 700,
                }
                for sa2 in counts
            ]
        )
        lookup = pd.DataFrame([{"sa2": sa2, "sa2_name": f"Area {sa2}"} for sa2 in counts])
        return analysis.build_primary_comparison(
            analysis.summarise_sa2_quarters(analysis.listing_quarter_medians(listings)),
            house,
            lookup,
        )


if __name__ == "__main__":
    unittest.main()
