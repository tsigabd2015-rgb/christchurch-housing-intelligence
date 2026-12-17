"""
Step 7. Airbnb entire-home asking prices and long-term House rents.

Primary comparison: Airbnb "Entire home/apt" against tenancy dwelling type
"House" and bedroom category "ALL". Geography is SA2 2018, restricted to
Christchurch City, excluding SA2 363800. Comparison quarters are 2025Q4,
2026Q1 and 2026Q2. A comparison is eligible when the SA2-quarter has at
least five priced entire-home listings and a published House rent.

The converted difference is weekly House rent divided by seven, subtracted
from the Airbnb nightly asking-price median. It is a unit conversion for
description. It is not Airbnb profit and it is not an investment return.

Other Airbnb room types are summarised separately at city level, including
2026Q3. They are not joined to a tenancy category.

This script reads existing inputs and writes Step 7 outputs. It does not
change Steps 1–6, source files, SA2 assignments, or the SQLite database.
"""

import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LISTINGS_PATH = ROOT / "output" / "csv" / "Step4_listings_with_SA2.csv"
TENANCY_PATH = ROOT / "data" / "tenancy_data" / "Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv"
GEOGRAPHY_PATH = ROOT / "data" / "stat_area_data" / "geographic-areas-table-2023.csv"

OUTPUT_CSV = ROOT / "output" / "csv"
OUTPUT_IMAGE = ROOT / "output" / "image"

PRIMARY_ROOM_TYPE = "Entire home/apt"
ROOM_TYPE_ORDER = (
    "Entire home/apt",
    "Private room",
    "Hotel room",
    "Shared room",
)
COMPARISON_QUARTERS = ("2025Q4", "2026Q1", "2026Q2")
QUARTER_ORDER = ("2025Q4", "2026Q1", "2026Q2", "2026Q3")
EXCLUDED_SA2 = "363800"
MIN_PRICED_LISTINGS = 5
CHRISTCHURCH_TA = "Christchurch City"

# Published House rows that have no all-dwelling aggregate. Retained as published.
HOUSE_ONLY_RECORDS = {
    ("322000", "2026Q2"): (186, 515),
    ("330000", "2025Q4"): (63, 778),
    ("331800", "2025Q4"): (66, 618),
}
# Christchurch Central has an all-dwelling rent in these quarters and no House rent.
CENTRAL_SA2 = "326600"
CENTRAL_QUARTERS_WITHOUT_HOUSE = ("2025Q4", "2026Q2")
CENTRAL_2026Q1_HOUSE = (21, 550)
BLANK_PRICE_MONTHS = ("December-2025", "January-2026", "February-2026")

AIRBNB_COLOR = "#1f4e79"
HOUSE_COLOR = "#d17a22"
HIGHER_COLOR = "#b85c38"
LOWER_COLOR = "#2a6f6f"
PARTIAL_QUARTER_WARNING = (
    "Important: 2025Q4 and 2026Q1 are partial price periods because December 2025, "
    "January 2026 and February 2026 have no published Airbnb prices.\n"
    "2025Q4 prices represent October–November 2025 only.  "
    "2026Q1 prices represent March 2026 only.  "
    "2026Q2 prices represent April–June 2026."
)
QUARTER_PRICE_PERIOD = {
    "2025Q4": "2025Q4 prices represent October–November 2025 only.",
    "2026Q1": "2026Q1 prices represent March 2026 only.",
    "2026Q2": "2026Q2 prices represent April–June 2026.",
}
COVERAGE_CATEGORY_DEFINITION = (
    "Mutually exclusive categories. They sum to entire_home_sa2_quarters. "
    "2025Q4–2026Q2 use eligible, insufficient_airbnb_sample_only, missing_house_rent_only, "
    "and both_insufficient_sample_and_missing_house_rent. "
    "2026Q3 uses airbnb_only_at_least_5_priced and airbnb_only_fewer_than_5_priced only."
)


def clean_code(values):
    """SA2 and location codes as text, without a trailing .0 from numeric parsing."""
    text = values.astype("string").str.strip()
    return text.str.replace(r"\.0$", "", regex=True)


def assign_year_quarter(month_year):
    """Map an 'October-2025' label to a quarter label such as '2025Q4'."""
    labels = month_year.astype("string").str.strip()
    parsed = pd.to_datetime(labels, format="%B-%Y", errors="coerce")
    bad = labels[parsed.isna() & labels.notna()]
    if len(bad):
        examples = ", ".join(sorted(bad.unique())[:8])
        raise ValueError(f"Unrecognised month labels: {examples}")
    return parsed.dt.to_period("Q").astype("string")


def weekly_to_nightly(weekly_rent):
    """Convert a weekly rent to a nightly equivalent. Missing stays missing."""
    return weekly_rent / 7


def converted_price_difference(airbnb_nightly, house_nightly):
    """Airbnb nightly asking price minus the House nightly equivalent."""
    return airbnb_nightly - house_nightly


def median_of_present(values):
    """Median of non-null values. An all-null group stays missing, not zero."""
    present = pd.to_numeric(pd.Series(values), errors="coerce").dropna()
    if present.empty:
        return float("nan")
    return float(present.median())


def prepare_listings(listings):
    """Keep the listing fields used in the price calculation and add the quarter."""
    required = ["id", "room_type", "sa2", "month_year", "price"]
    missing = [column for column in required if column not in listings.columns]
    if missing:
        raise ValueError(f"Listings are missing columns: {missing}")
    frame = listings.loc[:, required].copy()
    frame["id"] = frame["id"].astype("string")
    frame["room_type"] = frame["room_type"].astype("string").str.strip()
    frame["sa2"] = clean_code(frame["sa2"])
    frame["month_year"] = frame["month_year"].astype("string").str.strip()
    frame["price"] = pd.to_numeric(frame["price"], errors="coerce")
    frame["year_quarter"] = assign_year_quarter(frame["month_year"])
    return frame


