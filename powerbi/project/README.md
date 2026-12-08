# Power BI Project Source

Open `BehavioralHealth.pbip` with a supported Power BI Desktop release. Set the
`BhaRoot` Power Query parameter to this repository root with a trailing backslash before
refresh. The model imports the curated CSVs through a shared query that promotes their header
rows to the named columns used by the model.

This source archive provides model, DAX, M, theme, and configuration artifacts. No PBIX is fabricated.
Runtime refresh and PBIX save require Power BI Desktop; this environment reached a Windows UAC
installation boundary and therefore records those checks as blocked.

## Report page definitions

The preview semantic model supports:

1. Executive Overview
2. Virginia Quality Benchmark
3. Facility Detail
4. Measure Dictionary
5. Data Quality and Source Lineage
6. Source Catalog

Pages for state hospital operations, waitlist, CSB performance, prevalence, treatment episodes, and
access remain source-not-available in the preview. They must not be populated with CMS quality data.

## Validation boundary

- TMDL, M, DAX, theme, and PBIP source files can be source-reviewed.
- A Power BI Desktop refresh, relationship verification, visual interaction test, and PBIX save are
  `BLOCKED` until the official Desktop installer can be approved and sufficient disk is available.
