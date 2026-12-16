# Behavioral Health dataset and research guide / 数据集及研究说明书

This guide describes the frozen acceptance baseline of 27/33 PASS, 6/33 PARTIAL, and
Snowflake 2/2 PASS. Counts refer to recorded versions, not a fresh retrieval. Source edition,
download path, file size, access, granularity, terms, SHA-256 and status are kept in the
[source inventory](DATA_SOURCE_INVENTORY.csv), [source catalog](DATA_SOURCE_INVENTORY.md),
[collector configuration](../config/datasets.yml), [acquisition manifests](../data/manifests),
and [use notes](../DATA_LICENSES.md). A blank raw count, dictionary link or version in those
records is unconfirmed. A catalog row alone is not acquisition or validation evidence.

## Implemented lineage / 已实现血缘

```mermaid
flowchart LR
 A[Official releases] --> B[Raw artifacts and manifest]
 B --> C[CMS and public aggregate transformations]
 C --> D[Curated CSV]
 D --> E[DuckDB snapshot]
 D --> F[Isolated Snowflake stage and CORE]
 F --> G[MART SQL and AUDIT task]
 D --> H[Streamlit and Excel/PDF]
 D --> I[Power BI imported tables and DAX]
 H --> J[Published findings]
 I --> J
 K[Public narrow research extracts] --> H
 K --> J
 L[Planned denominators and matched data] -. future only .-> M[Research staging and comparability checks]
```

Core transformations live in [CMS](../src/transformations/cms_ipfqr.py) and
[public aggregates](../src/transformations/public_aggregates.py). [DuckDB builder](../src/warehouse/build.py)
materializes typed CSV snapshots and indexes geography and measures. Snowflake uses explicit
DDL and staged COPY before MERGE in [001–006](../sql/snowflake). The imported Power BI model is
[PBIP/TMDL/PBIR](../powerbi/project), with [DAX source](../powerbi/dax/measures.dax).
[Streamlit](../app/streamlit_app.py) and [report generators](../src/reporting/reports.py) consume
curated aggregates directly. Shared dimensions support governed comparison by geography,
measure, period and unit. They establish no person-level linkage.

## Core, loaded and analyzed / 已获取、入库并分析

Counts in the DuckDB column are from [the recorded row-count file](../data/warehouse/row_counts.json).
Snowflake evidence refers to the named isolated acceptance datasets and may represent a separate
curated batch. Text keys remain strings, including facility and geography identifiers. The
published window is part of a measure's comparability context.

