# Methodology

## Data grains

- NSDUH and other survey estimates: published geographic, year, measure, and population definitions.
- MH-CLD: reported client/service observations; not population prevalence.
- TEDS admissions and discharges: treatment events; not independently matched people.
- N-SUMHSS and facility tables: facility/service observations.
- CMS IPF quality: facility/measure/reporting-period observations.
- DBHDS operational data: explicitly labeled snapshots unless a validated continuous time series exists.

## Missing and suppressed values

Suppressed values are parsed as missing and are never converted to zero. A true zero is retained only
when explicitly present in the official source. Aggregates with too few observations are not
back-calculated.

## Survey estimates

Complex-survey state estimates use official published point estimates and uncertainty bounds when
available. Simple bootstrap confidence intervals are not substituted for survey-design variance.

## Cross-source comparison

Comparisons require compatible geography, reporting period, unit, denominator, and population.
Correlations are descriptive and are not interpreted as causal.