def listing_quarter_medians(listings):
    """One median per listing, room type, SA2 and quarter.

    Monthly rows are collapsed first, so a listing observed in two months of
    the same quarter contributes one price to the SA2 median. Null monthly
    prices are left out of that median. A listing whose prices are all null
    remains in the result with a missing median.
    """
    prepared = prepare_listings(listings)
    monthly = (
        prepared.groupby(
            ["id", "room_type", "sa2", "month_year", "year_quarter"],
            dropna=False,
        )["price"]
        .agg(median_of_present)
        .reset_index()
    )
    quarterly = (
        monthly.groupby(["id", "room_type", "sa2", "year_quarter"], dropna=False)["price"]
        .agg(median_of_present)
        .reset_index(name="listing_median_price")
    )
    return quarterly


def city_listing_quarter_medians(listings):
    """One median per listing, room type and quarter, across SA2s.

    A listing that falls in two SA2s during the quarter is one city observation.
    Room types stay in separate rows.
    """
    prepared = prepare_listings(listings)
    monthly = (
        prepared.groupby(
            ["id", "room_type", "month_year", "year_quarter"],
            dropna=False,
        )["price"]
        .agg(median_of_present)
        .reset_index()
    )
    quarterly = (
        monthly.groupby(["id", "room_type", "year_quarter"], dropna=False)["price"]
        .agg(median_of_present)
        .reset_index(name="listing_median_price")
    )
    return quarterly


def _priced_summary(listing_medians, keys):
    observed = (
        listing_medians.groupby(keys, dropna=False)
        .agg(observed_listings=("id", "nunique"))
        .reset_index()
    )
    priced = listing_medians[listing_medians["listing_median_price"].notna()]
    if priced.empty:
        observed["priced_listings"] = 0
        observed["airbnb_median_nightly"] = float("nan")
        return observed
    priced_summary = (
        priced.groupby(keys, dropna=False)
        .agg(
            priced_listings=("id", "nunique"),
            airbnb_median_nightly=("listing_median_price", "median"),
        )
        .reset_index()
    )
    summary = observed.merge(priced_summary, how="left", on=keys)
    summary["priced_listings"] = summary["priced_listings"].fillna(0).astype(int)
    summary["observed_listings"] = summary["observed_listings"].astype(int)
    return summary


def summarise_sa2_quarters(listing_medians):
    """SA2 median of listing-level quarterly medians, by room type."""
    return _priced_summary(listing_medians, ["sa2", "room_type", "year_quarter"])


def city_room_type_summary(listings):
    """City median of listing-level quarterly medians, by room type."""
    summary = _priced_summary(
        city_listing_quarter_medians(listings),
        ["room_type", "year_quarter"],
    )
    summary = summary.rename(columns={"airbnb_median_nightly": "median_nightly_asking_price"})
    return summary


def christchurch_sa2_lookup(geography):
    """One SA2 2018 code and name for each Christchurch City SA2, excluding 363800."""
    required = {"SA22018_code", "SA22018_name", "TA2023_name"}
    missing = required.difference(geography.columns)
    if missing:
        raise ValueError(f"Geography file is missing columns: {sorted(missing)}")
    city = geography.loc[
        geography["TA2023_name"].eq(CHRISTCHURCH_TA),
        ["SA22018_code", "SA22018_name"],
    ].copy()
    city["sa2"] = clean_code(city["SA22018_code"])
    city["sa2_name"] = city["SA22018_name"].astype("string").str.strip()
    city = city.loc[city["sa2"].notna() & city["sa2"].ne(EXCLUDED_SA2)]
    name_count = city.groupby("sa2")["sa2_name"].nunique(dropna=False)
    if name_count.gt(1).any():
        conflicts = ", ".join(name_count[name_count.gt(1)].index.astype(str)[:8])
        raise ValueError(f"Christchurch SA2 codes have more than one 2018 name: {conflicts}")
    return city.loc[:, ["sa2", "sa2_name"]].drop_duplicates("sa2").reset_index(drop=True)


def filter_house_all_beds(tenancy):
    """Keep published House, all-bedroom rows.

    Dwelling type ALL is the aggregate of the other dwelling types. It is not
    a substitute when a House row is absent. Apartment, Flat, Room and other
    bed counts are not combined with House.
    """
    required = {
        "TimeFrame",
        "Location Id",
        "Dwelling Type",
        "Number Of Beds",
        "Active Bonds",
        "Median Rent",
    }
    missing = required.difference(tenancy.columns)
    if missing:
        raise ValueError(f"Tenancy file is missing columns: {sorted(missing)}")
    location = clean_code(tenancy["Location Id"])
    dwelling = tenancy["Dwelling Type"].astype("string").str.strip()
    beds = tenancy["Number Of Beds"].astype("string").str.strip()
    keep = (
        dwelling.eq("House")
        & beds.eq("ALL")
        & location.notna()
        & ~location.isin(["-99", "", "<NA>", "nan", "None"])
    )
    selected = tenancy.loc[keep].copy()
    selected["sa2"] = location.loc[keep].to_numpy()
    selected["sa2"] = clean_code(selected["sa2"])
    selected["year_quarter"] = pd.to_datetime(selected["TimeFrame"]).dt.to_period("Q").astype("string")
    selected["active_house_bonds"] = pd.to_numeric(selected["Active Bonds"], errors="coerce")
    selected["median_weekly_house_rent"] = pd.to_numeric(selected["Median Rent"], errors="coerce")
    selected = selected.loc[
        :,
        ["sa2", "year_quarter", "active_house_bonds", "median_weekly_house_rent"],
    ]
    if selected.duplicated(["sa2", "year_quarter"]).any():
        raise ValueError("House all-bed tenancy has more than one row for an SA2-quarter.")
    return selected.reset_index(drop=True)


def _exclusion_reason(frame):
    first = frame["airbnb_only_quarter"].map(
        {True: "airbnb_only_no_tenancy_quarter", False: ""}
    )
    second = frame["insufficient_airbnb_sample"].map(
        {True: "insufficient_airbnb_sample", False: ""}
    )
    third = frame["missing_house_rent"].map({True: "missing_house_rent", False: ""})
    stacked = pd.concat([first, second, third], axis=1)
    return stacked.apply(lambda row: "; ".join(part for part in row if part), axis=1)


