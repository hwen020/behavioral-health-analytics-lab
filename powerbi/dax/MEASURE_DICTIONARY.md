# DAX Measure Dictionary

| Measure | Definition | Unit | Missing handling |
|---|---|---|---|
| Valid Facility Count | Distinct CMS facilities in the current filter context | facilities | Blank is shown when no rows are present |
| Observed Quality Rows | Nonblank facility-measure score rows | observations | Not suppressed or imputed |
| Unavailable Quality Rows | Facility-measure rows whose official score is blank/unavailable | observations | Retained as unavailable |
| Reporting Completeness | Observed quality rows divided by all facility-measure rows | percent | Blank when denominator is zero |
| State Estimate | Average of official state aggregate values in the current valid filter | published unit | Not averaged across unlike measures |
| National Estimate | Average of official national value for the current valid measure | published unit | Blank if no aligned national value |
| Absolute Benchmark Gap | State estimate minus aligned national estimate | published unit | Requires one compatible measure/period context |
| Relative Benchmark Gap | Absolute gap divided by national estimate | percent | Blank if national estimate is zero or absent |

Operational occupancy, bed availability, waitlist, CSB performance, and prevalence DAX remain
unavailable until corresponding legal aggregate tables are ingested. They are not represented as
values in the current preview model.
