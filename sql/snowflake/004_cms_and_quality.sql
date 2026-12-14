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

CREATE OR REPLACE VIEW MART.VIRGINIA_CMS_BENCHMARK AS
SELECT state, measure_id, measure_label, estimate, national_estimate, unit, direction,
       observation_period, source_id,
       estimate - national_estimate AS absolute_gap,
       DIV0NULL(estimate - national_estimate, national_estimate) AS relative_gap
FROM CORE.FACT_STATE_QUALITY
WHERE state = 'VA' AND measure_id IS NOT NULL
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
