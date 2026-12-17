# Short-term asking prices and long-term House rents in Christchurch, 2025Q4–2026Q2

## 1. Title

How entire-home Airbnb asking prices compare with the nightly equivalent of long-term House rents across Christchurch SA2 areas, October 2025 to June 2026.

## 2. Abstract

This study describes how nightly Airbnb asking prices for entire homes vary across Christchurch neighbourhoods, and how those prices compare with published median weekly House rents after a unit conversion. The comparison uses SA2 2018 areas inside the Christchurch City territorial authority, excluding SA2 363800. An area-quarter is eligible when it has at least five priced entire-home listings and a published House rent for all bedrooms. The Airbnb figure is the median of listing-level quarterly medians. The House figure is the published median weekly rent divided by seven. The difference between them is a descriptive conversion. It is not profit, yield, or evidence that short-term letting is more profitable.

The primary file contains 653 entire-home SA2-quarter records from 2025Q4 through 2026Q3. Of the 492 records in the three tenancy quarters, 250 are eligible: 74 in 2025Q4, 87 in 2026Q1, and 89 in 2026Q2. In every eligible comparison the entire-home nightly asking-price median is above the House nightly equivalent. The median difference across eligible areas is $76.36 in 2025Q4, $174.43 in 2026Q1, and $157.00 in 2026Q2. Those quarters are not equally complete. December 2025, January 2026, and February 2026 have no Airbnb prices, so 2025Q4 uses October and November only and 2026Q1 uses March only. 2026Q2 uses April, May, and June.

Across the 69 areas eligible in all three quarters, Beckenham has the lowest median difference and Malvern the highest. Sumner, with 51 to 56 priced entire homes, remains a large-sample high difference, rising from $170.86 to $269.00 and then $270.29. Heathcote Valley’s March difference of $408.57, from six listings, falls to $70.36 in 2026Q2. City-level medians, which are a different statistic, are $174.50, $260.00, $236.00, and $249.00 for entire homes. Private rooms are much lower. Hotel rooms are a small group. Shared rooms are four listings. 2026Q3 has 161 Airbnb-only area-quarters and no tenancy comparison.

## 3. Introduction

Christchurch has a stock of short-stay listings and a separate stock of long-term rental bonds. The two are often discussed as if a nightly advertised price and a weekly bond rent were the same kind of number. They are not. A listing price is what a host asks for a night. A tenancy median is the middle weekly rent among active bonds for a published dwelling category. Putting them on one scale requires a conversion, and the conversion does not make the contracts equivalent.

The research question is:

> How do short-term Airbnb asking prices for entire homes vary across Christchurch neighbourhoods compared with the nightly equivalent of long-term House rents, and how do these differences vary over time?

The study answers that question for entire homes and House rents, at SA2 2018 level, for the quarters in which both series can be observed. Other Airbnb room types are summarised separately and are not forced onto a tenancy category. The results are descriptive. They do not estimate the effect of short-term listings on long-term rents, and they do not measure host profit.

## 4. Research problem and context

A neighbourhood comparison fails if the two prices are pooled carelessly. Mixing private rooms with entire homes pulls the short-term median down. Using the all-dwelling tenancy aggregate when a House rent is missing treats an aggregate as a substitute. Treating a blank price as zero invents a cheap listing. Ranking an area with one or two priced listings presents a thin sample as a market.

The project files also show why the calendar is awkward. The listing extract runs from October 2025 to August 2026, but three months have no prices at all. The tenancy file’s latest quarter start is 1 April 2026, so there is no 2026Q3 bond comparison even though listings continue through August. Any statement about change over time has to carry those limits with it.

The study area is the Christchurch City territorial authority, identified from the 2023 geographic concordance on SA2 2018 codes. The Airbnb field for a broader “Christchurch City” neighbourhood group is a different boundary. SA2 363800, Oceanic Canterbury Region, falls outside the territorial authority and is excluded. In this extract that removes 23 listing rows.

## 5. Research aim and objectives

The aim is to describe, for Christchurch, the area-level gap between entire-home nightly asking prices and the nightly equivalent of published House rents, and to show how data coverage limits that description.

The objectives are:

1. Measure entire-home asking prices by SA2 and quarter without counting a listing once for every month it appears.
2. Attach the published House, all-bedroom median weekly rent and active bond count, and convert the rent to a nightly equivalent.
3. Restrict ranked comparisons to area-quarters with at least five priced entire homes and a published House rent.
4. Describe private-room, hotel-room, and shared-room asking prices separately at city level.
5. Show which area-quarters are left out, and why, including the months with no prices and the quarter with no tenancy data.

## 6. Research questions

The central question is supported by five questions.

1. How do Airbnb entire-home asking prices vary across Christchurch SA2 areas?
2. How do these asking prices compare with the nightly equivalent of median weekly House rents?
3. Which neighbourhoods have the largest and smallest descriptive price differences?
4. How do private-room, hotel-room, and shared-room asking prices differ from entire-home prices?
5. How do missing data, listing coverage, and tenancy availability affect the reliability of these comparisons?

## 7. Literature review

The sources below were checked against the publisher page, the official PDF, or the council document. They frame the Christchurch comparison. They are not inputs to the counts in section 11.

### 7.1 Short-term rental platforms and housing markets

