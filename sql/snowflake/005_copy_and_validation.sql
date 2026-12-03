CREATE FILE FORMAT IF NOT EXISTS RAW.PUBLIC_CSV
  TYPE = CSV
  FIELD_OPTIONALLY_ENCLOSED_BY = '"'
  SKIP_HEADER = 1
  NULL_IF = ('', 'NA', 'Not Available')
  EMPTY_FIELD_AS_NULL = TRUE
  COMPRESSION = AUTO;

CREATE STAGE IF NOT EXISTS RAW.PUBLIC_RELEASE_STAGE
  COMMENT = 'External stage must be configured with the account-approved cloud storage URL';

COPY INTO STAGING.STATE_QUALITY_DELTA
FROM (
  SELECT
    $9 || '|' || $1 || '|' || $2 || '|' || $7 AS record_id,
    $1::VARCHAR AS state,
    $2::VARCHAR AS measure_id,
    $3::VARCHAR AS measure_label,
    TRY_TO_NUMBER($4) AS estimate,
    TRY_TO_NUMBER($10) AS national_estimate,
    $5::VARCHAR AS unit,
    $6::VARCHAR AS direction,
    $7::VARCHAR AS observation_period,
    $9::VARCHAR AS source_id
  FROM @RAW.PUBLIC_RELEASE_STAGE/cms_state_quality.csv
)
FILE_FORMAT = (FORMAT_NAME = RAW.PUBLIC_CSV)
ON_ERROR = ABORT_STATEMENT
FORCE = FALSE;

CREATE OR REPLACE TASK AUDIT.VALIDATE_PUBLIC_LOADS
  WAREHOUSE = BH_XS
  SCHEDULE = 'USING CRON 15 4 * * * UTC'
AS
BEGIN
  INSERT INTO AUDIT.FACT_DATA_QUALITY (
    check_id, dataset_id, check_name, status, detail
  )
  SELECT
    'state-quality-unique-' || TO_VARCHAR(CURRENT_TIMESTAMP()),
    'cms_ipfqr_state',
    'state_measure_period_unique',
    IFF(COUNT(*) = 0, 'PASS', 'FAIL'),
    TO_VARCHAR(COUNT(*)) || ' duplicate keys'
  FROM (
    SELECT state, measure_id, observation_period, COUNT(*) AS n
    FROM CORE.FACT_STATE_QUALITY
    GROUP BY state, measure_id, observation_period
    HAVING COUNT(*) > 1
  );
END;

ALTER TASK AUDIT.VALIDATE_PUBLIC_LOADS SUSPEND;
