# Virginia community access, treatment episodes and utilization

## Study 4 — Community service accessibility

The official DBHDS directory lists 40 community services boards and behavioral health authorities
with places served. The [directory extract](../../data/curated/virginia_csb_official_directory_20261215.csv)
retains the agency's locality wording. It omits telephone numbers. Several boards list multiple
places, including combinations of independent cities, counties and towns. The directory provides
institutional geography for the [Virginia N-SUMHSS facility profile](virginia_nsumhss_2025.md).
It supplies neither effective-dated GIS boundaries nor resident-population denominators.
The profile's 309 mental health facilities and 383 substance use facilities describe separate
survey categories with possible overlap. Service availability and telehealth responses describe
the reporting facilities. Board-level service volumes, capacity, waiting time, travel time and
urban/rural access comparisons require additional compatible evidence.
[DBHDS official Locations Served table](https://dbhds.virginia.gov/developmental-services/training-centers/)

## Study 5 — Treatment episodes and outcomes

SAMHSA reported **14,774 Virginia substance use treatment discharge episodes** for patients aged
12 or older in CY2024. The independent annual report's Table E-7 gives the same discharge count,
1.1% of reported discharges across included jurisdictions, and a population rate of 195 per
100,000. Tables 19.3a and 19.3b resolve the reasons. The seven counts sum to the published
denominator and all seven count-based percentages reproduce the published one-decimal values.
Independent rounding can make the displayed percentages sum to 100.1%. [Annual report, PDF p.87](https://www.samhsa.gov/data/sites/default/files/reports/rpt57179/2024-teds-annual-report.pdf#page=87)
· [Detailed tables, PDF pp.764 and 766](https://www.samhsa.gov/data/sites/default/files/reports/rpt57364/2024-teds-annual-detailed-tables.pdf#page=764)

| Published discharge reason | Episodes | Published share |
| --- | ---: | ---: |
| Completed | 4,962 | 33.6% |
| Transferred | 28 | 0.2% |
| Dropped out | 23 | 0.2% |
| Terminated | 5,033 | 34.1% |
| Incarcerated | 499 | 3.4% |
| Death | 64 | 0.4% |
| Other | 4,165 | 28.2% |

The [discharge extract](../../data/curated/virginia_teds_discharge_reasons_2024.csv) uses aggregate
tables received and processed through November 5, 2025. A person may have multiple episodes.
The separate Virginia [admission trend](virginia_teds_and_csb_aggregates.md) uses admission events
and a different reporting cohort. Dividing these discharges or completions by annual admissions
would yield an invalid cohort completion rate. The TEDS counts are descriptive published
administrative aggregates. They require no survey-weight calculation.

Virginia FY2025 URS separately reports civil state psychiatric hospital readmissions of
**228 / 2,614 (8.7%) at 30 days** and **552 / 2,614 (21.1%) at 180 days**. Each rate was checked
against its published discharge denominator. These are psychiatric hospital measures, with
different populations and periods from TEDS. The URS State General Data Notes report that some
community providers missed May and June admissions during the FY2025 transition. These estimates
support a narrow outcome description. Referral, treatment-setting and demographic analyses
across multiple comparable years remain open. [Virginia URS pages 29–30 and 40](https://www.samhsa.gov/data/sites/default/files/reports/rpt57241/Virginia.pdf#page=29)
· [URS extract](../../data/curated/virginia_urs_civil_readmissions_fy2025.csv)

## Study 6 — Original Medicare inpatient utilization

The [CMS extract](../../data/curated/original_medicare_inpatient_2024_comparison.csv) matches
CY2024 geography and age strata using the same Original Medicare public-use definition on both
sides. Covered stays include all-cause inpatient care. The denominator is the Original Medicare
beneficiary count, excluding Medicare Advantage under the dataset's eligibility rules. Age-specific
rates describe strata and should not be presented as age-standardized all-age rates.
[CMS dataset and methodology](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county)

| Age band | Virginia beneficiaries | National beneficiaries | Virginia stays per 1,000 | National stays per 1,000 |
| --- | ---: | ---: | ---: | ---: |
| All ages | 878,101 | 27,732,177 | 207.24 | 224.84 |
| Under 65 | 55,057 | 2,526,927 | 258.46 | 272.46 |
| 65+ | 823,044 | 25,205,250 | 203.81 | 220.07 |

The age-level beneficiary counts reconcile to the all-age total in both geographies. The
published Virginia all-age rate is 17.60 covered stays per 1,000 Original Medicare beneficiaries
below the national rate. All-cause rates and geographically standardized inpatient spending
provide healthcare-use context. The verified fields lack a psychiatric-only utilization measure.
Cross-source associations with NSDUH respondents or DBHDS service populations require matched
denominators and comparable measure definitions.

![Two independent panels showing published TEDS discharge reasons and Original Medicare covered inpatient stays](figures/virginia-discharge-and-medicare-2024.png)

[Official URLs, raw-file sizes, SHA-256 checksums and extraction locators](../../data/manifests/partial_acceptance_sources_20261215.json)

[Dataset guide and lineage](../../docs/DATASET_GUIDE.md)