Two peer-reviewed designs outside New Zealand estimate whether growth in Airbnb listings changes housing rents and prices. They answer a supply question. They do not compare a nightly asking price with a weekly bond rent.

Barron et al. (2021) use an instrumental-variables strategy on United States zip codes. At the median owner-occupancy rate, they estimate that a 1% increase in Airbnb listings is associated with a 0.018% increase in rents and a 0.026% increase in house prices. Applied to median listing growth, that accounts for about one-fifth of actual rent growth and about one-seventh of actual price growth in their data, or roughly US$9 a month in rent and US$1,800 in price for the median zip code. They also report that total housing supply does not change, while short-term listings rise and long-term rental supply falls. The mechanism they test is reallocation by non-owner-occupiers.

Garcia-López et al. (2020) study Barcelona neighbourhoods with fixed effects, an instrumental-variables design, and event studies. For a neighbourhood with average Airbnb activity they estimate rent increases of 1.9%, transaction-price increases of 4.6%, and posted-price increases of 3.7%. In the top decile of Airbnb activity the rent estimate is 7%, and the price estimates are 17% (transactions) and 14% (posted prices). They also report that these rent effects do not account for the bulk of Barcelona’s citywide rent increase over 2012–2016. Their posted prices are housing-market asking prices, not Airbnb nightly prices.

The two papers agree that listing growth can coincide with higher rents and prices, and that the association is stronger where homes are more easily shifted into short stays. They disagree on scale. The United States zip-code elasticities are small. The Barcelona neighbourhood estimates are larger in tourist areas and still leave most of the city’s rent growth to other causes. Both depend on designs, instruments, and housing measures that this Christchurch file does not contain. A positive gap between an Airbnb asking price and a bond rent is not an estimate of either elasticity.

### 7.2 Airbnb growth and New Zealand housing

New Zealand evidence covers an earlier period and a coarser geography than this study.

Fyfe et al. (2023) combine AirDNA listing data for the financial years 2016/2017 to 2020/2021 with Tenancy Services bond data for 66 territorial authorities. Listings grew through 2019/2020, then dipped in 2020/2021. The share recorded as entire properties rose from 50% to 63%, and the private-room share fell from 48% to 35%. Occupancy of short-term lets rose from 21% to 36% before the pandemic. Among entire properties available more than 300 days a year, the share associated with a host of one property fell from 76% to 53%, and the share associated with a host of more than ten properties rose from 4% to 20%. The authors read that shift as commercialisation. Concentrations of homes listed for more than 300 days were stronger in Auckland’s centre and islands, and in tourist towns such as Queenstown and Wanaka, than in Christchurch or Dunedin.

On the rental-market question, the same paper finds no statistically significant regional correlation between increases in short-term lets and either the availability of long-term lets (pre-pandemic *r* = .08, *p* = .53) or mean long-term rent (*r* = .21, *p* = .11). The authors treat the null as a possible consequence of using whole territorial authorities, and they say the Tenancy Services release limited a finer cut. During the first pandemic year, entire-home listings available more than 300 days fell sharply while active bonds grew modestly. They describe a temporary switch of properties between the two markets as plausible. They do not demonstrate it property by property.

Campbell et al. (2019) map a November 2018 scrape of 33,369 listings to 2013 census area units. They report mild positive clustering (Moran’s *I* = 0.33, *p* ≤ .05). The highest counts are Wanaka (752 listings) and Queenstown Hill (722, or 204 listings per 1,000 residents). Auckland and Coromandel units also rank highly. Christchurch does not appear in their top ten. They warn that coordinates are jittered and that the scrape may undercount listings by as much as 20%. The paper is a distribution snapshot. It does not measure rents or asking prices.

A later policy record concerns Queenstown Lakes, not Christchurch. The Queenstown Lakes District Council (QLDC, 2025) update on the Joint Housing Action Plan summarises an Infometrics report, commissioned by Airbnb, and a Market Economics peer review commissioned by the council. As the council states it, Infometrics attributed about $11 of the 2018–2023 change in average Queenstown Lakes rent to short-term letting, against about $101 from population growth, and pointed to a high share of unoccupied homes (28% on census night in 2018, 30% in 2006) as a reason dwellings may not move easily between short stays, long-term rental, and owner-occupation. Market Economics, in the council’s account, judged the analysis broadly robust and the variables appropriate, noted that the listing data are AirDNA rather than Airbnb’s own records, and stated that the work establishes correlation rather than causation. The council records the further warning that the study cannot say short-term letting caused the rent increase, or that restricting short-term letting would change rents by any particular amount. This report treats that document as a policy summary of commissioned research. The $11 and $101 figures are the council’s report of Infometrics. They were not re-estimated here, and they are not Christchurch results.

Read together, the New Zealand sources agree that short-term listings grew and that they cluster in tourism places. They do not agree on a rental-price effect, because Fyfe et al. (2023) do not find a significant regional correlation, while the Queenstown analysis summarised by QLDC (2025) reports a small association that its peer review refuses to call a cause. Neither source measures entire-home asking prices against House rents inside Christchurch SA2 areas in 2025–2026.

### 7.3 Spatial variation in short-term accommodation prices

Location enters the price literature at two scales.

