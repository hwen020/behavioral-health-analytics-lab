# Public Data Source Inventory

[The CSV inventory](DATA_SOURCE_INVENTORY.csv) records 21 entries at the resumed preview checkpoint. Eleven entries represent previously retrieved artifacts with recorded sizes and SHA-256 checksums. The raw copies are outside this isolated checkout. Blank fields indicate that the checkpoint lacks verified metadata for that field. Counts in the table below refer to curated data and may differ from the raw file dimensions.

| Agency | Artifacts recorded | Analysis and curated coverage |
|---|---:|---|
| SAMHSA | 5 official NSDUH interactive CSV exports | 181 state and national estimates for adult AMI, SMI and MDE, including historical national comparison rows |
| Virginia DBHDS | 3 public reports | 14 statewide service metrics, 10 fiscal years of TDO observations and 6 dated operating snapshot values |
| CMS | 3 IPFQR CSVs | 21,165 facility-measure rows, 728 state and national benchmark rows and 1,411 facilities |

The `ANALYZED` rows trace back to `data/manifests/samhsa_interactive_exports.jsonl`, `data/manifests/dbhds_report_manifest.json` and successful records in `data/manifests/download_manifest.jsonl`. The inventory records discovery, documentation, exclusions and retrieval blockers for sources without analyzed observations. Consult [the source terms and project use notes](../DATA_LICENSES.md) before redistribution.

DBHDS documents the CSB dashboard's catchment, community need, finance, workforce and program outcome coverage. Its landing page provides navigation instructions and a government Power BI embed. An approved bulk export is still needed for analysis. The official FY2023 overview describes the regional grouping of CSBs and can guide future geography review. [CSB Performance Dashboard](https://dbhds.virginia.gov/about-dbhds/csb-performance-dashboard/) · [FY2023 overview](https://dbhds.virginia.gov/wp-content/uploads/2024/11/FY2023-CSB-Overview-Revised10.04.2023.pdf)

CMS documents a 2024 Original Medicare geographic variation release with national, state and county aggregates. Study 6 requires measure-level review of this release before joining to Virginia or SAMHSA data. Original Medicare coverage differs from the NSDUH adult survey population and the DBHDS service population. [CMS dataset](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county) · [CMS data dictionary](https://data.cms.gov/resources/medicare-geographic-variation-by-national-state-county-data-dictionary)
