# Public Data Source Inventory

[The CSV inventory](DATA_SOURCE_INVENTORY.csv) records 21 entries at the resumed preview checkpoint. Eleven entries represent previously retrieved artifacts with recorded sizes and SHA-256 checksums. The raw copies are outside this isolated checkout. Blank fields indicate that the checkpoint lacks verified metadata for that field. Counts in the table below refer to curated data and may differ from the raw file dimensions.

| Agency | Artifacts recorded | Analysis and curated coverage |
|---|---:|---|
| SAMHSA | 5 official NSDUH interactive CSV exports | 181 state and national estimates for adult AMI, SMI and MDE, including historical national comparison rows |
| Virginia DBHDS | 3 public reports | 14 statewide service metrics, 10 fiscal years of TDO observations and 6 dated operating snapshot values |
| CMS | 3 IPFQR CSVs | 21,165 facility-measure rows, 728 state and national benchmark rows and 1,411 facilities |

The `ANALYZED` rows trace back to `data/manifests/samhsa_interactive_exports.jsonl`, `data/manifests/dbhds_report_manifest.json` and successful records in `data/manifests/download_manifest.jsonl`. The inventory records discovery, documentation, exclusions and retrieval blockers for sources without analyzed observations. Consult [the source terms and project use notes](../DATA_LICENSES.md) before redistribution.

DBHDS documents the CSB dashboard's catchment, community need, finance, workforce and program outcome coverage. Its landing page provides navigation instructions and a government Power BI embed. An approved bulk export is still needed for analysis. The official FY2023 overview describes the regional grouping of CSBs and can guide future geography review. [CSB Performance Dashboard](https://dbhds.virginia.gov/about-dbhds/csb-performance-dashboard/) · [FY2023 overview](https://dbhds.virginia.gov/wp-content/uploads/2024/11/FY2023-CSB-Overview-Revised10.04.2023.pdf)

## December 2026 source closeout

The [inventory CSV](DATA_SOURCE_INVENTORY.csv) now includes the original SAMHSA and Virginia
DBHDS source families. The release locator, grain, access notes, and distribution restrictions
are recorded at source level. Where a page only links to a dashboard or a program description,
the edition or availability of individual bulk files remains unverified.

| Source coverage | Located or acquired | Limits |
| --- | --- | --- |
| NSDUH | State and substate tools, annual and pooled PUF catalog, codebooks, weight and survey documentation routes | Official published estimates are retained. PUF extracts are outside this aggregate release. |
| MH-CLD and MH-TEDS | MH-CLD annual report and public-use documentation; SAMHSA documents that MH-TEDS are rolled into MH-CLD | Client-level records are excluded. State coverage and reporting definitions vary. |
| TEDS-A and TEDS-D | Annual report, detailed tables and annual PUF catalog. Acquired both CY2024 PDFs and verified Virginia discharge totals and reasons. | Reported episodes, age 12+, participating state reporting systems. No cohort linkage. |
| N-SUMHSS and legacy surveys | Current facilities series, Virginia 2025 state profiles, N-MHSS and N-SSATS archive routes | Historical comparisons require checking annual survey frames, identifiers, nonresponse and symbols. |
| URS and extended SAMHSA | Virginia FY2025 state report, block-grant programs, facility directories, 988 and workforce official routes | FY2025 Virginia reporting notes flag missing community admissions for some providers. Grants and event counts have their own reporting units. |
| Virginia DBHDS | Census/waitlist and CSB dashboards, annual/legislative archive, Bed Census, reform and crisis programs, workforce/finance sections, and official CSB/BHA locality directory | Directory is a published list, with no effective date or GIS boundaries. Board-level dashboard bulk export remains unconfirmed. |
| CMS Original Medicare | 2024 Virginia FIPS 51 and National API slices, three age strata each. Public dictionary defines the Original Medicare denominator, covered stays and days. | All-cause covered inpatient care. No psychiatric-only field was used, and NSDUH and DBHDS populations remain separate. |

[Exact source locators, file sizes and SHA-256 hashes](../data/manifests/partial_acceptance_sources_20261215.json) ·
[Studies 4–6 and extracted tables](../research/studies/virginia_access_treatment_utilization.md)