Between places, Campbell et al. (2019) and Fyfe et al. (2023) show that New Zealand listings are uneven and weighted toward tourist settlements. That pattern motivates a local study. It does not predict which Christchurch SA2 will have a high or low asking price.

Within one city, Deboosere et al. (2019) fit multilevel hedonic models to New York apartment listings that had generated revenue in at least two months and had at least one review, from August 2014 to September 2016. In the price model, census tracts account for 11.7% of variation and listings for 79.8%. In the revenue model, census tracts account for 1.4% and listings for 32.1%. Transit access to jobs is their strongest location factor for both outcomes. Entire homes command a 51.2% higher nightly price and 51.2% more monthly revenue than private rooms. Shared rooms are priced 36.7% below private rooms and generate 42.4% less monthly revenue.

Those New York percentages are model results for a filtered, revenue-generating stock. They are not Christchurch medians. They do support two choices in this study. First, room types are different products: an entire-home price answers a different question from a private-room, hotel-room, or shared-room price (research question 4). Second, neighbourhood differences in nightly price can be large even after listing characteristics are considered (research question 1). Deboosere et al. also show that neighbourhoods explain more of the price than of the revenue. A map of asking-price gaps is therefore a weaker guide to host revenue than it is a description of advertised prices.

### 7.4 Asking prices, realised prices, and rental measures

A nightly figure on a platform can be an asking price, an average paid price, or revenue after occupancy. The sources that separate those concepts find that they move differently.

Deboosere et al. (2019) estimate nightly price and monthly revenue as separate outcomes. In their New York model, December prices are higher than April prices, while December revenue is lower. Hosts with ten or more listings, instant booking, and more reviews are associated with lower nightly prices and higher monthly revenue. The authors’ reading is that commercial operators price to fill nights. Average nightly price in the estimation sample is US$153.16 and average monthly revenue is US$2,287.19, on listings AirDNA treated as having been reserved. A high asking price, and a high gap against a local rent, can therefore sit beside ordinary or low revenue once empty nights are counted.

Fyfe et al. (2023) take one step toward income. They multiply monthly occupancy by the listed rent, including the cleaning fee and excluding the platform service fee, and compare that with mean and median long-term rental costs from bond data. In 318 of 332 region-years, long-term rental income is higher. Hosts may still prefer short stays because of flexibility and capital gain. The comparison that produces that result is an occupancy-adjusted income comparison. It is not a nightly asking price minus weekly rent divided by seven. This Christchurch study does not observe occupancy, fees, or income, so it cannot repeat the Fyfe calculation and does not claim the opposite.

Garcia-López et al. (2020) keep transaction prices and posted prices apart even inside the Barcelona sales market. The two series move in the same direction in their estimates and still differ in size. That is a reminder from a different market: an advertised price and a completed price are different measurements.

The long-term side of this study is a bond rent, described in section 7.5. Dividing the published weekly House median by seven changes the unit. It does not change the contract. A bond rent is a weekly amount lodged for a tenancy. An Airbnb price in this file is a nightly asking price for a furnished short stay, with no record of whether the night was sold. Deboosere et al. (2019) and Fyfe et al. (2023) both show that occupancy and fees stand between a listed night and host income. Research question 2 is therefore a unit comparison of two published prices. The converted difference is not profit, yield, or investment return.

### 7.5 Rental bond data and methodological considerations

The House series comes from the Tenancy Services bond release. The publisher’s current description (Ministry of Business, Innovation and Employment [MBIE], 2026) sets the limits of what that release can mean.

The files cover private-sector landlords and record new bonds lodged with Tenancy Services, listed by tenancy start date. The rent, dwelling type, bedroom count, and landlord type are the values supplied when the bond is lodged. That is a lodged tenancy rent. It is not an advertised asking rent from a listings site, and it does not include homes for which no bond was lodged. MBIE (2026) distinguishes this database from its market-rent tool, which is a shorter window over the same lodgement information.

Geography on the current publisher page is the SA2-2019 classification. Privacy rules are fixed random rounding to base 3, and suppression where a selection has fewer than five bonds. Timing rules also bind. Files omit the latest month. Landlords have 23 working days to lodge a bond digitally, and processing may take a further 10 to 15 working days, so the newest month can change when the next file is released. MBIE (2026) also warns that bonds recorded as one-bedroom may misstate the bedroom count, and that one-bedroom rents should be read with caution. The page notes that weekly rents cluster on round numbers, so medians can sit still and then jump.

This study uses the project extract described in section 8, not the file posted on that page in December 2026. The comparison keeps the SA2 2018 codes already stored on the listings, requires the published House row for all bedrooms, and does not impose a suppression threshold of its own. Those choices are deliberate. Fyfe et al. (2023) report that the Tenancy Services release constrained them to territorial authorities. The current Tenancy Services page states that its current release suppresses selections with fewer than five bonds and rounds published counts to base 3. Those statements describe the current page. They are not a verified explanation of missing values in the historical extract used here, and that extract’s suppression behaviour was not independently re-established. A missing House rent stays missing. This study does not infer or reconstruct a suppressed value, and it does not fill the gap with the all-dwelling aggregate. The one-bedroom caution on the current publisher page is a separate reason to prefer the all-bedroom House median over a one-bedroom slice.