def assign_eligibility(frame):
    """Mark eligible SA2-quarters and keep a reason for every exclusion."""
    out = frame.copy()
    out["insufficient_airbnb_sample"] = out["priced_entire_home_listings"].lt(MIN_PRICED_LISTINGS)
    out["airbnb_only_quarter"] = ~out["year_quarter"].isin(COMPARISON_QUARTERS)
    out["missing_house_rent"] = (
        ~out["airbnb_only_quarter"] & out["median_weekly_house_rent"].isna()
    )
    out["house_nightly_equivalent"] = weekly_to_nightly(out["median_weekly_house_rent"])
    out["converted_price_difference"] = converted_price_difference(
        out["airbnb_median_nightly_asking_price"],
        out["house_nightly_equivalent"],
    )
    out["exclusion_reason"] = _exclusion_reason(out)
    out["eligible"] = (
        ~out["airbnb_only_quarter"]
        & ~out["insufficient_airbnb_sample"]
        & ~out["missing_house_rent"]
        & out["airbnb_median_nightly_asking_price"].notna()
        & out["sa2"].astype("string").ne(EXCLUDED_SA2)
    )
    unexplained = ~out["eligible"] & out["exclusion_reason"].eq("")
    if unexplained.any():
        raise ValueError("An ineligible SA2-quarter has no exclusion reason.")
    if out.loc[out["eligible"], "exclusion_reason"].ne("").any():
        raise ValueError("An eligible SA2-quarter has an exclusion reason.")
    return out


def build_primary_comparison(sa2_summary, house_tenancy, sa2_lookup):
    """One row per entire-home SA2-quarter inside the Christchurch lookup.

    Ineligible rows are retained. SA2 363800 is removed even if it is present
    in the lookup. Missing House rent stays missing.
    """
    required = {
        "sa2",
        "room_type",
        "year_quarter",
        "observed_listings",
        "priced_listings",
        "airbnb_median_nightly",
    }
    missing = required.difference(sa2_summary.columns)
    if missing:
        raise ValueError(f"SA2 summary is missing columns: {sorted(missing)}")
    frame = sa2_summary.loc[sa2_summary["room_type"].eq(PRIMARY_ROOM_TYPE)].copy()
    frame["sa2"] = clean_code(frame["sa2"])
    frame = frame.loc[frame["sa2"].ne(EXCLUDED_SA2)]
    lookup = sa2_lookup.loc[:, ["sa2", "sa2_name"]].copy()
    lookup["sa2"] = clean_code(lookup["sa2"])
    lookup = lookup.loc[lookup["sa2"].ne(EXCLUDED_SA2)].drop_duplicates("sa2")
    frame = frame.merge(lookup, on="sa2", how="inner", validate="many_to_one")
    house = house_tenancy.loc[
        :,
        ["sa2", "year_quarter", "active_house_bonds", "median_weekly_house_rent"],
    ].copy()
    house["sa2"] = clean_code(house["sa2"])
    house = house.loc[house["sa2"].ne(EXCLUDED_SA2)]
    if house.duplicated(["sa2", "year_quarter"]).any():
        raise ValueError("House rents are not unique by SA2 and quarter.")
    frame = frame.merge(
        house,
        on=["sa2", "year_quarter"],
        how="left",
        validate="many_to_one",
    )
    frame = frame.rename(
        columns={
            "observed_listings": "observed_entire_home_listings",
            "priced_listings": "priced_entire_home_listings",
            "airbnb_median_nightly": "airbnb_median_nightly_asking_price",
        }
    )
    frame = assign_eligibility(frame)
    order = {quarter: index for index, quarter in enumerate(QUARTER_ORDER)}
    frame["_quarter_order"] = frame["year_quarter"].map(lambda quarter: order.get(quarter, 99))
    frame = frame.sort_values(["_quarter_order", "sa2"]).drop(columns="_quarter_order")
    columns = [
        "sa2",
        "sa2_name",
        "year_quarter",
        "observed_entire_home_listings",
        "priced_entire_home_listings",
        "airbnb_median_nightly_asking_price",
        "active_house_bonds",
        "median_weekly_house_rent",
        "house_nightly_equivalent",
        "converted_price_difference",
        "eligible",
        "exclusion_reason",
        "insufficient_airbnb_sample",
        "missing_house_rent",
        "airbnb_only_quarter",
    ]
    return frame.loc[:, columns].reset_index(drop=True)


def coverage_class(frame):
    """Mutually exclusive coverage class for each primary SA2-quarter."""
    labels = pd.Series("unclassified", index=frame.index, dtype="string")
    labels = labels.mask(frame["missing_house_rent"], "missing_house_rent_only")
    labels = labels.mask(frame["insufficient_airbnb_sample"], "insufficient_airbnb_sample_only")
    labels = labels.mask(
        frame["insufficient_airbnb_sample"] & frame["missing_house_rent"],
        "both_insufficient_sample_and_missing_house_rent",
    )
    labels = labels.mask(
        frame["airbnb_only_quarter"] & frame["insufficient_airbnb_sample"],
        "airbnb_only_fewer_than_5_priced",
    )
    labels = labels.mask(
        frame["airbnb_only_quarter"] & ~frame["insufficient_airbnb_sample"],
        "airbnb_only_at_least_5_priced",
    )
    labels = labels.mask(frame["eligible"], "eligible")
    if labels.eq("unclassified").any():
        raise ValueError("A primary row has no coverage class.")
    return labels


def month_price_coverage(listings, scope):
    """Count priced and unpriced listing rows by month."""
    prepared = prepare_listings(listings)
    prepared["month_date"] = pd.to_datetime(prepared["month_year"], format="%B-%Y")
    rows = []
    for (month_date, month_year, year_quarter), group in prepared.groupby(
        ["month_date", "month_year", "year_quarter"],
        sort=True,
    ):
        priced = group["price"].notna()
        rows.append(
            {
                "scope": scope,
                "month_year": month_year,
                "year_quarter": year_quarter,
                "listing_rows": int(len(group)),
                "priced_rows": int(priced.sum()),
                "distinct_listings": int(group["id"].nunique()),
                "distinct_priced_listings": int(group.loc[priced, "id"].nunique()),
            }
        )
    coverage = pd.DataFrame(rows)
    if coverage.empty:
        return coverage
    coverage["_month_date"] = pd.to_datetime(coverage["month_year"], format="%B-%Y")
    coverage = coverage.sort_values("_month_date").drop(columns="_month_date")
    return coverage.reset_index(drop=True)