| Product and population | File, grain, field/keys and interpretation | Actual pipeline, destination and evidence |
| --- | --- | --- |
| CMS Inpatient Psychiatric Facility Quality Reporting (IPFQR，住院精神科机构质量报告), annual catalog with measure-specific 2022–2025 windows, observed release 2026-11-12 | Official facility CSV from the [CMS catalog](https://data.cms.gov/provider-data/topics/hospitals/inpatient-psychiatric-facility). Curated `ipf_quality.csv`, facility × measure × window. `record_id` is the curated row key; `facility_id`, `measure_id`, `start_date/end_date` describe grain. `score_numeric` is nullable; `score_text` retains published value/suppression. `denominator` is eligible observations where published. `unit` distinguishes percent from rates per 1,000 patient-hours and `direction` describes interpretation. | CMS transformer → DuckDB `fact_ipf_quality` **21,165** → Snowflake `CORE.FACT_IPF_QUALITY` acceptance. Power BI Psychiatric Hospital Quality and Outcomes, DAX Observed/Unavailable Quality Rows; Streamlit CMS Quality Benchmarking and Data Quality; Excel CMS Quality; Studies 3/7 and research PDF. Evidence **16,129 observed, 5,036 unavailable, 1,531 true zeros**. |
| CMS IPFQR State and National Quality Measures (州及全国基准), eligible cases by measure/window | Official state and national CSVs in inventory; `cms_state_quality.csv`, geography × measure × reporting window. Fields `estimate`, `national_estimate`, `unit`, `direction`, `observation_period`. Compare same measure and window; gap = state − aligned national. Missing benchmark stays null; zero denominator precludes relative gap. | CMS transformer → DuckDB `fact_state_quality` **728** → Snowflake `CORE.FACT_STATE_QUALITY` and `MART.VIRGINIA_CMS_BENCHMARK`. Power BI Virginia vs National Benchmark; Streamlit CMS Quality Benchmarking; Excel National Benchmark native selector; Study 3. Snowflake two-pass result 728 unique keys, 11 null, 238 fractional, one true zero. |
| CMS-derived Facility Services (机构服务视图) | `facility_services.csv`, 1,411 unique facility identifiers in the observed extraction. `service_type`, `available`, `capacity`, location and period fields describe the curated representation. This is based on the CMS scope and is distinct from the SAMHSA facility survey. Nullable capacity/location are left unavailable. | CMS transformer → DuckDB `fact_facility_services` **1,411** → Snowflake `CORE.FACT_FACILITY_SERVICES`. Power BI Treatment Services and Facility Accessibility; Streamlit Facilities and Access; Excel Facility Services; Studies 3/4 context. |
| SAMHSA National Survey on Drug Use and Health (NSDUH，全国药物使用与健康调查), adult civilian noninstitutionalized population in selected official estimates | [Official State Estimates CSV tool](https://datatools.samhsa.gov/saes/state). Five saved state/national AMI, SMI and MDE exports, 2023–2024 combined state estimates plus retained national history. `state_prevalence.csv` fields year, state, measure, population, period, estimate, lower/upper CI, unit. State + measure + population + window express the comparison grain. Values are published weighted percent estimates and intervals; the project does not reweight microdata. | Public aggregate transformer → DuckDB `fact_state_prevalence` **181** → Snowflake `CORE.FACT_STATE_PREVALENCE` and `MART.VIRGINIA_PREVALENCE_BENCHMARK`. Power BI Mental Health Prevalence and Treatment Needs; Streamlit Mental Health Needs; Excel SAMHSA State Estimates; Study 1 and research PDF. |
| Virginia DBHDS FY2024/FY2025 Annual Reports (年度报告) and legislative archive | Public PDFs RD182/RD183 in inventory; `state_system_performance.csv` fields fiscal year, metric, value, unit, population, service category, report page and source. Curated `record_id` identifies rows. Published statewide program counts remain separate where populations overlap. | Public aggregate transformer → DuckDB `fact_state_system_performance` **14** → Snowflake `CORE.FACT_STATE_SYSTEM_PERFORMANCE` and `MART.VIRGINIA_SYSTEM_SERVICE_RECIPIENTS`. Power BI operations/system pages; Streamlit Virginia State Hospitals and Community Services Boards; Excel State System Performance; Study 2 and research PDF. |
| Virginia DBHDS Temporary Detention Order (TDO，临时拘留令) and Bed Census (床位普查) | Bed Census 2026 PDF. `tdo_admissions.csv` has 10 annual rows FY2015–FY2024, fiscal year and record ID, totals/daily averages and published percentages. Admissions are events. `dbhds_operational_snapshots.csv` has 6 published indicators, keyed by record ID with snapshot date, metric, scope, value, unit and page. Dec 23, 2024 snapshot is not a trend or a live waitlist. | Public aggregate transformer → DuckDB `fact_tdo_admissions` **10**, `fact_dbhds_operational_snapshot` **6** → corresponding Snowflake CORE tables and `MART.VIRGINIA_TDO_OPERATIONS`. Power BI Virginia State Hospital Operations and Census, Capacity and Waitlist pages use available aggregates; Streamlit Virginia State Hospitals; Excel State Hospital Capacity/DBHDS Snapshots; Study 2 and Virginia case PDF. |
| Supporting geography, measures, provenance and quality | `dim_geography.csv` geography ID/code/name/type; `dim_measure.csv` measure ID, unit, direction, definition; `source_catalog.csv` source ID and official metadata; `data_quality.csv` check ID, dataset, status, detail, check timestamp. Parent IDs are logical associations where present; DuckDB build does not declare enforced foreign keys. | DuckDB **52 geography, 18 measures, 9 quality rows**. Snowflake CORE dimensions and AUDIT `FACT_DATA_QUALITY`; `AUDIT.QUALITY_GATE_SUMMARY`; DAX/Streamlit source and quality pages, Excel Data Sources/Data Quality/KPI Definitions; Study 7. |

## Acquired research extracts / 已获取的补充研究数据

These are separately identified by grain and load evidence. Their published CSV values are
not simply added to the recorded core star schema counts. The [December source manifest](../data/manifests/partial_acceptance_sources_20261215.json)
records file names, source URLs, raw sizes, hashes and exact page locators.

| Product | Observed file, scope, fields and aggregation | Actual use and gap |
| --- | --- | --- |
| National Substance Use and Mental Health Services Survey (N-SUMHSS，全国物质使用和精神卫生服务调查) | 2025 Virginia State Profiles, 873-page archived PDF. Two statewide rows in `virginia_nsumhss_2025.csv`, facility group, facilities, clients on March 31, response %, telehealth counts/%, source pages. Mental-health and substance-use categories can overlap. | Study 4 context and Streamlit Facilities and Access export. Separate Snowflake acceptance load of both rows is recorded in the audit evidence. The standard Power BI import is unchanged. Legacy N-MHSS and N-SSATS and the national detailed tables are cataloged; no longitudinal harmonization claimed. |
| Treatment Episode Data Set Admissions (TEDS-A，治疗入院事件) | Virginia 2014–2024 statewide annual counts, 11 rows, `year/admissions` in `virginia_teds_admissions.csv`. TEDS reporting-system episodes, not people. | Study 5 context and Streamlit Treatment Episodes. Admissions cannot supply a discharge cohort denominator. |
| Treatment Episode Data Set Discharges (TEDS-D，治疗出院事件) | 2024 annual report and detailed tables. Seven Virginia age-12+ aggregate reason rows keyed by year/geography/reason, 14,774 denominator, published percent and pages 764/766. Sum of reason counts equals the independent annual report total. | `virginia_teds_discharge_reasons_2024.csv`, Excel Treatment Episodes and research report, Study 5. Original broader referral, setting and multiyear strata remain partial. |
| Uniform Reporting System (URS，统一报告系统) | Virginia FY2025 state report, 43 PDF pages. Two civil hospital readmission rows in `virginia_urs_civil_readmissions_fy2025.csv`, FY/geography/days/group, 228/2,614 at 30 days and 552/2,614 at 180 days, 8.7%/21.1%. | Study 5 complementary outcomes and research PDF. FY2025 notes document missing provider submissions for May/June community admissions. URS is a different clinical/population scope from TEDS. |
| DBHDS Community Services Board / Behavioral Health Authority (CSB/BHA，社区服务委员会／行为健康管理机构) | Official Locations Served HTML, 40 rows, `csb_or_bha/locations_served_as_listed`; no stated effective dates, contact fields removed. Separate FY2016–FY2023 statewide services CSV, 8 rows `fiscal_year/individuals`. | Study 4 geography context; historical statewide counts in Streamlit and Excel CSB Performance. Board-level waiting, demand, capacity and performance export unavailable. |
| Original Medicare Geographic Variation (传统 Medicare 地理差异) | CMS CY2024 public API, Virginia FIPS 51 and national, 6 rows across All/<65/≥65. Grain year/geography/age band; Original Medicare beneficiary count, covered stays/days per 1,000, standardized inpatient USD per capita. Counts reconcile across age bands. | `original_medicare_inpatient_2024_comparison.csv`, Study 6 figure and research PDF. All-cause inpatient scope, no psychiatric-only interpretation. The national and Virginia totals have the same CMS definition; DBHDS and NSDUH denominators differ. |

## Catalog and external limits / 已发现或受限来源

| Group | Recorded scope and status |
| --- | --- |
| SAMHSA NSDUH public-use and substate | Indexed single-year/pooled release catalog, variable crosswalk and weighting documentation. Published estimates are implemented; no raw respondent ingest or unverified substate extrapolation. |
| SAMHSA Mental Health Client-Level Data (MH-CLD，精神卫生服务客户级数据) and Mental Health Treatment Episode Data Set (MH-TEDS，精神卫生治疗事件数据) | Official MH-CLD 2024 report/PUF route and MH-TEDS reporting route. MH-TEDS rolls into MH-CLD for release. Public report covers age/demographics, service settings, diagnoses and outcomes where reported. Patient-level input is excluded; no corresponding implemented facts. |
| SAMHSA extended products | 988 contact performance (contacts, answer rates/time, monthly); MHBG and SUBG (block-grant plans and performance); workforce statistical profile (training/technical assistance events); facility directory; SMI/SED reporting, DAWN as documented source family. Catalog-only where no validated extract is present. Contacts, events, grants and recipients have different denominators. |
| Virginia DBHDS public dashboards and program documents | Census/Waitlist and CSB Performance government embeds, legislative reports, STEP-VA, Right Help Right Now, crisis hubs/988, workforce and finance. Public static reports and directory are available where listed; dashboard-only bulk export remains unconfirmed. Program and funding documents are context, not evidence of a new table or comparable cohort. |
| Additional CMS products | Hospital General Information, IPF Provider Specific Files, Medicare beneficiary populations, Mapping Medicare Disparities, and other original CMS candidates are enumerated in the [original requirements](agent-engineering/ORIGINAL_REQUIREMENTS.md). Evaluate each release's identifier, eligibility, reporting window, suppression and denominator before use. No separate load is claimed without a manifest and recorded validated destination. |

## Quality and reproducibility / 数据质量及证据

- Normalize suppressed or missing scores to null while retaining source labels. Preserve true zero
  and decimal precision. Reject incorrect COPY types, audit CTAS/MERGE row counts and duplicate
  keys. The same-connection Snowflake second replay preserved counts, hashes and load timestamps.
- Published rates, percentages and confidence bounds retain official populations and scales.
  Treat intervals as published sampling uncertainty. Cross-source comparisons require period,
  geography, age and denominator alignment; do not derive causal effects from aggregates.
- Read [reconciliation results](../data/manifests/reconciliation_results.json), [Snowflake Query IDs](SNOWFLAKE_TEST_REPORT.md),
  [Excel/PDF evidence](DELIVERABLE_CLOSEOUT.md), and the [acceptance matrix](FINAL_ACCEPTANCE.md)
  for actual verification. Worksheet source links supplement rather than replace the manifest.
- The government files are subject to documented source-specific access and reuse rules.
  Protected originals and credentials remain outside published artifacts. Public material uses
  aggregate extraction, suppression and page citations.

[Planned research and remaining controls](PLANNED_RESEARCH_DESIGN.md) ·
[中文 / English interview appendix](DATA_RESEARCH_INTERVIEW.md)