The weekly-to-nightly division inherits the limits of a lodged rent and adds another. A missing House rent removes the area from the ranking. A published median still describes lodged House tenancies, not the same dwellings as the Airbnb listings, and not a short-stay night. Research question 5 is the practical consequence: coverage, missing House rents, and the partial listing calendar decide which neighbourhoods can be compared.

### 7.6 Research gap and contribution of the Christchurch study

The literature can support three limited claims. Short-term listings in New Zealand grew and clustered in tourist and some central places through 2021 (Campbell et al., 2019; Fyfe et al., 2023). In other countries, designs built to separate listing growth from other housing trends have estimated positive associations with rents and prices, small in United States zip codes and larger in the most affected Barcelona neighbourhoods (Barron et al., 2021; Garcia-López et al., 2020). Nightly price and monthly revenue are different outcomes, and commercial hosts can combine a lower nightly price with higher revenue (Deboosere et al., 2019).

The same literature withholds the claims this file cannot make. Fyfe et al. (2023) do not find a significant regional link from short-term growth to long-term rents, and they flag their geography as too coarse. QLDC (2025) records an explicit warning that a Queenstown correlation is not a cause and does not predict the effect of a restriction. No source reviewed here estimates Christchurch SA2 asking prices for 2025Q4–2026Q2, and none treats weekly House rent divided by seven as host profit.

The contribution is local and descriptive. The study reports entire-home nightly asking prices and published House rents for Christchurch City SA2 2018 areas, keeps other room types separate, and shows the months and area-quarters that drop out. It does not estimate the effect of listings on rents, and a correlation estimated elsewhere would still not identify that effect. The results in section 11 stand on the project outputs. They do not import an elasticity from Barron et al. (2021), Garcia-López et al. (2020), or the Queenstown summary.

## 8. Data sources and study area

Three inputs feed the comparison. None was altered for this report.

| Role | File | What it contributes |
| --- | --- | --- |
| Airbnb listings with SA2 codes | `output/csv/Step4_listings_with_SA2.csv` | Listing identifier, room type, nightly price, month, and SA2 2018 code. Months run from October 2025 to August 2026. |
| Tenancy statistics | `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv` | Published dwelling type, bedroom category, active bonds, and median weekly rent. The latest quarter start in the file is 1 April 2026. |
| Geographic concordance | `data/stat_area_data/geographic-areas-table-2023.csv` | SA2 2018 code and name, and territorial authority. Used to keep Christchurch City and to name areas. Codes are not recoded to SA2 2023. |

[DATA_SOURCES.md](../DATA_SOURCES.md) attributes the listing extracts to Inside Airbnb under Creative Commons Attribution 4.0 International, and the tenancy extract to the Ministry of Business, Innovation and Employment under Creative Commons Attribution 3.0 New Zealand. The listing files are not in the public repository. SA2 codes already stored on the listings were originally obtained through a Koordinates query. This comparison does not repeat that query.

The current Tenancy Services page describes its bond geography as SA2-2019. The implemented comparison treats the stored codes as SA2 2018, joins them to `SA22018_code`, and uses `SA22018_name`. Where an SA2 2018 code differs from the 2023 code for the same area, the 2018 code and 2018 name are kept. An example is Otakaro-Avon River Corridor, which is not renamed to the 2023 spelling.

The current Tenancy Services page says selections with fewer than five bonds are suppressed, and that counts are randomly rounded to base 3. An earlier project note also mentioned a threshold of six. This comparison does not apply either statement as an extra filter. A published House cell is used as published. The suppression behaviour inside the historical extract is not re-estimated here.

The study area is Christchurch City on that concordance. SA2 363800 is outside it and is excluded. The primary comparison file contains 167 SA2s that have at least one entire-home listing in the study window.

## 9. Data preparation and quality

Listing prices are nightly asking prices in the source extract. They are not interpreted here as prices guests actually paid. A blank price stays blank. It is not replaced with zero and it is not imputed.

December 2025, January 2026, and February 2026 have prices on none of the 9,427 listing rows in those three months. For entire homes the unpriced row counts are 2,502, 2,438, and 2,540. The priced months are:

| Quarter | Months with at least one entire-home price | Entire-home rows with a price |
| --- | --- | ---: |
| 2025Q4 | October 2025, November 2025 | 2,241 and 2,256 |
| 2026Q1 | March 2026 only | 2,424 |
| 2026Q2 | April, May, and June 2026 | 2,426, 2,491, and 2,522 |
| 2026Q3 | July and August 2026 | 2,499 and 2,514 |

There is no September 2026 file. 2026Q3 is therefore a July–August window, and it has no tenancy side.

The tenancy extract can contain both a House row and an all-dwelling row for the same area and quarter. The all-dwelling row is an aggregate, not an alternative House rent. This comparison keeps dwelling type House and bedroom category ALL. Apartment and Flat are not added to House. Where House is unpublished, the rent stays missing. Christchurch Central illustrates that rule: 97 priced entire homes in 2025Q4 and 131 in 2026Q2 have no House rent in the comparison, even though an all-dwelling rent exists in the source. In 2026Q1 the House rent of $550 and 21 active bonds is the figure used.

