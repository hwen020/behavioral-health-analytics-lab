CREATE DATABASE IF NOT EXISTS BEHAVIORAL_HEALTH_ANALYTICS;
USE DATABASE BEHAVIORAL_HEALTH_ANALYTICS;
CREATE SCHEMA IF NOT EXISTS RAW;
CREATE SCHEMA IF NOT EXISTS STAGING;
CREATE SCHEMA IF NOT EXISTS CORE;
CREATE SCHEMA IF NOT EXISTS MART;
CREATE SCHEMA IF NOT EXISTS AUDIT;

CREATE WAREHOUSE IF NOT EXISTS BH_XS
  WAREHOUSE_SIZE = XSMALL
  AUTO_SUSPEND = 60
  AUTO_RESUME = TRUE
  INITIALLY_SUSPENDED = TRUE
  COMMENT = 'Least-cost warehouse for public aggregate refresh jobs';

CREATE TABLE IF NOT EXISTS CORE.DIM_GEOGRAPHY (
  geography_id VARCHAR PRIMARY KEY,
  geography_code VARCHAR NOT NULL,
  geography_name VARCHAR NOT NULL,
  geography_type VARCHAR NOT NULL,
  state VARCHAR
) COMMENT = 'Grain: one geographic reporting unit.';

CREATE TABLE IF NOT EXISTS CORE.DIM_MEASURE (
  measure_id VARCHAR PRIMARY KEY,
  measure_label VARCHAR NOT NULL,
  unit VARCHAR,
  direction VARCHAR,
  definition VARCHAR,
  source_agency VARCHAR
) COMMENT = 'Grain: one agency measure definition and unit.';

CREATE TABLE IF NOT EXISTS CORE.DIM_DATA_SOURCE (
  source_id VARCHAR PRIMARY KEY,
  agency VARCHAR NOT NULL,
  dataset VARCHAR NOT NULL,
  official_page VARCHAR NOT NULL,
  artifact_url VARCHAR,
  license_note VARCHAR
) COMMENT = 'Grain: one official dataset version/source record.';

CREATE TABLE IF NOT EXISTS CORE.FACT_STATE_PREVALENCE (
  record_id VARCHAR PRIMARY KEY,
  year NUMBER(4,0) NOT NULL,
  state VARCHAR NOT NULL,
  measure_id VARCHAR NOT NULL,
  estimate NUMBER(18,6),
  lower_ci NUMBER(18,6),
  upper_ci NUMBER(18,6),
  national_estimate NUMBER(18,6),
  unit VARCHAR,
  observation_period VARCHAR,
  population_group VARCHAR,
  source_id VARCHAR NOT NULL,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP(),
  FOREIGN KEY (measure_id) REFERENCES CORE.DIM_MEASURE(measure_id),
  FOREIGN KEY (source_id) REFERENCES CORE.DIM_DATA_SOURCE(source_id)
) COMMENT = 'Grain: one published state/year/measure/population estimate.';

CREATE TABLE IF NOT EXISTS CORE.FACT_FACILITY_SERVICES (
  record_id VARCHAR PRIMARY KEY,
  facility_id VARCHAR NOT NULL,
  facility_name VARCHAR,
  state VARCHAR,
  service_type VARCHAR,
  available NUMBER(1,0),
  capacity NUMBER(18,6),
  observation_period VARCHAR,
  source_id VARCHAR NOT NULL,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP()
) COMMENT = 'Grain: one facility/service/period availability observation.';

CREATE TABLE IF NOT EXISTS CORE.FACT_IPF_QUALITY (
  record_id VARCHAR PRIMARY KEY,
  facility_id VARCHAR NOT NULL,
  facility_name VARCHAR,
  state VARCHAR,
  measure_id VARCHAR NOT NULL,
  score NUMBER(18,6),
  score_text VARCHAR,
  observation_period VARCHAR,
  denominator NUMBER(18,6),
  source_id VARCHAR NOT NULL,
  loaded_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP()
) COMMENT = 'Grain: one facility/quality measure/reporting period.';

CREATE TABLE IF NOT EXISTS AUDIT.FACT_DATA_QUALITY (
  check_id VARCHAR PRIMARY KEY,
  dataset_id VARCHAR NOT NULL,
  check_name VARCHAR NOT NULL,
  status VARCHAR NOT NULL,
  detail VARCHAR,
  checked_at TIMESTAMP_TZ DEFAULT CURRENT_TIMESTAMP()
) COMMENT = 'Grain: one quality check execution.';