def priced_months_by_room(listings):
    """Months in which each room type has at least one non-null price."""
    prepared = prepare_listings(listings)
    prepared["month_date"] = pd.to_datetime(prepared["month_year"], format="%B-%Y")
    rows = []
    for (room_type, year_quarter), group in prepared.groupby(["room_type", "year_quarter"]):
        priced_months = []
        for month_date, month_group in group.groupby("month_date"):
            if month_group["price"].notna().any():
                priced_months.append(month_date.strftime("%B %Y"))
        rows.append(
            {
                "room_type": room_type,
                "year_quarter": year_quarter,
                "months_with_a_price": ", ".join(priced_months) if priced_months else "none",
            }
        )
    return pd.DataFrame(rows)


def house_without_entire_home(house_tenancy, sa2_lookup, primary):
    """Published Christchurch House rents with no entire-home listing that quarter."""
    house = house_tenancy.copy()
    house["sa2"] = clean_code(house["sa2"])
    lookup = sa2_lookup.loc[:, ["sa2", "sa2_name"]].copy()
    lookup["sa2"] = clean_code(lookup["sa2"])
    city_house = house.merge(lookup, on="sa2", how="inner", validate="many_to_one")
    city_house = city_house.loc[city_house["year_quarter"].isin(COMPARISON_QUARTERS)]
    attached = city_house.merge(
        primary.loc[:, ["sa2", "year_quarter"]],
        on=["sa2", "year_quarter"],
        how="left",
        indicator=True,
    )
    missing = attached.loc[attached["_merge"].eq("left_only")].drop(columns="_merge")
    missing["coverage_note"] = "published_house_rent_without_entire_home_listing"
    return missing.sort_values(["year_quarter", "sa2"]).reset_index(drop=True)


def coverage_by_quarter(primary):
    """Mutually exclusive coverage counts for each quarter.

    Comparison quarters use the four tenancy-comparison categories. 2026Q3 uses
    only the two Airbnb-only categories. The categories sum to the number of
    entire-home SA2-quarters in that quarter.
    """
    rows = []
    quarters = list(QUARTER_ORDER)
    extra = sorted(set(primary["year_quarter"]) - set(quarters))
    for quarter in quarters + extra:
        group = primary.loc[primary["year_quarter"].eq(quarter)]
        comparison = quarter in COMPARISON_QUARTERS
        eligible = int(group["eligible"].sum()) if comparison else 0
        insufficient_only = int(
            (
                group["insufficient_airbnb_sample"]
                & ~group["missing_house_rent"]
                & ~group["airbnb_only_quarter"]
            ).sum()
        )
        missing_only = int(
            (~group["insufficient_airbnb_sample"] & group["missing_house_rent"]).sum()
        )
        both = int(
            (group["insufficient_airbnb_sample"] & group["missing_house_rent"]).sum()
        )
        airbnb_only_at_least_5 = int(
            (group["airbnb_only_quarter"] & ~group["insufficient_airbnb_sample"]).sum()
        )
        airbnb_only_fewer_than_5 = int(
            (group["airbnb_only_quarter"] & group["insufficient_airbnb_sample"]).sum()
        )
        rows.append(
            {
                "year_quarter": quarter,
                "entire_home_sa2_quarters": int(len(group)),
                "eligible": eligible,
                "insufficient_airbnb_sample_only": insufficient_only,
                "missing_house_rent_only": missing_only,
                "both_insufficient_sample_and_missing_house_rent": both,
                "airbnb_only_at_least_5_priced": airbnb_only_at_least_5,
                "airbnb_only_fewer_than_5_priced": airbnb_only_fewer_than_5,
                "category_definition": COVERAGE_CATEGORY_DEFINITION,
            }
        )
    coverage = pd.DataFrame(rows)
    category_columns = [
        "eligible",
        "insufficient_airbnb_sample_only",
        "missing_house_rent_only",
        "both_insufficient_sample_and_missing_house_rent",
        "airbnb_only_at_least_5_priced",
        "airbnb_only_fewer_than_5_priced",
    ]
    category_sum = coverage.loc[:, category_columns].sum(axis=1)
    if not category_sum.eq(coverage["entire_home_sa2_quarters"]).all():
        raise AssertionError("Coverage categories do not sum to the SA2-quarter total.")
    return coverage


def load_listings(path):
    return pd.read_csv(
        path,
        dtype={
            "id": "string",
            "sa2": "string",
            "room_type": "string",
            "month_year": "string",
        },
        usecols=["id", "sa2", "room_type", "price", "month_year"],
    )


def load_tenancy(path):
    return pd.read_csv(
        path,
        dtype={
            "Location Id": "string",
            "Dwelling Type": "string",
            "Number Of Beds": "string",
        },
        usecols=[
            "TimeFrame",
            "Location Id",
            "Dwelling Type",
            "Number Of Beds",
            "Active Bonds",
            "Median Rent",
        ],
    )


def load_geography(path):
    return pd.read_csv(
        path,
        dtype={
            "SA22018_code": "string",
            "SA22018_name": "string",
            "TA2023_name": "string",
        },
        usecols=["SA22018_code", "SA22018_name", "TA2023_name"],
    )


def _whole_number(series):
    numeric = pd.to_numeric(series, errors="coerce")
    if numeric.dropna().empty or numeric.dropna().mod(1).eq(0).all():
        return numeric.round().astype("Int64")
    return numeric