Three area-quarters have a House rent and no all-dwelling aggregate. They are retained as published. Upper Riccarton in 2026Q2 has 186 bonds and a weekly rent of $515, against $950 in 2025Q4 and $770 in 2026Q1. That quarter has only two priced entire homes, so it is not eligible. Westmorland in 2025Q4 has 63 bonds and a weekly rent of $778 and is eligible, with nine priced entire homes. Brookhaven-Ferrymead in 2025Q4 has 66 bonds and a weekly rent of $618 and is not eligible, with two priced entire homes.

Nine published House area-quarters have no entire-home listing to join: Islington, Wainoni, and Bromley South in 2025Q4; Belfast East, Wainoni, and Bromley South in 2026Q1; Belfast East, Rawhiti, and Bromley South in 2026Q2. They are listed rather than given an Airbnb price of zero. Some of those areas have private-room listings. Those rooms are not matched to a tenancy Room category.

## 10. Analytical methodology

### 10.1 Entire-home price

For each listing, room type, SA2, and quarter:

1. Take the listing’s monthly observations in the quarter.
2. Take the median of its non-null monthly prices.
3. Take the median of those listing-level medians inside the SA2-quarter.
4. Count the distinct listings that contributed a non-null price.

A listing observed in two months counts once. A listing that falls in two SA2s during the quarter contributes to each SA2. The city summary uses the same listing-level median but groups by listing, room type, and quarter, so a listing in two SA2s is one city observation. Room types are never pooled into one median.

### 10.2 House rent and the converted difference

House nightly equivalent = published median weekly House rent / 7.

Converted difference = entire-home median nightly asking price − House nightly equivalent.

Both original prices are retained beside the converted figures. If either price is missing, the nightly equivalent and the difference are missing.

This difference answers a narrow descriptive question: after putting the weekly rent on a per-night scale, how far is the entire-home asking-price median from that scale? It does not subtract costs, vacancy, or fees. It is not a profit, a yield, or an investment return.

### 10.3 Eligibility

A comparison is eligible only when all of the following hold:

- the quarter is 2025Q4, 2026Q1, or 2026Q2
- at least five distinct entire homes have a non-null quarterly price
- a House, all-bedroom median weekly rent is published
- the SA2 is in Christchurch City and is not 363800

Ineligible entire-home area-quarters stay in the primary file with an exclusion reason. 2026Q3 is marked Airbnb-only. A blank rent in that quarter is not counted as a missing-House exclusion, because no tenancy quarter exists.

### 10.4 Secondary room types

Private room, hotel room, and shared room are summarised at city level for 2025Q4 through 2026Q3 with the same listing-level median. They are not joined to tenancy Room or to any other tenancy class.

## 11. Results

### 11.1 How many comparisons are eligible

The primary file has 653 unique SA2-quarter rows. The three tenancy quarters contain 492 of them. Eligibility leaves 250.

| Quarter | Entire-home SA2-quarters | Eligible | Fewer than five priced, House rent published | Five or more priced, no House rent | Both limits | Airbnb only, five or more | Airbnb only, fewer than five |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2025Q4 | 166 | 74 | 50 | 19 | 23 | 0 | 0 |
| 2026Q1 | 163 | 87 | 51 | 12 | 13 | 0 | 0 |
| 2026Q2 | 163 | 89 | 40 | 16 | 18 | 0 | 0 |
| 2026Q3 | 161 | 0 | 0 | 0 | 0 | 99 | 62 |

These six categories are mutually exclusive and sum to the row total. Read as overlapping flags, 195 of the 492 comparison rows have fewer than five priced entire homes and 101 have no House rent, with 54 in both. 2026Q3 contributes 161 Airbnb-only rows: 99 with at least five priced entire homes and 62 with fewer.

Ninety-six distinct SA2s are eligible at least once. Sixty-nine are eligible in all three comparison quarters, 16 in two, and 11 in one.

![Eligible SA2 asking prices and House nightly equivalents](../output/image/Step7_quarterly_price_comparison.png)

*Figure 1. Eligible Christchurch SA2s. Each point is one SA2-quarter. Blue points are entire-home median nightly asking prices. Orange points are median weekly House rent divided by seven. Sample annotations are the count of eligible SA2s, the sum of their priced-listing counts, and the sum of their published active House bonds. 2025Q4 is October–November 2025. 2026Q1 is March 2026. 2026Q2 is April–June 2026. The converted difference is not profit.*

The eligible-sample annotations on that chart are 74 SA2s, a summed listing count of 1,730, and 20,754 active House bonds in 2025Q4; 87 SA2s, 2,018, and 22,428 in 2026Q1; and 89 SA2s, 2,122, and 24,177 in 2026Q2. The summed listing count can count a listing twice if it falls in two SA2s. It is not the citywide count of unique listings.

### 11.2 The level of the two prices

Two different medians are easy to confuse.

The **citywide listing median** is the median of listing-level quarterly prices for every Christchurch entire home with a price, whether or not the SA2 is eligible. From the room-type file it is $174.50 in 2025Q4 (2,368 priced listings), $260.00 in 2026Q1 (2,424), $236.00 in 2026Q2 (2,682), and $249.00 in 2026Q3 (2,594).

The **median across eligible SA2s** is the middle of the area-level medians that enter the comparison. It is $165.12, $257.00, and $244.00 for the Airbnb side in the three comparison quarters. The middle House nightly equivalent among those same areas is $85.00, $85.71, and $85.71. The middle weekly House rent is $595, $600, and $600.

