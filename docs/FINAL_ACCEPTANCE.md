# Final Acceptance — Preview Build

This acceptance table reports actual verification as of 2026-12-03. Incomplete capabilities are not
represented as passed.

The table below records historical preview checks. See
[the isolated continuation evidence](agent-engineering/CONTINUATION_2026-12-08.md) for current
test results, the distinction between recorded and present artifacts, and outstanding original
acceptance criteria.

For current Snowflake runtime results and the outstanding automation gate, see the
[Snowflake test report](SNOWFLAKE_TEST_REPORT.md). The table below remains the dated preview baseline.

| Deliverable | Status | Evidence |
|---|---|---|
| SAMHSA discovered datasets | PARTIAL | 4 report products plus official Data Tools route in `config/datasets.yml` |
| SAMHSA downloaded datasets | PARTIAL | 5 official Data Tools CSV exports; main-report assets remain WAF-blocked |
| SAMHSA analyzed datasets | PARTIAL | NSDUH AMI, SMI, and MDE state/national aggregate estimates |
| DBHDS discovered datasets | PARTIAL | Dashboards, FY2024/FY2025 annual reports, and Bed Census report |
| DBHDS downloaded/extracted datasets | PARTIAL | 3 static PDFs and 20 page-cited aggregate rows |
| DBHDS analyzed datasets | PARTIAL | TDO operations, FY2024/FY2025 service counts, and dated capacity snapshots |
| CMS discovered datasets | PASS | 3 IPFQR CSV artifacts and official catalog pages |
| CMS downloaded datasets | PASS | 3 files with checksums in `data/manifests/download_manifest.jsonl` |
| CMS analyzed datasets | PASS | `research/studies/cms_ipfqr_study.md` |
| Actual dataset years | PASS | NSDUH 2023–2024 plus historical national series; DBHDS FY2015–FY2025; CMS 2022–2025 |
| Actual raw file count | PASS | 3 CMS CSV, 5 NSDUH exports, and 3 DBHDS PDFs persisted locally |
| Actual ingested rows | PASS | 181 NSDUH, 14 state-system, 10 TDO, 6 snapshots, 21,165 CMS facility, 728 CMS state, 1,411 facilities |
| Warehouse tables | PASS | 10 tables in `data/warehouse/row_counts.json` |
| Research studies completed | PARTIAL | Studies 1, 2, 3, and 7; remaining studies lack required legal inputs |
| Snowflake runtime verification | BLOCKED | No configured account; `sql/snowflake/` provided |
| Power BI Desktop verification | BLOCKED | Microsoft installer reached required Windows UAC |
| PBIX availability | NOT_APPLICABLE | No PBIX fabricated |
| Power BI source project availability | PARTIAL | `powerbi/project/`, DAX, M, and theme sources |
| DAX validation | PARTIAL | Static source validation only; Desktop runtime unavailable |
| Excel validation | PASS | Automated workbook/tab validation |
| PDF validation | PASS | Four generated nonempty PDFs |
| Automated tests | PASS | Last recorded preview suite had 26 passing tests; 17 historical reconciliation checks |
| GitHub Actions | PASS | https://github.com/hwen020/behavioral-health-analytics-lab/actions |
| Latest verified commit | PASS | Final tagged commit on `main`; exact SHA and CI link are recorded in `CI_HISTORY.csv` |
| Release version | PASS | `v0.2.0-preview` with 8 assets; honest preview because blocked inputs/runtime integrations remain |
| Render deployment | PASS | `https://behavioral-health-analytics-lab.onrender.com` |
| HTTPS and health | PASS | HTTPS home and `/_stcore/health` both returned 200 |
| Live demo verification | PASS | Real browser rendered Executive and CMS Quality pages |
| Desktop browser verification | PASS | Desktop screenshot saved under `docs/screenshots/` |
| 390px mobile verification | PASS | 390px capture; no horizontal overflow |
| Privacy audit | PASS | Secret-pattern scan and email scan passed |
| Known limitations | PASS | `docs/agent-engineering/BLOCKERS.md` |