def _assert_known_records(house, primary):
    for (sa2, quarter), (bonds, rent) in HOUSE_ONLY_RECORDS.items():
        match = house.loc[house["sa2"].eq(sa2) & house["year_quarter"].eq(quarter)]
        if len(match) != 1:
            raise AssertionError(f"House-only record {sa2} {quarter} was not retained once.")
        if int(match.iloc[0]["active_house_bonds"]) != bonds or int(match.iloc[0]["median_weekly_house_rent"]) != rent:
            raise AssertionError(f"House-only record {sa2} {quarter} does not match the published rent.")
        primary_match = primary.loc[primary["sa2"].eq(sa2) & primary["year_quarter"].eq(quarter)]
        if len(primary_match) == 1 and int(primary_match.iloc[0]["median_weekly_house_rent"]) != rent:
            raise AssertionError(f"Primary comparison changed the published House rent for {sa2} {quarter}.")
    for quarter in CENTRAL_QUARTERS_WITHOUT_HOUSE:
        match = primary.loc[primary["sa2"].eq(CENTRAL_SA2) & primary["year_quarter"].eq(quarter)]
        if len(match) != 1 or pd.notna(match.iloc[0]["median_weekly_house_rent"]):
            raise AssertionError(
                f"Christchurch Central {quarter} must keep a missing House rent rather than the all-dwelling rent."
            )
        if not bool(match.iloc[0]["missing_house_rent"]):
            raise AssertionError(f"Christchurch Central {quarter} was not flagged as missing House rent.")
    central_q1 = primary.loc[primary["sa2"].eq(CENTRAL_SA2) & primary["year_quarter"].eq("2026Q1")]
    bonds, rent = CENTRAL_2026Q1_HOUSE
    if len(central_q1) != 1:
        raise AssertionError("Christchurch Central 2026Q1 is missing from the primary comparison.")
    if int(central_q1.iloc[0]["median_weekly_house_rent"]) != rent:
        raise AssertionError("Christchurch Central 2026Q1 did not use the published House rent.")
    if int(central_q1.iloc[0]["active_house_bonds"]) != bonds:
        raise AssertionError("Christchurch Central 2026Q1 did not use the published House bond count.")


def validate_results(listings, house, primary, city):
    """Stop before writing if the approved rules are not met."""
    if listings["month_year"].eq("November-2026").any():
        raise AssertionError("Step 4 still contains November-2026 labels.")
    if set(primary["year_quarter"]).difference(QUARTER_ORDER):
        unexpected = sorted(set(primary["year_quarter"]).difference(QUARTER_ORDER))
        raise AssertionError(f"Unexpected quarters in the primary comparison: {unexpected}")
    if primary["sa2"].eq(EXCLUDED_SA2).any():
        raise AssertionError("SA2 363800 is in the primary comparison.")
    if primary["eligible"].any() and (~primary.loc[primary["eligible"], "year_quarter"].isin(COMPARISON_QUARTERS)).any():
        raise AssertionError("A quarter outside 2025Q4–2026Q2 was marked eligible.")
    eligible = primary.loc[primary["eligible"]]
    if eligible["priced_entire_home_listings"].lt(MIN_PRICED_LISTINGS).any():
        raise AssertionError("An eligible row has fewer than five priced entire-home listings.")
    if eligible["median_weekly_house_rent"].isna().any():
        raise AssertionError("An eligible row has no House rent.")
    if eligible["converted_price_difference"].isna().any():
        raise AssertionError("An eligible row has no converted difference.")
    rent_present = primary["median_weekly_house_rent"].notna()
    nightly = primary.loc[rent_present, "house_nightly_equivalent"]
    expected_nightly = primary.loc[rent_present, "median_weekly_house_rent"] / 7
    if not nightly.sub(expected_nightly).abs().lt(1e-9).all():
        raise AssertionError("House nightly equivalent is not the weekly rent divided by seven.")
    both_prices = rent_present & primary["airbnb_median_nightly_asking_price"].notna()
    difference = primary.loc[both_prices, "converted_price_difference"]
    expected_difference = (
        primary.loc[both_prices, "airbnb_median_nightly_asking_price"]
        - primary.loc[both_prices, "house_nightly_equivalent"]
    )
    if not difference.sub(expected_difference).abs().lt(1e-9).all():
        raise AssertionError("Converted difference does not equal the two nightly figures.")
    missing_rent = primary.loc[primary["missing_house_rent"]]
    if missing_rent["house_nightly_equivalent"].notna().any() or missing_rent["converted_price_difference"].notna().any():
        raise AssertionError("A missing House rent was treated as a number.")
    q3 = primary.loc[primary["year_quarter"].eq("2026Q3")]
    if q3["eligible"].any() or q3["missing_house_rent"].any():
        raise AssertionError("2026Q3 was used as a tenancy comparison quarter.")
    for month in BLANK_PRICE_MONTHS:
        priced = listings.loc[listings["month_year"].eq(month), "price"]
        if priced.notna().any():
            raise AssertionError(f"{month} has Airbnb prices; the coverage rule needs review.")
    _assert_known_records(house, primary)
    if set(city["room_type"]).difference(ROOM_TYPE_ORDER):
        extra = sorted(set(city["room_type"]).difference(ROOM_TYPE_ORDER))
        raise AssertionError(f"Unexpected Airbnb room types: {extra}")
    if city.duplicated(["room_type", "year_quarter"]).any():
        raise AssertionError("Room-type city summary is not unique.")


def _style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color="#e4e4e4", zorder=0)
    ax.set_axisbelow(True)


def _save(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120, bbox_inches="tight", facecolor="white")
    fig.clf()
    import matplotlib.pyplot as plt
    plt.close(fig)