Among eligible areas, the House side of the comparison is tightly grouped. Nightly equivalents run from $68.57 to $135.71 in 2025Q4, from $41.43 to $121.43 in 2026Q1, and from $62.86 to $128.57 in 2026Q2. Entire-home asking-price medians run from $103.50 to $340.00, from $132.00 to $500.00, and from $111.00 to $417.00. The spread of the converted difference is therefore mostly the spread of asking prices.

The median converted difference across eligible SA2s is $76.36 in 2025Q4, $174.43 in 2026Q1, and $157.00 in 2026Q2. The lower and upper quartiles are $59.18 and $104.89, then $130.11 and $203.54, then $117.00 and $187.00. In all 250 eligible rows the difference is positive. The smallest is $17.79.

That time pattern cannot be read as a full-quarter increase from late 2025 to early 2026. The 2025Q4 prices omit December. The 2026Q1 prices are March alone. 2026Q2 is the only comparison quarter with prices in every month.

### 11.3 Where the difference is smallest and largest

The ranked charts below use only eligible SA2s. Sample size on each label is the number of priced entire homes.

![2025Q4 converted differences](../output/image/Step7_sa2_converted_difference_2025Q4.png)

*Figure 2. 2025Q4 converted difference for 74 eligible SA2s. Prices are October and November 2025 only. The difference is the entire-home nightly asking-price median minus weekly House rent / 7. It is not profit.*

![2026Q1 converted differences](../output/image/Step7_sa2_converted_difference_2026Q1.png)

*Figure 3. 2026Q1 converted difference for 87 eligible SA2s. Prices are March 2026 only.*

![2026Q2 converted differences](../output/image/Step7_sa2_converted_difference_2026Q2.png)

*Figure 4. 2026Q2 converted difference for 89 eligible SA2s. Prices are April, May, and June 2026.*

The ends of those rankings, with both original prices, are:

| Quarter | End | SA2 | Priced entire homes | Nightly asking median | Weekly House rent | Nightly equivalent | Difference |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2025Q4 | Lowest | Bishopdale West | 7 | $103.50 | $600 | $85.71 | $17.79 |
| 2025Q4 | Highest | Holmwood | 12 | $340.00 | $850 | $121.43 | $218.57 |
| 2026Q1 | Lowest | Beckenham | 6 | $132.00 | $613 | $87.57 | $44.43 |
| 2026Q1 | Highest | Heathcote Valley | 6 | $500.00 | $640 | $91.43 | $408.57 |
| 2026Q2 | Lowest | Waltham | 5 | $111.00 | $500 | $71.43 | $39.57 |
| 2026Q2 | Highest | Halswell West | 9 | $403.00 | $685 | $97.86 | $305.14 |

The next-lowest 2025Q4 differences are Beckenham ($18.29, seven listings), Bryndwr North ($18.57, six), Hawthornden ($20.18, six), and Ilam North ($22.79, 15). The next-highest are Deans Bush ($183.43, eight), Fendalton ($174.25, six), Sumner ($170.86, 51), and Malvern ($163.93, 12).

Heathcote Valley is the clearest warning about a one-quarter extreme. In March 2026 its six priced entire homes have a median asking price of $500 and a difference of $408.57. In April–June the same area, again with six priced entire homes, has a median of $177.50 and a difference of $70.36. The area is not eligible in 2025Q4. A rank that leads with the March figure describes that month’s six listing medians. It does not describe a stable neighbourhood premium.

Areas eligible in every comparison quarter are a better place to look for a repeated pattern. Among those 69 areas, Beckenham has the lowest median of its three differences and Malvern the highest.

| SA2 | 2025Q4 difference (n) | 2026Q1 difference (n) | 2026Q2 difference (n) |
| --- | --- | --- | --- |
| Beckenham | $18.29 (7) | $44.43 (6) | $54.43 (7) |
| Bishopdale West | $17.79 (7) | $65.71 (7) | $65.00 (7) |
| Holmwood | $218.57 (12) | $222.07 (12) | $226.71 (11) |
| Malvern | $163.93 (12) | $331.29 (12) | $277.79 (13) |
| Sumner | $170.86 (51) | $269.00 (53) | $270.29 (56) |
| Deans Bush | $183.43 (8) | $208.57 (7) | $297.71 (8) |

Sumner combines a large sample with a high difference in every quarter. Holmwood’s difference stays near $220 on 11 or 12 listings, while its weekly House rent is high ($850, then $850, then $730). Beckenham and Bishopdale West stay at the low end, on six or seven listings. Malvern and Deans Bush move by more than $100 between quarters. Those moves are observed changes in the published medians. They are not identified as seasonal effects, composition effects, or causal effects.

The median eligible SA2 has 10 priced entire homes. Of the 250 eligible rows, 109 have fewer than 10 and 61 have 20 or more. Ranks near the five-listing rule, including Waltham in 2026Q2 and Wigram South in 2026Q1 and 2026Q2 (five listings; differences $295.43 and $288.29), are descriptions of small groups of listing medians.

Christchurch Central is eligible only in 2026Q1: 126 priced entire homes, a nightly asking median of $264.00, a weekly House rent of $550, a nightly equivalent of $78.57, and a difference of $185.43, on 21 active House bonds. It is absent from the 2025Q4 and 2026Q2 rankings because the House rent is unpublished, not because the listings are absent.

