# Original acceptance gap closeout

## Excel Desktop

The final workbook was opened read-only in Excel Desktop 16.0. All 16 tabs were activated and
captured. Each had a native table with filter controls. Virginia Overview exposed its
conditional-format rule, State Hospital Capacity rendered the native TDO chart, Data Sources
exposed 22 hyperlinks, and National Benchmark used native formulas and list validation.

Filtering CMS Quality to HBIPS-2 reduced the visible count from 21,165 to 1,411, and clearing
the filter restored 21,165. In National Benchmark, selecting Hours of seclusion use recalculated
the gap from 0.36 to 0.32 per 1,000 patient-hours. Restoring the original selection returned 0.36.
One read-only DuckDB query over the curated CMS input and the workbook inspection both returned
21,165 total, 16,129 observed, 5,036 missing and 1,531 genuine zeros. The recorded Power BI and
Snowflake IPF checks had the same counts.

The CSB and treatment tabs previously showed availability placeholders. They now contain the
verified statewide historical CSB totals and the published 2024 Virginia TEDS discharge reasons,
with their scope and source links visible. Table headers wrap, benchmark measure labels wrap,
and the TDO chart sits under the ten-row table with visible units and year ticks. The final
chart-only review followed the full workbook session. The raw evidence and interaction records
are retained in protected folders named `excel-desktop-closeout-20261215T223202Z`,
`excel-desktop-fixed-20261215T223833Z` and `excel-final-axis-20261215T224257Z`.
The delivered workbook read back with SHA-256
`4129b2985073561fb672dc1ceae5c5682057ee9e93fb8c292223b4851c17a666`.

[Annotated selector capture](screenshots/deliverable-closeout/excel-benchmark.png) ·
[Annotated native chart](screenshots/deliverable-closeout/excel-tdo-chart.png) ·
[Final workbook](../deliverables/behavioral-health-analysis-workbook.xlsx)

## Final PDFs and version concordance

| Report | Final pages reviewed | Historical v0.2.0-preview pages | Final SHA-256 |
| --- | ---: | ---: | --- |
| [Management Executive Brief](../reports/management-executive-brief.pdf) | 1 | 1 | `161cd30b23d610a785beed8926454e4a3ed637857f22e7dd3e50698b607b7153` |
| [Behavioral Health Research Report](../reports/behavioral-health-research-report.pdf) | 15 | 12 | `772c91bc621322947135aa5c370183f94b588353bae2576cc7e352b7f773b4ee` |
| [Data and Systems Architecture Report](../reports/data-systems-architecture-report.pdf) | 2 | 2 | `6ecdeb45fc159b35109d1afe722ad4629b87c91b9cfe6b0af5e456da4a125e02` |
| [Virginia Behavioral Health Case Study](../reports/virginia-behavioral-health-case-study.pdf) | 1 | 1 | `c78d8aff72fe79ac3c01923fca71a0e8ee980d4cf35f2fdec2d719c39a7e3979` |

All 19 final pages rendered and were inspected. Every extracted word remained inside its page.
The research report now displays estimates and differences to two decimal places, includes the
updated findings and preserves the study limitations. The reports and workbook exposed 23
distinct official HTTP destinations. Thirteen responded successfully to the range check. Ten
SAMHSA destinations returned HTTP 403 to that client. The official full-download request for
both TEDS PDFs succeeded, and an existing local Virginia URS PDF was verified. The other 403
results remain recorded as client access limits. The final documents are delivered on `main`.
All four inspected historical Release PDFs differ by hash, and their original assets remain
available under the preview tag. Page renders, checked links and checksums precede publication
and are retained in protected folder `partial-closeout-20261215-reports`.

## Public GitHub privacy audit

The authenticated account retrieved both Releases and all 16 assets, and downloaded all 26
enumerated Actions log archives. The API returned zero PRs and zero listed build artifacts.
The local walk covered 26 reachable commits, 347 Git blobs and nine distinct public image blobs
before this closeout. The audit inspected text, commit metadata, PDF text/links and ZIP members,
and visually reviewed the public screenshots. The example password field was empty in reachable
content. PDF email-shaped candidates in raw bytes were absent from the rendered text and link
targets. No confirmed credential, private email or patient-level record was identified within
this reviewed scope. The source manifest limits public output to curated aggregates, omits
directory contact information and keeps source archives local. [Source use notes](../DATA_LICENSES.md)

Deleted or expired artifacts, unreachable objects, and external records absent from the current
account view cannot be reconstructed from these APIs. The privacy row remains PARTIAL with that
scope limit. No Git history or Release asset was altered to perform this audit. Protected
`partial-closeout-privacy-readback.json` records candidate categories and surface coverage.

## Targeted verification and maintenance

The first focused test run found two stale assertions that expected a CSB placeholder. Those
assertions now verify the sourced workbook content and its geographic limitation. The seven
affected deliverable tests and targeted Ruff passed. The study additions are report and workbook
inputs. Core DuckDB schema, Snowflake, Power BI, Streamlit and Render were outside the change set.
Prior runtime verification remains in the [final acceptance matrix](FINAL_ACCEPTANCE.md).
