# Final acceptance and maintenance freeze

Development closed on December 15, 2026. The table reconciles the original preview rows with
saved later evidence. Project status is frozen maintenance. PARTIAL rows retain original
research or verification limits. Prior runtime results were reused.

| Current Snowflake acceptance item | Status | Evidence or completion condition |
| --- | --- | --- |
| Complete CLI migration and idempotency | PASS | Two real passes on one connection, with unchanged fact snapshots. |
| Scheduled execution of `VALIDATE_PUBLIC_LOADS` | PASS | `SCHEDULE / SUCCEEDED`, Query ID `01c91876-020a-7a07-0014-052a0004d0d6`. Persisted quality result `PASS`, zero duplicate keys. Temporary role removed and both Task and Warehouse suspended. |

| Deliverable | Status | Evidence |
|---|---|---|
| SAMHSA discovered datasets | PARTIAL | 4 report products plus official Data Tools route in `config/datasets.yml` |
| SAMHSA downloaded datasets | PARTIAL | Five official State Estimates exports, public TEDS annual totals and the [archived 2025 Virginia N-SUMHSS extract](../research/studies/virginia_nsumhss_2025.md). Broader product coverage remains incomplete. |
| SAMHSA analyzed datasets | PARTIAL | NSDUH, Virginia TEDS admissions, and 2025 Virginia N-SUMHSS service/facility aggregates. The available admissions totals lack treatment outcomes. |
| DBHDS discovered datasets | PARTIAL | Dashboards, FY2024/FY2025 annual reports, and Bed Census report |
| DBHDS downloaded/extracted datasets | PARTIAL | Verified published PDFs and eight historical statewide CSB totals. Comparable board-level dashboard exports remain unavailable. |
| DBHDS analyzed datasets | PARTIAL | TDO trends, FY2024/FY2025 metrics, bed census snapshots and historical statewide CSB trends. Catchment comparisons remain unsupported. |
| CMS discovered datasets | PASS | 3 IPFQR CSV artifacts and official catalog pages |
| CMS downloaded datasets | PASS | 3 files with checksums in `data/manifests/download_manifest.jsonl` |
| CMS analyzed datasets | PASS | `research/studies/cms_ipfqr_study.md` |
| Actual dataset years | PASS | Verified public ranges are documented in the [source inventory](DATA_SOURCE_INVENTORY.md) and the [Virginia admissions and CSB study](../research/studies/virginia_teds_and_csb_aggregates.md). |
| Actual raw file count | PASS | Recorded preview inventory contains 3 CMS CSVs, 5 SAMHSA exports and 3 DBHDS PDFs. The later N-SUMHSS PDF is recorded separately in the Virginia study. |
| Actual ingested rows | PASS | Recorded core inventory plus 11 Virginia TEDS annual totals, 8 historical CSB totals and 2 Virginia N-SUMHSS rows. Later Snowflake readbacks are in the [test report](SNOWFLAKE_TEST_REPORT.md). |
| Warehouse tables | PASS | 10 tables in `data/warehouse/row_counts.json` |
| Research studies completed | PARTIAL | Studies 1, 2, 3 and 7 have verified evidence. The partial statewide TEDS and CSB extensions do not establish outcomes, board-level access or comparable Original Medicare utilization. |
| Snowflake runtime verification | PASS | Isolated real load, COPY/MERGE, Reader allow and deny, two complete CLI passes and scheduled quality success. [Runtime evidence](SNOWFLAKE_TEST_REPORT.md). |
| Power BI Desktop verification | PASS | Saved runtime at `3520676` refreshed the imported model, checked all 10 pages and exercised a slicer. The later N-SUMHSS change did not change its input tables. |
| PBIX availability | PASS | `BehavioralHealth-3520676.pbix`, 809,424 bytes, retained in the local delivery archive. SHA-256 `51c340f3272e3cdc872240659479e511521568a264758805e48b25c4650d8a07`. |
| Power BI source project availability | PASS | Tracked [PBIP, TMDL and PBIR project](../powerbi/project/README.md), plus DAX, Power Query and theme sources. Runtime report evidence is in the delivered PBIX. |
| DAX validation | PASS | Desktop reported 21,165 total, 16,129 observed, 5,036 missing and 1,531 true zeros. The slicer returned 14 matching CMS rows and 0 other-state rows. |
| Excel validation | PARTIAL | Preview workbook checks and saved Excel Desktop benchmark formula/selector recalculation passed. Full chart and workbook presentation verification remains unrecorded. |
| PDF validation | PARTIAL | Four published preview PDFs passed header and minimum-size checks. Eight pages of three separately revised PDFs were reviewed. Full final content and publication parity are unverified. |
| Automated tests | PASS | Saved formal data release recorded 30 passes and 17 reconciliations. [Runtime-code CI at 52bea6c](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/49606639064) passed test and real-data. |
| Automated tests failed/skipped | PASS | Both jobs completed successfully on the recorded runtime-code CI. The saved closeout does not give a separate skipped-test count. |
| GitHub Actions | PASS | [Run 49606639064](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/49606639064) passed test and real-data for `52bea6c`. The documentation-only closeout uses CI skip. |
| Latest verified commit | PASS | `52bea6c` is the last runtime-code revision verified by both CI jobs. This closeout record is in a subsequent documentation-only main commit. |
| Release version | PASS | [v0.2.0-preview](https://github.com/hwen020/behavioral-health-analytics-lab/releases/tag/v0.2.0-preview) is the verified published prerelease with eight assets. |
| Render deployment | PASS | Saved exact deployment `dep-dce3h25g1s2s73bhqk3g` at `c840e19` reached live on [Render Free](https://behavioral-health-analytics-lab.onrender.com). |
| HTTPS and health | PASS | Saved HTTPS home and Streamlit health endpoint both returned 200 for the accepted live service. |
| Live demo verification | PASS | Saved live checks opened 14 pages, passed the Virginia filter and reconciled TEDS, CSB and quality downloads. Both Virginia N-SUMHSS rows matched the formal extract. |
| Desktop browser verification | PASS | Recorded 14 desktop pages and public export checks. [Desktop captures](screenshots/). |
| 390px mobile verification | PASS | Recorded 390 px browser checks with no horizontal overflow. [Mobile capture](screenshots/dashboard-samhsa-dbhds-mobile-390.png). |
| Privacy audit | PARTIAL | Recorded configured privacy and email-pattern scans passed. A complete review of external surfaces and unavailable historical records is beyond the retained evidence. |
| Known limitations | PASS | `docs/agent-engineering/BLOCKERS.md` |