Westmorland, one of the House-only source rows, is eligible in all three quarters. Its differences are $23.86, $107.00, and $110.21, on nine, 11, and 10 priced entire homes, with weekly rents of $778, $805, and $730.

### 11.4 Other room types

![City room-type asking prices](../output/image/Step7_room_type_city_quarter.png)

*Figure 5. City-level median of listing-level quarterly asking prices, by room type. Counts are priced listings. Room types are not combined. 2025Q4 is October–November, 2026Q1 is March, 2026Q2 is April–June, and 2026Q3 is July–August. There is no tenancy comparison in this figure.*

| Room type | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 |
| --- | ---: | ---: | ---: | ---: |
| Entire home/apt | $174.50 (2,368) | $260.00 (2,424) | $236.00 (2,682) | $249.00 (2,594) |
| Private room | $83.00 (613) | $115.00 (601) | $109.00 (699) | $110.50 (673) |
| Hotel room | $255.50 (30) | $299.00 (28) | $220.00 (23) | $249.00 (23) |
| Shared room | $50.00 (4) | $57.50 (4) | $57.50 (4) | $57.50 (4) |

Private-room medians sit well below entire homes in every quarter: $83.00 against $174.50 in the October–November window, and $115.00 against $260.00 in March. Pooling them would lower the entire-home figure. Hotel-room medians are based on 23 to 30 priced listings and move from $299.00 in March to $220.00 in April–June. Shared-room medians describe four listings in every quarter, at $50.00 and then $57.50. None of these series is matched to a tenancy category.

### 11.5 What the coverage picture shows

![Price availability and coverage classes](../output/image/Step7_coverage.png)

*Figure 6. Top: entire-home listing rows by month. December 2025, January 2026, and February 2026 have no prices. Bottom: mutually exclusive coverage classes. 2025Q4–2026Q2 are tenancy-comparison quarters. 2026Q3 is Airbnb-only. Bar heights match the coverage table in section 11.1.*

The coverage figure is the reason the results section refuses a silent complete-case story. Areas with a published House rent and fewer than five priced entire homes remain visible. Areas with five or more priced homes and no House rent remain visible. 2026Q3 remains visible as a listing window without a rent comparison.

## 12. Discussion

The observations and the interpretation need to stay apart.

**Observed.** In every eligible SA2-quarter, the entire-home asking-price median is higher than the weekly House rent divided by seven. The middle eligible area shows a difference of about $76 in the October–November window, about $174 in March, and about $157 in April–June. Across eligible areas, the middle House nightly equivalent stays near $85 while the middle entire-home asking price does not. Private rooms ask much less than entire homes. The largest single difference, Heathcote Valley in March, is not repeated next quarter.

**Interpretation, still descriptive.** One reading consistent with those observations is that the short-stay asking price and the long-term House rent are different offers, and that the gap between them is wide in most eligible neighbourhoods once entire homes are isolated. The March window shows a higher asking-price level than October–November. Because the missing months are the summer months of December, January, and February, that contrast is not a contrast of two complete quarters. It is also not evidence that hosts earned the asking price, or that the gap survived fees, vacancies, and costs.

**What would be an over-reading.** The positive difference does not show that short-term letting caused higher long-term rents, or the reverse. It does not show that Holmwood or Sumner is a better place to operate a listing. Sumner’s result is more stable than Heathcote Valley’s because the sample is large and the sign of the gap repeats. Stability of a descriptive gap is still not a return.

Neighbourhood rank is sensitive to the five-listing rule and to which months have prices. One hundred and nine eligible comparisons rest on fewer than ten priced entire homes. Christchurch Central, the area with the most entire homes, is missing from two of the three ranked quarters because the House series is unpublished there. Any map of “the” Christchurch gap that dropped those facts would overstate how completely the eligible set covers the city.

## 13. Limitations

- Asking prices are not transaction prices. Occupancy, discounts, cleaning fees, and service fees are not in the comparison.
- Dividing a weekly bond rent by seven does not create a short-stay price. The contracts differ in length, what is included, and who the parties are.
- 2025Q4 omits December. 2026Q1 omits January and February. 2026Q2 is the only tenancy quarter with a price in each month. 2026Q3 is July and August only and has no House rent.
- The minimum of five priced listings removes thin samples from the ranking and still leaves many eligible areas in single digits. Extremes at that boundary can move sharply, as Heathcote Valley does.
- House rents are published medians for active bonds, not a matched sample of the same dwellings. No suppression threshold was applied. Upper Riccarton’s published $515 in 2026Q2 is far below its preceding House rents and is excluded from the ranking only because the Airbnb sample is too small.
- Nine House area-quarters have no entire-home listing. Private rooms in those areas are not compared with a tenancy category.
- SA2 2018 areas are not housing submarkets. A listing that changes SA2 during a quarter is counted in each SA2 and once in the city median.
- The comparison follows the SA2 2018 concordance and does not impose a suppression rule. The publisher’s current page describes SA2-2019 geography, suppression below five bonds, and rounding to base 3 (MBIE, 2026). Those statements describe the current release. They are not a second filter on the saved tables, and the historical extract’s suppression behaviour is not re-estimated here.
- Section 7 reviews the housing literature that could be verified for this report. The Christchurch results remain descriptive. They do not test the rent elasticities estimated in other countries or the regional correlations estimated for New Zealand.

