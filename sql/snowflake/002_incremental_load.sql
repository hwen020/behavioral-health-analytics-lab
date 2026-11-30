CREATE OR REPLACE TEMPORARY TABLE STAGING.STATE_PREVALENCE_DELTA LIKE CORE.FACT_STATE_PREVALENCE;

MERGE INTO CORE.FACT_STATE_PREVALENCE AS target
USING STAGING.STATE_PREVALENCE_DELTA AS source
ON target.record_id = source.record_id
WHEN MATCHED AND (
  target.estimate IS DISTINCT FROM source.estimate OR
  target.lower_ci IS DISTINCT FROM source.lower_ci OR
  target.upper_ci IS DISTINCT FROM source.upper_ci OR
  target.source_id <> source.source_id
) THEN UPDATE SET
  target.year = source.year,
  target.state = source.state,
  target.measure_id = source.measure_id,
  target.estimate = source.estimate,
  target.lower_ci = source.lower_ci,
  target.upper_ci = source.upper_ci,
  target.national_estimate = source.national_estimate,
  target.unit = source.unit,
  target.observation_period = source.observation_period,
  target.population_group = source.population_group,
  target.source_id = source.source_id,
  target.loaded_at = CURRENT_TIMESTAMP()
WHEN NOT MATCHED THEN INSERT (
  record_id, year, state, measure_id, estimate, lower_ci, upper_ci,
  national_estimate, unit, observation_period, population_group, source_id
) VALUES (
  source.record_id, source.year, source.state, source.measure_id, source.estimate,
  source.lower_ci, source.upper_ci, source.national_estimate, source.unit,
  source.observation_period, source.population_group, source.source_id
);

CREATE OR REPLACE VIEW MART.VIRGINIA_PREVALENCE_BENCHMARK AS
WITH latest AS (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY measure_id ORDER BY year DESC) AS rn
  FROM CORE.FACT_STATE_PREVALENCE
  WHERE state = 'Virginia'
)
SELECT measure_id, year, estimate, national_estimate,
       estimate - national_estimate AS absolute_gap,
       DIV0NULL(estimate - national_estimate, national_estimate) AS relative_gap
FROM latest
WHERE rn = 1
QUALIFY estimate IS NOT NULL
ORDER BY measure_id;
