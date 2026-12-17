# Data sources and attribution

This repository does not redistribute the source datasets. Download each file from the publisher and keep it in the local path named below. The published Step 7 tables and charts were calculated from those local files.

## Inside Airbnb listing extracts

The monthly files used by Step 1 follow the Inside Airbnb New Zealand listings summary schema, including listing and host identifiers, names, coordinates, room type, and price.

- Publisher: [Inside Airbnb](https://insideairbnb.com/get-the-data/)
- Data-policy page: [Inside Airbnb data policies](https://insideairbnb.com/data-policies/)
- Licence stated by the publisher for publicly downloadable datasets: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
- Local directory, which is not part of the public repository: `data/airbnb_data/`
- Months present in the analysis: October 2025, November 2025, December 2025, January 2026, February 2026, March 2026, April 2026, May 2026, June 2026, July 2026, and August 2026. There is no September 2026 file.

Inside Airbnb asks users not to republish the data and asks analysts to download a file once rather than repeatedly. This project follows that request. Obtain your own copy from Inside Airbnb. Credit Inside Airbnb when you use the data, link the licence, and say if you filtered or changed the file. CC BY 4.0 also does not remove privacy obligations. The listing files contain host names and precise coordinates, which is a further reason they stay local.

A suggested attribution is:

> Inside Airbnb. (2025–2026). New Zealand Airbnb listings summaries, October 2025–August 2026 [Data set]. https://insideairbnb.com/get-the-data/

Archived months that are no longer on the public page require an archived-data request to the publisher. This repository cannot supply those files.

## Tenancy Services rental bond data

- Publisher: Ministry of Business, Innovation and Employment, Tenancy Services
- Download page: [Rental bond data](https://www.tenancy.govt.nz/about-tenancy-services/data-and-statistics/rental-bond-data/)
- Licence: [Creative Commons Attribution 3.0 New Zealand](https://creativecommons.org/licenses/by/3.0/nz/)
- Credit requested by the publisher: the Ministry of Business, Innovation and Employment
- Local path, which is not part of the public repository: `data/tenancy_data/Detailed-Quarterly-Tenancy-Q1-2020-Q3-2026.csv`

The published comparison uses the detailed quarterly private-sector bond file. The publisher describes these as new bonds lodged with Tenancy Services, listed by tenancy start date. The current publisher page identifies the geography as SA2-2019, applies fixed random rounding to base 3, and suppresses selections with fewer than five bonds. Those suppression and rounding statements describe the current page. They were not re-derived from the historical extract behind the saved tables, and this analysis does not add a threshold of its own. A published House rent is used as published. A missing rent stays missing. Rents on the publisher page are amounts supplied when the bond is lodged. They are not advertised asking rents.

The file on that page is updated over time and may no longer match the extract used for the saved Step 7 tables. Step 7 stops if a small set of published House figures in the extract changes. Treat `output/csv/Step7_primary_sa2_quarter.csv` as the published result.

This study's geographic key is the SA2 2018 code already stored on the local Step 4 file. It does not recode those codes to SA2 2023, and it does not apply an extra suppression rule.

## Stats NZ geographic concordance

- Publisher: Stats NZ
- Dataset: [Geographic Areas Table 2023](https://datafinder.stats.govt.nz/table/111243-geographic-areas-table-2023/)
- Licence shown on that page: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
- Local path, which is not part of the public repository: `data/stat_area_data/geographic-areas-table-2023.csv`

Step 7 uses this table to keep SA2 2018 areas inside the Christchurch City territorial authority and to attach SA2 2018 names. The full national concordance is a large source file, so it is left as a local download.

Credit Stats NZ when you use the concordance, and note that the analysis filters it to Christchurch City.

## SA2 assignment API

Step 4 is separate from the three source files above. It queries Stats NZ layer `98970` through the Datafinder vector endpoint `https://datafinder.stats.govt.nz/services/query/v1/vector.json`. That address is an API call, not a file download. Opening it without a key, layer, and coordinates does not return a dataset.

The call needs a Koordinates API key in the environment variable `API_KEY`. Account instructions are on [Koordinates](https://koordinates.com/). The query property `SA22019_V1_00` is stored as the SA2 code. In this project those values are SA2 2018 codes. The returned listing-level file, `output/csv/Step4_listings_with_SA2.csv`, stays local. Step 7 reuses that file and does not call the API again.
