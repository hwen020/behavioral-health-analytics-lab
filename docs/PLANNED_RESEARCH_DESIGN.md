# Research continuation design / 后续研究设计

**Planned / Not Implemented.** Project remains frozen at 27 PASS and 6 PARTIAL of 33, with
two separately passing Snowflake gates. Designs require a new maintenance decision and
documented legal source evidence.

| Partial acceptance | Actual work and limiting evidence | Future resolution |
| --- | --- | --- |
| SAMHSA downloaded datasets | Recorded NSDUH exports, TEDS 2024 PDF pair, Virginia 2025 URS and N-SUMHSS profile. Some direct client calls encountered HTTP 403 and several comparable historical extracts are absent. | Existing browser session and public official download, approved SAMHSA aggregate export or official publication. Preserve annual version, exact URLs, dictionary, hash and release period. No restricted records or fees assumed. |
| SAMHSA analyzed datasets | Existing TEDS 14,774 discharge denominator and seven reasons, 2025 URS civil readmissions and published NSDUH measures. Missing harmonized demographic/referral/settings year series. | Validate aggregate variable crosswalk and disclosure rules first. Extend Study 5 only for comparable reporting years. |
| DBHDS downloaded/extracted datasets | Static annual/legislative PDFs, Census and directory obtained. Government Cloud dashboard bulk access remains unverified. | Public static board-level tables, documented dashboard export, or explicitly approved agency disclosure. Current directory supplies locations but no effective-date history. |
| DBHDS analyzed datasets | TDO, statewide operations, available dated snapshots and eight historical statewide CSB totals are real. No validated board-level need, waits or capacity by comparable catchment and period. | Obtain Study 4 input set and reconcile eligible geography and measures before adding regional rates. |
| Research studies completed | Studies 1/2/3/7 verified; Studies 4–6 have separate real results but do not answer all questions. | Apply the designs below per study; retain published limitations. |
| Privacy audit | Reachable Git, 16 release assets, 26 log archives and public screenshots reviewed. Deleted, unreachable and expired material cannot be represented as inspected. | Reconcile the manifest against a legitimately retained export. Owner approval is necessary before recovering private surfaces or remediating published secrets. Record expiry and unavailable evidence separately. No history rewrite is in this design. |

## Study 4 — Community access

- **Purpose and existing evidence.** Compare community mental health and substance-use service
  coverage by geography, including telehealth and rural/urban context. Existing DBHDS directory
  has 40 boards/authorities, statewide historical totals and a documented dashboard route.
  N-SUMHSS supplies two Virginia statewide service groups.
- **Needed data.** Effective-dated locality FIPS–CSB membership, board-year-service counts,
  available service capacity or waiting metrics, eligibility and reporting coverage, and compatible
  public resident populations. Travel time requires independent routing inputs. The directory
  alone cannot resolve overlap, historical assignment, residence vs service location or denominators.
- **Planned ETL and model.** Hash official artifacts; preserve source geography and dates; resolve
  FIPS via official crosswalk; validate participating boards and disjoint resident populations.
  Stage a proposed `bridge_csb_locality(csb_id, locality_fips, valid_from, valid_to, source_id)`
  and `fact_csb_access(csb_id, fiscal_year, service_code, numerator, eligible_population,
  unit, coverage_flag, source_id)`. Reject ambiguous assignments from denominator aggregation.
- **Planned statistics and delivery.** Aggregate per eligible person within year, then calculate
  `1000 * numerator / NULLIF(eligible_population, 0)` only for compatible units and complete
  coverage. Label facility counts as service presence. In Power BI map and slicer, Streamlit CSB
  view, Excel CSB tab and study PDF, distinguish unmatched or suppressed geography and display
  source coverage. Acceptance requires audited joins, no double counting, documented suppression
  and reconciliation to any available published totals. Core tables stay isolated until accepted.

## Study 5 — Treatment episodes and outcomes

- **Purpose and evidence.** Assess reporting episodes, treatment setting, referral, discharge
  reasons, completion and demographic trends. Virginia 2024 TEDS reasons and FY2025 URS civil
  readmissions are verified separately, with published denominators. A national/state report
  route exists but it does not establish a linked cohort or harmonized historical detail.
- **Needed data and acquisition.** Public TEDS-A and TEDS-D aggregate state/year/service/referral/
  age/sex cells, discharge reason and eligible reported denominator, optional reporting flags and
  codebook. Consider official MH-CLD report crosstabs as a separate population. Use agency reports
  or authorized aggregate tools; restrict microdata under existing project policy.
- **Planned model and stats.** Separate event domains in `fact_treatment_event_aggregate` keyed by
  source/year/state/event_type/stratum/service/measure. Preserve unknown and suppression.
  Completion share = reported eligible discharge episodes with reason completed divided by all
  eligible discharge episodes in the *same* source and stratum. Decline comparison when field
  definitions or reporting coverage shift. Admin counts do not require survey weights; published
  survey estimates do. Never divide discharge completions by admissions from unrelated cohorts.
- **Planned delivery and acceptance.** Power BI treatment page, Streamlit Treatment Episodes,
  Excel and PDF would add separate event views with denominator labels. Verify count sums against
  official totals, rounded percentages within publication tolerance, stable identifiers, and
  any missing categorical totals or state exclusions. Require no privacy suppression reversal.

## Study 6 — Utilization and system indicators

- **Purpose and evidence.** Compare like-for-like geographic utilization and spending, and assess
  whether cross-source indicators are comparable. The archived CY2024 CMS API provided Virginia
  and national Original Medicare covered inpatient stays/days and standardized payments for three
  age strata. Rates are all-cause and are already normalized to CMS beneficiaries.
- **Needed data.** Psychiatric-specific covered events, precise beneficiary eligibility, period,
  age, geographic scope, suppression flags and risk-adjustment method where applicable. A
  single comparable public CMS population may support a separate geographic series. NSDUH survey
  respondents and DBHDS service counts do not share the CMS denominator.
- **Planned model and stats.** Stage `fact_utilization(geography_id, year, age_band, population_id,
  measure_id, event_count, eligible_count, published_rate, unit, coverage_flag, source_id)`.
  Compare identical published measure definitions; derive rates only with documented event counts
  and eligible denominators. If age-standardizing, apply a declared reference weighting to
  complete strata and retain raw rates. Missing/suppressed stays remain null. Do not infer event
  counts by reversing rounded rates. Report relative differences only for nonzero reference rates.
- **Planned presentation and acceptance.** Add filters by eligibility and age in Power BI,
  Streamlit and the Excel benchmark, plus clearly labeled methods in the PDF. Accept only source
  reconciliations, correct geographic/risk context, stable age coverage and distinct units.
  Evaluate cross-source associations only after matching definitions; no causal conclusions.

All three designs rely on public, redistributable aggregates or explicit source-owner approval.
Payment, restricted data use, permissions and cloud changes require separate authorization as
applicable. No such access, cost or implementation is implied by this design.