def _pyplot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def plot_quarterly_comparison(primary, path):
    """Distributions of eligible SA2 prices for the three tenancy quarters."""
    plt = _pyplot()
    eligible = primary.loc[primary["eligible"]].copy()
    quarters = [quarter for quarter in COMPARISON_QUARTERS if quarter in set(eligible["year_quarter"])]
    fig, axes = plt.subplots(1, len(quarters), figsize=(12.5, 6.8), sharey=True)
    if len(quarters) == 1:
        axes = [axes]
    for ax, quarter in zip(axes, quarters):
        group = eligible.loc[eligible["year_quarter"].eq(quarter)]
        series = [
            group["airbnb_median_nightly_asking_price"].to_numpy(dtype=float),
            group["house_nightly_equivalent"].to_numpy(dtype=float),
        ]
        box = ax.boxplot(
            series,
            tick_labels=["Airbnb entire home\nnightly asking price", "House weekly rent\ndivided by 7"],
            showfliers=False,
            widths=0.55,
            patch_artist=True,
            medianprops={"color": "#222222", "linewidth": 1.4},
        )
        for patch, color in zip(box["boxes"], [AIRBNB_COLOR, HOUSE_COLOR]):
            patch.set_facecolor(color)
            patch.set_alpha(0.25)
            patch.set_edgecolor(color)
        rng = __import__("numpy").random.default_rng(7)
        for position, values, color in zip((1, 2), series, [AIRBNB_COLOR, HOUSE_COLOR]):
            jitter = rng.uniform(-0.08, 0.08, size=len(values))
            ax.scatter(
                position + jitter,
                values,
                s=18,
                color=color,
                alpha=0.75,
                zorder=3,
                linewidths=0,
            )
        note = (
            f"{len(group)} SA2s\n"
            f"{int(group['priced_entire_home_listings'].sum()):,} sum of SA2 samples\n"
            f"{int(group['active_house_bonds'].sum()):,} active House bonds"
        )
        ax.text(
            0.97,
            0.97,
            note,
            transform=ax.transAxes,
            ha="right",
            va="top",
            fontsize=8,
            bbox={"boxstyle": "round", "facecolor": "white", "edgecolor": "#d0d0d0"},
        )
        ax.set_title(quarter, fontsize=12)
        _style(ax)
        ax.grid(axis="y", color="#e4e4e4")
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Dollars per night")
    fig.suptitle(
        "Eligible Christchurch SA2s: Airbnb entire-home asking prices and House rent as a nightly equivalent",
        fontsize=12,
    )
    fig.text(
        0.5,
        0.905,
        PARTIAL_QUARTER_WARNING,
        ha="center",
        va="top",
        fontsize=8,
        color="#3d2e00",
        bbox={"boxstyle": "round", "facecolor": "#fff4d6", "edgecolor": "#b8860b", "pad": 0.35},
    )
    fig.text(
        0.5,
        0.012,
        "Each point is one SA2 with at least five priced entire-home listings and a published House rent. "
        "House values are weekly rent / 7. This is a unit conversion, not profit or an investment return.",
        ha="center",
        fontsize=8,
        color="#333333",
    )
    fig.tight_layout(rect=(0, 0.05, 1, 0.84))
    _save(fig, path)


def plot_sa2_differences(primary, output_dir):
    """One ranked bar chart per comparison quarter, eligible SA2s only."""
    plt = _pyplot()
    paths = []
    eligible = primary.loc[primary["eligible"]]
    for quarter in COMPARISON_QUARTERS:
        group = eligible.loc[eligible["year_quarter"].eq(quarter)].sort_values(
            "converted_price_difference",
            ascending=True,
        )
        if group.empty:
            continue
        fig_height = max(6, 0.28 * len(group) + 1.8)
        fig, ax = plt.subplots(figsize=(12, fig_height))
        colors = [
            HIGHER_COLOR if value >= 0 else LOWER_COLOR
            for value in group["converted_price_difference"]
        ]
        positions = range(len(group))
        ax.barh(list(positions), group["converted_price_difference"], color=colors, zorder=2)
        labels = [
            f"{name}   n={int(count)}"
            for name, count in zip(group["sa2_name"], group["priced_entire_home_listings"])
        ]
        ax.set_yticks(list(positions))
        ax.set_yticklabels(labels, fontsize=8)
        ax.axvline(0, color="#222222", linewidth=0.8)
        ax.set_xlabel(
            "Converted difference, $ per night  (Airbnb nightly asking price − House weekly rent / 7)"
        )
        ax.set_title(
            f"{quarter}: {len(group)} eligible Christchurch SA2s\n"
            "Entire home/apt against House, all bedrooms. Sample size is priced entire-home listings.\n"
            f"{QUARTER_PRICE_PERIOD[quarter]} December 2025, January 2026 and February 2026 have no Airbnb prices."
        )
        _style(ax)
        fig.text(
            0.5,
            0.045,
            "Positive means the Airbnb nightly asking price is above the House nightly equivalent. "
            "This is a descriptive unit conversion, not profit or an investment return. "
            "SA2s with fewer than five priced listings, or no published House rent, are not ranked.",
            ha="center",
            fontsize=8,
            color="#333333",
        )
        fig.text(
            0.5,
            0.008,
            PARTIAL_QUARTER_WARNING,
            ha="center",
            va="bottom",
            fontsize=8,
            color="#3d2e00",
            bbox={"boxstyle": "round", "facecolor": "#fff4d6", "edgecolor": "#b8860b", "pad": 0.3},
        )
        fig.tight_layout(rect=(0, 0.07, 1, 1))
        path = output_dir / f"Step7_sa2_converted_difference_{quarter}.png"
        _save(fig, path)
        paths.append(path)
    return paths


