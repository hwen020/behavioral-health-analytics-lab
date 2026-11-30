# Final Acceptance — Preview Build

This acceptance table reports actual verification as of 2026-11-30. Incomplete capabilities are not
represented as passed.

| Deliverable | Status | Evidence |
|---|---|---|
| SAMHSA discovered datasets | PARTIAL | 4 official products in `config/datasets.yml` and source inventory |
| SAMHSA downloaded datasets | BLOCKED | `data/manifests/samhsa_browser_downloads.jsonl`; AWS WAF challenge |
| SAMHSA analyzed datasets | BLOCKED | No valid SAMHSA artifact persisted |
| DBHDS discovered datasets | PARTIAL | Census/waitlist and CSB dashboard official pages verified |
| DBHDS downloaded/extracted datasets | BLOCKED | No public bulk export or REST endpoint discovered |
| DBHDS analyzed datasets | BLOCKED | No validated DBHDS aggregate |
| CMS discovered datasets | PASS | 3 IPFQR CSV artifacts and official catalog pages |
| CMS downloaded datasets | PASS | 3 files with checksums in `data/manifests/download_manifest.jsonl` |
| CMS analyzed datasets | PASS | `research/studies/cms_ipfqr_study.md` |
| Actual dataset years | PASS | 2022–2025 CMS measure windows; 2026-11-12 catalog release |
| Actual raw file count | PASS | 3 CMS CSV files persisted locally and excluded from Git |
| Actual ingested rows | PASS | 21,165 facility-measure, 728 state-measure, 1,411 facilities |
| Warehouse tables | PASS | 7 tables in `data/warehouse/row_counts.json` |
| Research studies completed | PARTIAL | Study 3 and Study 7; remaining studies lack required legal inputs |
| Snowflake runtime verification | BLOCKED | No configured account; `sql/snowflake/` provided |
| Power BI Desktop verification | BLOCKED | Microsoft installer reached required Windows UAC |
| PBIX availability | NOT_APPLICABLE | No PBIX fabricated |
| Power BI source project availability | PARTIAL | `powerbi/project/`, DAX, M, and theme sources |
| DAX validation | PARTIAL | Static source validation only; Desktop runtime unavailable |
| Excel validation | PASS | Automated workbook/tab validation |
| PDF validation | PASS | Four generated nonempty PDFs |
| Automated tests | PASS | 11 passed, 0 failed |
| GitHub Actions | PASS | https://github.com/hwen020/behavioral-health-analytics-lab/actions |
| Latest verified commit | PASS | Final tagged commit on `main`; exact SHA and CI link are recorded in `CI_HISTORY.csv` |
| Release version | PASS | `v0.1.0-preview` (honest preview because blocked inputs/runtime integrations remain) |
| Render deployment | PASS | `https://behavioral-health-analytics-lab.onrender.com` |
| HTTPS and health | PASS | HTTPS home and `/_stcore/health` both returned 200 |
| Live demo verification | PASS | Real browser rendered Executive and CMS Quality pages |
| Desktop browser verification | PASS | Desktop screenshot saved under `docs/screenshots/` |
| 390px mobile verification | PASS | 390px capture; no horizontal overflow |
| Privacy audit | PASS | Secret-pattern scan and email scan passed |
| Known limitations | PASS | `docs/agent-engineering/BLOCKERS.md` |
