CREATE TABLE IF NOT EXISTS CORE.FACT_STATE_SYSTEM_PERFORMANCE (
  record_id VARCHAR PRIMARY KEY,
  fiscal_year NUMBER(4,0) NOT NULL,
  metric_id VARCHAR NOT NULL,
  metric_label VARCHAR NOT NULL,
  value NUMBER(18,6),
  unit VARCHAR,
  population VARCHAR,
  service_category VARCHAR,
  report_page NUMBER(6,0),
  source_id VARCHAR NOT NULL,
  source_url VARCHAR NOT NULL,
  verification_note VARCHAR,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP()
) COMMENT = 'Grain: one DBHDS report/fiscal-year/metric client-service aggregate.';

CREATE TABLE IF NOT EXISTS CORE.FACT_TDO_ADMISSIONS (
  record_id VARCHAR PRIMARY KEY,
  fiscal_year NUMBER(4,0) NOT NULL,
  average_daily_evaluations NUMBER(18,6),
  average_daily_executed_tdos NUMBER(18,6),
  average_daily_state_hospital_tdo_admissions NUMBER(18,6),
  total_evaluations NUMBER(18,0),
  total_tdos_executed NUMBER(18,0),
  total_state_hospital_tdo_admissions NUMBER(18,0),
  percent_evaluations_resulting_in_tdos NUMBER(10,6),
  estimated_percent_tdo_admits_private_community NUMBER(10,6),
  percent_tdo_admits_state_hospitals NUMBER(10,6),
  report_page NUMBER(6,0),
  source_id VARCHAR NOT NULL,
  source_url VARCHAR NOT NULL,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP()
) COMMENT = 'Grain: one DBHDS fiscal-year TDO evaluation/admission aggregate.';

CREATE TABLE IF NOT EXISTS CORE.FACT_DBHDS_OPERATIONAL_SNAPSHOT (
  record_id VARCHAR PRIMARY KEY,
  as_of_date DATE NOT NULL,
  metric_id VARCHAR NOT NULL,
  metric_label VARCHAR NOT NULL,
  value NUMBER(18,6),
  unit VARCHAR,
  scope VARCHAR,
  report_page NUMBER(6,0),
  source_id VARCHAR NOT NULL,
  source_url VARCHAR NOT NULL,
  verification_note VARCHAR,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP()
) COMMENT = 'Grain: one dated DBHDS operational snapshot/metric; not a time series.';

CREATE OR REPLACE VIEW MART.VIRGINIA_SYSTEM_SERVICE_RECIPIENTS AS
SELECT fiscal_year, metric_id, metric_label, value, unit, population,
       service_category, report_page, source_id, source_url
FROM CORE.FACT_STATE_SYSTEM_PERFORMANCE
WHERE metric_id IN (
  'dbhds_unduplicated_people',
  'dbhds_csb_unduplicated_people',
  'dbhds_state_facility_people'
)
QUALIFY ROW_NUMBER() OVER (PARTITION BY fiscal_year, metric_id ORDER BY loaded_at DESC) = 1
ORDER BY fiscal_year, metric_id;

CREATE OR REPLACE VIEW MART.VIRGINIA_TDO_OPERATIONS AS
SELECT fiscal_year,
       average_daily_evaluations,
       average_daily_executed_tdos,
       average_daily_state_hospital_tdo_admissions,
       total_evaluations,
       total_tdos_executed,
       total_state_hospital_tdo_admissions,
       percent_evaluations_resulting_in_tdos,
       estimated_percent_tdo_admits_private_community,
       percent_tdo_admits_state_hospitals,
       report_page,
       source_id
FROM CORE.FACT_TDO_ADMISSIONS
ORDER BY fiscal_year;
