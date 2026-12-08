# Isolated worktree continuation

## Resumed verification at `8ddbaa2`

The prepared project interpreter rebuilt the standard workbook, four PDFs, CMS study and
ten-table DuckDB warehouse from the existing curated public aggregates. Reconciliation passed
17 checks with zero failures. The first full pytest run passed 27 tests and failed one workbook
consistency test. The chart anchor had widened the worksheet's reported data range and the
consistency test expected statewide service counts on the CSB sheet. The workbook now keeps
the chart outside the data range, and the test reconciles statewide counts on State System
Performance. CSB Performance continues to disclose the missing CSB-level inputs.

The final pytest run passed 30 tests with five PyMuPDF SWIG deprecation warnings.
Ruff and the local privacy pattern scan passed. The PDF test regenerates all four documents in
a temporary directory, confirms that extracted text stays inside page boundaries, checks the
one-page executive brief and verifies the official NSDUH link annotation. This covers PDF
structure and text placement. Full visual sign-off and complete study coverage are pending.
Desktop Excel recalculation and chart interaction remain unverified.

The CMS study generator now derives the Study 7 coverage tables from the curated facility file,
so a normal build retains the geographic and measure-specific findings. It reports 5,036
unavailable numeric scores, zero duplicate record IDs and four distinct reporting windows.
The build manifest records the warehouse with a repository-relative path.

CMS's public documentation confirms a 2024 Original Medicare release and suppression of counts
under 11. The shell request to `https://data.cms.gov/data.json` failed before HTTP with
Windows socket error 10013. Study 6 still needs a verified aggregate artifact and a denominator
review before any analysis. See the [CMS dataset page](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county),
[2024 release dictionary](https://data.cms.gov/sites/default/files/2026-05/267755af-8e26-4bcd-a3ea-fef41c96b7fc/2014-2024%20Original%20Medicare%20Geographic%20Variation%20Data%20Dictionary.pdf#page=14)
and [methodology](https://data.cms.gov/sites/default/files/2026-05/Original%20Medicare%20Geographic%20Variation%20Public%20Use%20File%20Methods%20Paper.pdf).

Remaining local deliverables include Power BI report page definitions and fuller report
coverage for the verified studies. Blocked acceptance items include approved CSB and treatment
episode aggregates, the CMS utilization artifact, Snowflake runtime credentials, official
Power BI Desktop installation with administrator approval and disk capacity, and desktop
workbook validation. Final external privacy and browser verification and full release acceptance
are pending. No external changes were made.

All six Power BI model partitions now import through the same CSV header promotion query.
Source validation checks each TMDL field binding against its curated CSV header. The Power BI
Desktop engine did not run. The generated PDFs contain 15 research, two architecture, one
executive brief and one Virginia case study page.

## Earlier isolated checkpoint

The detached checkout started at `8ddbaa2`. The latest passing CI record on disk is run
`47231664258` for `a0a7c9edf5de0e54dc7c520a390dfe7c05b486a6`. Four subsequent commits update
checkpoint notes, dashboard click targets, dashboard testing and manual CI dispatch. The
pre-existing untracked attempt marker was empty. There was no new commit or external write.

## Acceptance evidence

| Check | Result | Evidence |
|---|---|---|
| Source inventory | PASS for the resumed scope | 21 entries in [the source inventory](../DATA_SOURCE_INVENTORY.md). All 11 analyzed-artifact checksum and size pairs match the acquisition manifests. The raw files are absent here, so their bytes could not be rehashed. |
| Curated observations | PASS locally | CSV counts were 21,165 facility-measure observations, 728 CMS state-measure rows, 1,411 facilities, 181 NSDUH estimates, 14 DBHDS system metrics, 10 TDO years and 6 snapshots. |
| Warehouse and reconciliation | PASS on fresh isolated build | A separate Python 3.11 environment installed the pinned requirements. `python -m scripts.build_from_curated` rebuilt the DuckDB warehouse and reports, and `python -m scripts.validate_outputs` independently confirmed 17 passing reconciliation checks and zero failures. |
| Dashboard | PASS on selected local tests | AppTest rendered all 14 pages and exercised the Mental Health Needs filter. The first run on Streamlit 1.30.0 hit a formatted-selectbox serialization error between pages. Each page now starts from a fresh dashboard session and asserts read-only controls on that page. |
| Workbook | PARTIAL | The saved preview passes its tab check. The separately generated `deliverables/behavioral-health-analysis-workbook-continuation.xlsx` passed ZIP integrity and contains 16 Excel tables, 16 formula cells, benchmark selection validation, source links and a TDO chart. CSB and treatment-episode sheets report the missing inputs. Desktop Excel recalculation and rendering have not been exercised. |
| PDFs | PARTIAL | The four existing PDFs passed header and minimum-size checks. ReportLab and PyMuPDF are unavailable for a fresh build and content validation. |
| Privacy | PASS for local pattern scan | `python scripts/privacy_scan.py` passed. This check covers configured patterns in the worktree. |
| CI, release and public deployment | Preview independently checked | On December 8, GitHub reported two successful CI runs for checkpoint `8ddbaa2`: [47242349748](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/47242349748) and [47241166249](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/47241166249). The [published prerelease](https://github.com/hwen020/behavioral-health-analytics-lab/releases/tag/v0.2.0-preview) remains available. The [Render health endpoint](https://behavioral-health-analytics-lab.onrender.com/_stcore/health) returned HTTP 200 after the first request timed out. CI runs cover the checkpoint commit. Browser interaction and the isolated worktree changes require separate validation. |
| Governance study | PASS for single-release coverage analysis | Recomputed 5,036 unavailable numeric scores, zero duplicate record IDs and four distinct measure windows from curated CMS IPFQR. [Study 7](../../research/studies/cms_ipfqr_study.md) includes geographic and measure-specific counts. |

The selected dashboard, real-data, deliverable, CMS transformation, quality and Snowflake
deployment-script test files passed 18 tests, with one Plotly/NumPy deprecation warning.
After adding the workbook selector, all three deliverable tests passed again. These tests used the
available Anaconda environment. The full pinned suite and Snowflake runtime remain unverified.

## Remaining acceptance work

- For future local verification, install the pinned dependencies, build from curated inputs and
  then run pytest. Three reconciliation or parity tests need the generated DuckDB database and
  fail if pytest runs before the build. The original Anaconda run also lacked required packages.
- Studies 4–6 need verified public CSB catchments and service/access measures, aggregate
  TEDS or equivalent outcomes, and comparable Original Medicare utilization measures. The DBHDS
  CSB page describes its data coverage and links to a government embed. An approved export is
  still needed. Preserve the recorded SAMHSA 403 boundary. The CMS geographic variation release
  is now in the source inventory and awaits artifact and measure validation.
- Workbook and research acceptance still require verification of supported formulas, report
  presentation and the final set of studies. Power BI report page definitions remain incomplete
  beyond the model sources. Desktop open, refresh, interactions and PBIX export require the official
  Power BI Desktop installation, historically blocked at UAC with disk constraints recorded.
- Snowflake requires an authorized account and connection configuration for runtime verification.
  Source or DuckDB coverage does not satisfy that acceptance item.
- Full release, privacy audit of external surfaces and live browser verification remain beyond the
  local continuation. Repository visibility, publishing, deployment and external writes are
  outside the current authorization.
