# Final acceptance and maintenance freeze

Development is in frozen maintenance. The December 15, 2026 original-gap closeout brings the
original 33 items to 27 PASS and 6 PARTIAL. Both supplemental Snowflake checks remain PASS and
are excluded from that count. [Closeout verification](DELIVERABLE_CLOSEOUT.md)

| Current Snowflake acceptance item | Status | Evidence or completion condition |
| --- | --- | --- |
| Complete CLI migration and idempotency | PASS | Two real passes on one connection, with unchanged fact snapshots. |
| Scheduled execution of `VALIDATE_PUBLIC_LOADS` | PASS | `SCHEDULE / SUCCEEDED`, Query ID `01c91876-020a-7a07-0014-052a0004d0d6`. Persisted quality result `PASS`, zero duplicate keys. Temporary role removed and both Task and Warehouse suspended. |

| Deliverable | Status | Evidence |
|---|---|---|
| SAMHSA discovered datasets | PASS | [Source catalog](DATA_SOURCE_INVENTORY.md) covers NSDUH, MH-CLD/MH-TEDS, TEDS, N-SUMHSS and legacy series, URS, grants, facilities, 988 and workforce routes with availability and usage notes. |
| SAMHSA downloaded datasets | PARTIAL | Acquired both CY2024 TEDS PDFs and verified the existing Virginia FY2025 URS report, NSDUH exports and 2025 N-SUMHSS profile. Complete historical and MH-CLD aggregate series remain outside the acquired evidence. |
| SAMHSA analyzed datasets | PARTIAL | Added actual Virginia TEDS discharge dispositions and URS readmissions to prior analyses. Harmonized referral, settings, demographics and multiyear outcomes remain incomplete. |
| DBHDS discovered datasets | PASS | [Source catalog](DATA_SOURCE_INVENTORY.md) covers hospitals and waitlist, CSB metrics/localities, annual and legislative reports, bed census, crisis, reform, workforce and finance. |
| DBHDS downloaded/extracted datasets | PARTIAL | Verified published reports, eight historical statewide totals and 40 official board/authority locality rows. Comparable board-level dashboard exports remain unavailable. |
| DBHDS analyzed datasets | PARTIAL | Prior TDO, system and statewide CSB trends plus locality context. Board-level service counts, capacity, waits and aligned catchment denominators remain unavailable. |
| CMS discovered datasets | PASS | 3 IPFQR CSV artifacts and official catalog pages |
| CMS downloaded datasets | PASS | 3 files with checksums in `data/manifests/download_manifest.jsonl` |
| CMS analyzed datasets | PASS | `research/studies/cms_ipfqr_study.md` |
| Actual dataset years | PASS | Verified public ranges are documented in the [source inventory](DATA_SOURCE_INVENTORY.md) and the [Virginia admissions and CSB study](../research/studies/virginia_teds_and_csb_aggregates.md). |
| Actual raw file count | PASS | Recorded preview inventory contains 3 CMS CSVs, 5 SAMHSA exports and 3 DBHDS PDFs. The later N-SUMHSS PDF is recorded separately in the Virginia study. |
| Actual ingested rows | PASS | Recorded core inventory plus 11 Virginia TEDS annual totals, 8 historical CSB totals and 2 Virginia N-SUMHSS rows. Later Snowflake readbacks are in the [test report](SNOWFLAKE_TEST_REPORT.md). |
| Warehouse tables | PASS | 10 tables in `data/warehouse/row_counts.json` |
| Research studies completed | PARTIAL | Studies 1, 2, 3 and 7 retained. [Studies 4–6](../research/studies/virginia_access_treatment_utilization.md) add official service locations, discharge dispositions and civil readmissions, and age-aligned Original Medicare utilization. Board-level access, multiyear subgroups and psychiatric-specific or cross-source comparability remain incomplete. |
| Snowflake runtime verification | PASS | Isolated real load, COPY/MERGE, Reader allow and deny, two complete CLI passes and scheduled quality success. [Runtime evidence](SNOWFLAKE_TEST_REPORT.md). |
| Power BI Desktop verification | PASS | Saved runtime at `3520676` refreshed the imported model, checked all 10 pages and exercised a slicer. The later N-SUMHSS change did not change its input tables. |
| PBIX availability | PASS | `BehavioralHealth-3520676.pbix`, 809,424 bytes, retained in the local delivery archive. SHA-256 `51c340f3272e3cdc872240659479e511521568a264758805e48b25c4650d8a07`. |
| Power BI source project availability | PASS | Tracked [PBIP, TMDL and PBIR project](../powerbi/project/README.md), plus DAX, Power Query and theme sources. Runtime report evidence is in the delivered PBIX. |
| DAX validation | PASS | Desktop reported 21,165 total, 16,129 observed, 5,036 missing and 1,531 true zeros. The slicer returned 14 matching CMS rows and 0 other-state rows. |
| Excel validation | PASS | All 16 tabs inspected in Excel Desktop. Filter, validation, native formula recalculation, chart and KPI parity verified. [Evidence](DELIVERABLE_CLOSEOUT.md#excel-desktop). |
| PDF validation | PASS | Four final repository PDFs and all 19 pages reviewed. [Evidence](DELIVERABLE_CLOSEOUT.md#final-pdfs-and-version-concordance) records final checksums, archived preview differences and agency link limits. |
| Automated tests | PASS | Saved formal data release recorded 30 passes and 17 reconciliations. [Runtime-code CI at 52bea6c](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/49606639064) passed test and real-data. |
| Automated tests failed/skipped | PASS | Both jobs completed successfully on the recorded runtime-code CI. The saved closeout does not give a separate skipped-test count. |
| GitHub Actions | PASS | [Run 49606639064](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/49606639064) passed test and real-data for `52bea6c`. The documentation-only closeout uses CI skip. |
| Latest verified commit | PASS | `52bea6c` remains the runtime CI baseline. The later workbook/report closeout has separate focused local validation. |
| Release version | PASS | [v0.2.0-preview](https://github.com/hwen020/behavioral-health-analytics-lab/releases/tag/v0.2.0-preview) is the verified published prerelease with eight assets. |
| Render deployment | PASS | Saved exact deployment `dep-dce3h25g1s2s73bhqk3g` at `c840e19` reached live on [Render Free](https://behavioral-health-analytics-lab.onrender.com). |
| HTTPS and health | PASS | Saved HTTPS home and Streamlit health endpoint both returned 200 for the accepted live service. |
| Live demo verification | PASS | Saved live checks opened 14 pages, passed the Virginia filter and reconciled TEDS, CSB and quality downloads. Both Virginia N-SUMHSS rows matched the formal extract. |
| Desktop browser verification | PASS | Recorded 14 desktop pages and public export checks. [Desktop captures](screenshots/). |
| 390px mobile verification | PASS | Recorded 390 px browser checks with no horizontal overflow. [Mobile capture](screenshots/dashboard-samhsa-dbhds-mobile-390.png). |
| Privacy audit | PARTIAL | [Available-surface audit](DELIVERABLE_CLOSEOUT.md#public-github-privacy-audit) checked reachable Git objects, 16 Release assets, 26 Actions log archives and nine public images. Deleted, unreachable or unretained external material remains outside the available evidence. |
| Known limitations | PASS | `docs/agent-engineering/BLOCKERS.md` |