def plot_room_types(city, path):
    """Grouped bars for the four room types. They are not pooled into one median."""
    plt = _pyplot()
    import numpy as np

    quarters = [quarter for quarter in QUARTER_ORDER if quarter in set(city["year_quarter"])]
    rooms = [room for room in ROOM_TYPE_ORDER if room in set(city["room_type"])]
    extra = [room for room in city["room_type"].unique() if room not in rooms]
    rooms.extend(extra)
    fig, ax = plt.subplots(figsize=(12, 6.6))
    x = np.arange(len(quarters))
    width = 0.18
    colors = ["#1f4e79", "#5b8f6b", "#d17a22", "#7a5ea7"]
    for index, room in enumerate(rooms):
        offset = (index - (len(rooms) - 1) / 2) * width
        heights = []
        counts = []
        for quarter in quarters:
            match = city.loc[city["room_type"].eq(room) & city["year_quarter"].eq(quarter)]
            if match.empty or pd.isna(match.iloc[0]["median_nightly_asking_price"]):
                heights.append(0)
                counts.append(0)
            else:
                heights.append(float(match.iloc[0]["median_nightly_asking_price"]))
                counts.append(int(match.iloc[0]["priced_listings"]))
        bars = ax.bar(x + offset, heights, width=width, label=room, color=colors[index % len(colors)])
        for bar, count, height in zip(bars, counts, heights):
            if count == 0 or height == 0:
                continue
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 8,
                f"n={count}",
                ha="center",
                va="bottom",
                fontsize=6.5,
                rotation=90,
                clip_on=False,
            )
    ax.set_xticks(x)
    ax.set_xticklabels(quarters)
    ax.set_ylabel("Median nightly asking price, $")
    ax.set_ylim(0, max(city["median_nightly_asking_price"].dropna()) * 1.38)
    ax.set_title("Christchurch Airbnb room types, priced separately")
    ax.legend(frameon=False, ncol=2)
    _style(ax)
    ax.grid(axis="y", color="#e4e4e4")
    fig.text(
        0.5,
        0.01,
        "Each bar is the median of listing-level quarterly medians. Room types are not combined. "
        "2025Q4 uses October–November, 2026Q1 uses March, 2026Q2 uses April–June, and 2026Q3 uses July–August. "
        "There is no tenancy comparison in this chart.",
        ha="center",
        fontsize=8,
        color="#333333",
    )
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    _save(fig, path)


def plot_coverage(primary, month_coverage, path):
    """Show the price blackout and the reasons SA2-quarters are excluded."""
    plt = _pyplot()
    import numpy as np

    months = month_coverage.loc[month_coverage["scope"].eq("entire_home")].copy()
    months["month_date"] = pd.to_datetime(months["month_year"], format="%B-%Y")
    months = months.sort_values("month_date")
    classes = [
        ("eligible", "2025Q4–2026Q2: eligible", "#2a6f6f"),
        ("insufficient_airbnb_sample_only", "2025Q4–2026Q2: fewer than 5 priced, House rent published", "#d17a22"),
        ("missing_house_rent_only", "2025Q4–2026Q2: 5 or more priced, no House rent", "#1f4e79"),
        (
            "both_insufficient_sample_and_missing_house_rent",
            "2025Q4–2026Q2: fewer than 5 priced and no House rent",
            "#8d6a5a",
        ),
        ("airbnb_only_at_least_5_priced", "2026Q3 Airbnb only: 5 or more priced", "#5b8f6b"),
        ("airbnb_only_fewer_than_5_priced", "2026Q3 Airbnb only: fewer than 5 priced", "#a3b18a"),
    ]
    work = primary.copy()
    work["coverage_class"] = coverage_class(work)
    quarters = [quarter for quarter in QUARTER_ORDER if quarter in set(work["year_quarter"])]
    fig, axes = plt.subplots(2, 1, figsize=(12, 9.2))

    unpriced = months["listing_rows"] - months["priced_rows"]
    axes[0].bar(months["month_year"], months["priced_rows"], color=AIRBNB_COLOR, label="Rows with a price")
    axes[0].bar(
        months["month_year"],
        unpriced,
        bottom=months["priced_rows"],
        color="#c8c8c8",
        label="Rows with no price",
    )
    axes[0].set_ylabel("Entire-home listing rows")
    axes[0].set_title("Airbnb entire-home price availability by month")
    axes[0].tick_params(axis="x", rotation=40)
    axes[0].legend(frameon=False)
    _style(axes[0])
    axes[0].grid(axis="y", color="#e4e4e4")

    if "2026Q3" in quarters:
        airbnb_only_index = quarters.index("2026Q3")
        axes[1].axvspan(
            airbnb_only_index - 0.48,
            airbnb_only_index + 0.48,
            color="#e7f2e7",
            zorder=0,
        )
    bottom = np.zeros(len(quarters))
    for key, label, color in classes:
        heights = []
        for quarter in quarters:
            group = work.loc[work["year_quarter"].eq(quarter)]
            heights.append(int(group["coverage_class"].eq(key).sum()))
        bars = axes[1].bar(quarters, heights, bottom=bottom, color=color, label=label, zorder=2)
        if key.startswith("airbnb_only"):
            for bar in bars:
                bar.set_hatch("///")
                bar.set_edgecolor("#2f4f3a")
        bottom = bottom + np.array(heights)
    tick_labels = [
        f"{quarter}\nAirbnb only" if quarter == "2026Q3" else f"{quarter}\nTenancy comparison"
        for quarter in quarters
    ]
    axes[1].set_xticks(range(len(quarters)))
    axes[1].set_xticklabels(tick_labels)
    axes[1].set_ylabel("Entire-home SA2-quarters")
    axes[1].set_title(
        "Mutually exclusive categories. The green band is 2026Q3, which has no tenancy comparison."
    )
    _style(axes[1])
    axes[1].grid(axis="y", color="#e4e4e4")
    handles, labels = axes[1].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        ncol=2,
        frameon=False,
        fontsize=8,
        bbox_to_anchor=(0.5, 0.02),
    )
    fig.text(
        0.5,
        0.005,
        "December 2025, January 2026 and February 2026 have no Airbnb prices. "
        "Tenancy House rents are compared only for 2025Q4, 2026Q1 and 2026Q2. "
        "2026Q3 is Airbnb-only. Excluded groups stay in this figure.",
        ha="center",
        fontsize=8,
        color="#333333",
    )
    fig.tight_layout(rect=(0, 0.16, 1, 1))
    _save(fig, path)


def write_outputs(primary, city, coverage, months, house_gap, counts):
    OUTPUT_CSV.mkdir(parents=True, exist_ok=True)
    primary = primary.copy()
    primary["active_house_bonds"] = _whole_number(primary["active_house_bonds"])
    primary["median_weekly_house_rent"] = _whole_number(primary["median_weekly_house_rent"])
    primary.to_csv(OUTPUT_CSV / "Step7_primary_sa2_quarter.csv", index=False)
    city.to_csv(OUTPUT_CSV / "Step7_room_type_city_quarter.csv", index=False)
    coverage.to_csv(OUTPUT_CSV / "Step7_coverage_by_quarter.csv", index=False)
    months.to_csv(OUTPUT_CSV / "Step7_price_month_coverage.csv", index=False)
    house_gap.to_csv(OUTPUT_CSV / "Step7_house_without_entire_home.csv", index=False)
    counts.to_csv(OUTPUT_CSV / "Step7_validation_counts.csv", index=False)


