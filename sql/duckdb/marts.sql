CREATE OR REPLACE VIEW mart_virginia_prevalence_benchmark AS
WITH ranked AS (
  SELECT *,
         ROW_NUMBER() OVER (
           PARTITION BY measure_id
           ORDER BY year DESC
         ) AS recency_rank
  FROM fact_state_prevalence
  WHERE state = 'Virginia'
)
SELECT measure_id, measure_label, year, estimate, lower_ci, upper_ci,
       national_estimate, unit,
       estimate - national_estimate AS absolute_gap,
       (estimate - national_estimate) / NULLIF(national_estimate, 0) AS relative_gap
FROM ranked
WHERE recency_rank = 1
QUALIFY estimate IS NOT NULL
ORDER BY measure_id;

CREATE OR REPLACE VIEW mart_data_quality AS
SELECT dataset_id, check_name, status, detail, checked_at
FROM fact_data_quality;
