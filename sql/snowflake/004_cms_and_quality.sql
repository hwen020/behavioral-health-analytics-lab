CREATE TABLE IF NOT EXISTS CORE.FACT_STATE_QUALITY (
  record_id VARCHAR PRIMARY KEY,
  state VARCHAR NOT NULL,
  measure_id VARCHAR NOT NULL,
  measure_label VARCHAR,
  estimate NUMBER(18,6),
  national_estimate NUMBER(18,6),
  unit VARCHAR,
  direction VARCHAR,
  observation_period VARCHAR NOT NULL,
  source_id VARCHAR NOT NULL,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP(),
  FOREIGN KEY (measure_id) REFERENCES CORE.DIM_MEASURE(measure_id),
  FOREIGN KEY (source_id) REFERENCES CORE.DIM_DATA_SOURCE(source_id)
) COMMENT = 'Grain: one state/measure/reporting-period CMS aggregate.';

CREATE OR REPLACE TEMPORARY TABLE STAGING.STATE_QUALITY_DELTA
  LIKE CORE.FACT_STATE_QUALITY;

MERGE INTO CORE.FACT_STATE_QUALITY AS target
USING STAGING.STATE_QUALITY_DELTA AS source
ON target.record_id = source.record_id
WHEN MATCHED AND (
  target.estimate IS DISTINCT FROM source.estimate OR
  target.national_estimate IS DISTINCT FROM source.national_estimate OR
  target.source_id <> source.source_id
) THEN UPDATE SET
  target.state = source.state,
  target.measure_id = source.measure_id,
  target.measure_label = source.measure_label,
  target.estimate = source.estimate,
  target.national_estimate = source.national_estimate,
  target.unit = source.unit,
  target.direction = source.direction,
  target.observation_period = source.observation_period,
  target.source_id = source.source_id,
  target.loaded_at = CURRENT_TIMESTAMP()
WHEN NOT MATCHED THEN INSERT (
  record_id, state, measure_id, measure_label, estimate, national_estimate,
  unit, direction, observation_period, source_id
) VALUES (
  source.record_id, source.state, source.measure_id, source.measure_label,
  source.estimate, source.national_estimate, source.unit, source.direction,
  source.observation_period, source.source_id
);

CREATE OR REPLACE VIEW MART.VIRGINIA_CMS_BENCHMARK AS
SELECT state, measure_id, measure_label, estimate, national_estimate, unit, direction,
       observation_period, source_id,
       estimate - national_estimate AS absolute_gap,
       DIV0NULL(estimate - national_estimate, national_estimate) AS relative_gap
FROM CORE.FACT_STATE_QUALITY
WHERE state = 'VA'
QUALIFY measure_id IS NOT NULL
ORDER BY measure_id;

CREATE OR REPLACE VIEW AUDIT.QUALITY_GATE_SUMMARY AS
SELECT
  checked_at::DATE AS check_date,
  COUNT(*) AS checks_executed,
  COUNT_IF(status = 'PASS') AS checks_passed,
  COUNT_IF(status = 'FAIL') AS checks_failed,
  IFF(COUNT_IF(status = 'FAIL') = 0, 'PASS', 'FAIL') AS gate_status
FROM AUDIT.FACT_DATA_QUALITY
GROUP BY checked_at::DATE
ORDER BY check_date DESC;