def validation_table(primary, city, house_gap, excluded_rows):
    comparison = primary.loc[primary["year_quarter"].isin(COMPARISON_QUARTERS)]
    eligible = comparison.loc[comparison["eligible"]]
    rows = [
        ("comparison_sa2_quarters_before_eligibility", int(len(comparison))),
        ("eligible_sa2_quarters", int(len(eligible))),
        ("excluded_insufficient_airbnb_sample", int(comparison["insufficient_airbnb_sample"].sum())),
        ("excluded_missing_house_rent", int(comparison["missing_house_rent"].sum())),
        ("excluded_both_sample_and_house_rent", int((comparison["insufficient_airbnb_sample"] & comparison["missing_house_rent"]).sum())),
        ("airbnb_only_2026q3_sa2_quarters", int(primary["year_quarter"].eq("2026Q3").sum())),
        ("house_quarters_without_entire_home", int(len(house_gap))),
        ("listing_rows_outside_christchurch_or_363800", int(excluded_rows)),
    ]
    for quarter in COMPARISON_QUARTERS:
        rows.append((f"eligible_{quarter}", int(eligible["year_quarter"].eq(quarter).sum())))
    for _, city_row in city.sort_values(["room_type", "year_quarter"]).iterrows():
        key = f"city_{city_row['room_type']}_{city_row['year_quarter']}"
        median = city_row["median_nightly_asking_price"]
        median_text = "" if pd.isna(median) else f"{float(median):.2f}"
        rows.append((f"{key}_priced_listings", int(city_row["priced_listings"])))
        rows.append((f"{key}_median_nightly", median_text))
    return pd.DataFrame(rows, columns=["metric", "value"])


def print_validation(primary, city, counts):
    comparison = primary.loc[primary["year_quarter"].isin(COMPARISON_QUARTERS)]
    print("Primary SA2-quarters in 2025Q4–2026Q2, before eligibility:", len(comparison))
    print("Eligible SA2-quarters:", int(comparison["eligible"].sum()))
    for quarter in COMPARISON_QUARTERS:
        quarter_rows = comparison.loc[comparison["year_quarter"].eq(quarter)]
        print(
            f"  {quarter}: eligible {int(quarter_rows['eligible'].sum())} "
            f"of {len(quarter_rows)}"
        )
    print(
        "Excluded for fewer than five priced entire homes:",
        int(comparison["insufficient_airbnb_sample"].sum()),
    )
    print(
        "Excluded for missing House rent:",
        int(comparison["missing_house_rent"].sum()),
    )
    print(
        "Excluded for both:",
        int((comparison["insufficient_airbnb_sample"] & comparison["missing_house_rent"]).sum()),
    )
    print("Airbnb-only 2026Q3 SA2-quarters:", int(primary["year_quarter"].eq("2026Q3").sum()))
    print("City room-type medians:")
    show = city.sort_values(["year_quarter", "room_type"])
    for _, row in show.iterrows():
        median = row["median_nightly_asking_price"]
        median_text = "missing" if pd.isna(median) else f"{float(median):.2f}"
        print(
            f"  {row['year_quarter']} {row['room_type']}: "
            f"median ${median_text}, priced listings {int(row['priced_listings'])}, "
            f"observed {int(row['observed_listings'])}"
        )
    print("Validation metrics written:", len(counts))


def main():
    listings = load_listings(LISTINGS_PATH)
    if listings["month_year"].eq("November-2026").any():
        raise SystemExit("Step 4 contains November-2026 labels. Analysis stopped.")
    tenancy = load_tenancy(TENANCY_PATH)
    later_tenancy = pd.to_datetime(tenancy["TimeFrame"]) >= "2026-07-01"
    if later_tenancy.any():
        raise SystemExit(
            "Tenancy rows exist from 2026Q3 onward. The approved comparison stops at 2026Q2; "
            "resolve that before treating 2026Q3 as Airbnb-only."
        )
    geography = load_geography(GEOGRAPHY_PATH)
    lookup = christchurch_sa2_lookup(geography)
    house = filter_house_all_beds(tenancy)
    house = house.loc[house["year_quarter"].isin(COMPARISON_QUARTERS)].reset_index(drop=True)

    listings["sa2"] = clean_code(listings["sa2"])
    in_city = listings["sa2"].isin(set(lookup["sa2"]))
    excluded_rows = int((~in_city).sum())
    city_listings = listings.loc[in_city].copy()

    sa2_summary = summarise_sa2_quarters(listing_quarter_medians(city_listings))
    primary = build_primary_comparison(sa2_summary, house, lookup)
    city = city_room_type_summary(city_listings)
    city = city.merge(priced_months_by_room(city_listings), on=["room_type", "year_quarter"], how="left")
    validate_results(listings, house, primary, city)

    month_frames = [
        month_price_coverage(listings, "all_room_types_in_step4"),
        month_price_coverage(city_listings.loc[city_listings["room_type"].eq(PRIMARY_ROOM_TYPE)], "entire_home"),
    ]
    months = pd.concat(month_frames, ignore_index=True)
    house_gap = house_without_entire_home(house, lookup, primary)
    coverage = coverage_by_quarter(primary)
    counts = validation_table(primary, city, house_gap, excluded_rows)

    write_outputs(primary, city, coverage, months, house_gap, counts)
    plot_quarterly_comparison(primary, OUTPUT_IMAGE / "Step7_quarterly_price_comparison.png")
    plot_sa2_differences(primary, OUTPUT_IMAGE)
    plot_room_types(city, OUTPUT_IMAGE / "Step7_room_type_city_quarter.png")
    plot_coverage(primary, months, OUTPUT_IMAGE / "Step7_coverage.png")
    print_validation(primary, city, counts)
    print("Listing rows outside Christchurch City or in SA2 363800:", excluded_rows)
    print("Published House SA2-quarters with no entire-home listing:", len(house_gap))


if __name__ == "__main__":
    main()
