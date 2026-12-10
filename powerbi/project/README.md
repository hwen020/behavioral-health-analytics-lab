# Power BI Project Source

Open `BehavioralHealth.pbip` with a supported Power BI Desktop release. Set the
`BhaRoot` Power Query parameter to this repository root with a trailing backslash before
refresh. The model imports curated CSVs through a shared header-promotion query and imports
the two validated Original Medicare rows directly from their curated CMS JSON artifact.

This source archive provides model, DAX, M, theme, and configuration artifacts. No PBIX is fabricated.
Runtime refresh and PBIX save require Power BI Desktop; this environment reached a Windows UAC
installation boundary and therefore records those checks as blocked.

## Report page definitions

The enhanced PBIR definition includes ten pages, with data-bound visuals on nine pages.
Additional tables present dated DBHDS operational snapshots, statewide DBHDS service counts,
CMS reporting facilities, Original Medicare utilization, quality checks and official source lineage.
Demographic comparisons require compatible subgroup data. The statewide service counts
and facility inventory provide context for the CSB and services pages.

Select VA on the benchmark page, then review a single measure and reporting period at a time.
The table displays the published unit. The gap measure requires one fact row with both published
values and returns blank in a total or an ambiguous selection.
Compare the TDO table against the curated fiscal-year CSV before saving a PBIX.

## Validation boundary

- The project tests validate CSV and CMS JSON bindings, page order, visual positions and referenced model fields.
- A Power BI Desktop refresh, relationship verification, visual interaction test, and PBIX save are
  `BLOCKED` until the official Desktop installer can be approved and sufficient disk is available.