## 14. Conclusion

Across 250 eligible Christchurch SA2-quarters, the median nightly asking price for entire homes is always above the nightly equivalent of the published median weekly House rent. The median gap across areas is $76.36 where prices exist for October and November 2025, $174.43 where they exist for March 2026 only, and $157.00 where they exist for April to June 2026. The House side of the eligible set stays near a nightly equivalent of $85. The Airbnb side does not.

The neighbourhood pattern is real in the eligible file and uneven in its reliability. Sumner repeats a large difference on more than 50 priced entire homes. Holmwood repeats a difference near $220 on about a dozen. Beckenham and Bishopdale West repeat smaller differences on fewer than ten. Heathcote Valley’s March difference of $408.57 does not survive into the next quarter. Christchurch Central cannot be ranked in two quarters because the House rent is missing.

Private rooms, hotel rooms, and shared rooms are different asking-price series. They are lower, thinly sampled, or both, and they are not converted into a tenancy comparison. The converted difference throughout this paper remains a unit comparison of two published prices. It is not a measure of Airbnb profit.

## 15. References

Barron, K., Kung, E., & Proserpio, D. (2021). The effect of home-sharing on house prices and rents: Evidence from Airbnb. *Marketing Science, 40*(1), 23–47. https://doi.org/10.1287/mksc.2020.1227

Campbell, M., McNair, H., Mackay, M., & Perkins, H. C. (2019). Disrupting the regional housing market: Airbnb in New Zealand. *Regional Studies, Regional Science, 6*(1), 139–142. https://doi.org/10.1080/21681376.2019.1588156

Deboosere, R., Kerrigan, D. J., Wachsmuth, D., & El-Geneidy, A. (2019). Location, location and professionalization: A multilevel hedonic analysis of Airbnb listing prices and revenue. *Regional Studies, Regional Science, 6*(1), 143–156. https://doi.org/10.1080/21681376.2019.1592699

Fyfe, C., Telfar Barnard, L., Howden-Chapman, P., & Bennett, J. (2023). An examination of the growth of Airbnb in New Zealand and its impact on the private rental housing market: 2016–2021. *New Zealand Geographer, 79*(3), 222–233. https://doi.org/10.1111/nzg.12375

Garcia-López, M.-À., Jofre-Monseny, J., Martínez-Mazza, R., & Segú, M. (2020). Do short-term rental platforms affect housing markets? Evidence from Airbnb in Barcelona. *Journal of Urban Economics, 119*, Article 103278. https://doi.org/10.1016/j.jue.2020.103278

Ministry of Business, Innovation and Employment. (2026). *Rental bond data*. https://www.tenancy.govt.nz/about-tenancy-services/data-and-statistics/rental-bond-data/

Queenstown Lakes District Council. (2025). *Update on the Joint Housing Action Plan implementation* (Report to the Planning & Strategy Committee, 4 February 2025). https://www.qldc.govt.nz/media/ax4amle1/3-joint-housing-action-plan-update.pdf

### Data sources used in the comparison

Ministry of Business, Innovation and Employment. (n.d.). *Detailed quarterly tenancy, Q1 2020–Q3 2026* [Data set; project file `Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv`]. The latest quarter start used by the comparison is 1 April 2026. The file is attributed under Creative Commons Attribution 3.0 New Zealand. The publisher’s current documentation is Ministry of Business, Innovation and Employment (2026), cited above. The analysis uses the project extract, which is not included in the public repository.

Airbnb listing extracts used to build `output/csv/Step4_listings_with_SA2.csv`, October 2025 through August 2026. [DATA_SOURCES.md](../DATA_SOURCES.md) attributes them to Inside Airbnb under Creative Commons Attribution 4.0 International. The listing files are not in the public repository.

Geographic concordance `data/stat_area_data/geographic-areas-table-2023.csv`, SA2 2018 codes and names and territorial authority. The README states that listing coordinates were assigned an SA2 through the Koordinates query API. This comparison uses the codes already stored on the Step 4 file.

## 16. Reproducibility notes

The comparison is implemented in `code/Step7_airbnb_rental_analysis.py`. The rules in section 10 are checked on synthetic data by `code/tests/test_step7_analysis.py` (12 tests). The production counts in this report were read from:

- `output/csv/Step7_primary_sa2_quarter.csv`
- `output/csv/Step7_room_type_city_quarter.csv`
- `output/csv/Step7_coverage_by_quarter.csv`
- `output/csv/Step7_price_month_coverage.csv`
- `output/csv/Step7_house_without_entire_home.csv`

The figures are the existing Step 7 charts. They were not redrawn for this report. Paths are relative to the `reports` directory.

Re-running Step 7 reads the three inputs in section 8 and writes the Step 7 outputs. It does not rebuild Steps 1–6, does not call the geocoding API, and does not modify the SQLite database. A full pipeline run is a different operation and was not used here.

Weekly rents are the published values. Nightly equivalents and differences are weekly rent / 7 and the subtraction defined in section 10, reported to two decimal places. City room-type medians are copied from the room-type CSV. Where this report says “median across eligible SA2s”, that is the median of area-level results, not the citywide listing median.
