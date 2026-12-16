# Behavioral Health Data & Systems Analytics Lab

An independent public-data research and decision-support project for behavioral health systems,
with a Virginia focus and official national benchmarks.

> Independent research project based on publicly available government data. Not affiliated with
> or endorsed by SAMHSA, Virginia DBHDS, or CMS.

## Status

**Preview release:** the current build is a live, tested CMS IPFQR, SAMHSA NSDUH, and Virginia DBHDS
aggregate implementation. Snowflake runtime and Power BI Desktop acceptance are complete.
The final matrix records remaining research and verification limits, including broader SAMHSA
coverage and DBHDS dashboard-only measures. Large raw government files are excluded from Git.
Official source URLs,
checksums, observation periods, row counts, and methodological limitations are recorded before
results enter the public demo.

**Maintenance freeze:** development closed December 15, 2026. The [final acceptance record](docs/FINAL_ACCEPTANCE.md) lists verified delivery and remaining research limits.

The original-gap closeout includes [final workbook and PDF verification](docs/DELIVERABLE_CLOSEOUT.md)
and [Virginia community access, treatment episodes and utilization findings](research/studies/virginia_access_treatment_utilization.md).
The repository contains the final deliverables. The tagged preview preserves its historical files.

## Live Demo

[https://behavioral-health-analytics-lab.onrender.com](https://behavioral-health-analytics-lab.onrender.com)

[Download the current v0.2.0 preview release](https://github.com/hwen020/behavioral-health-analytics-lab/releases/tag/v0.2.0-preview)

![Desktop dashboard](docs/screenshots/dashboard-desktop.png)

![390px mobile dashboard](docs/screenshots/dashboard-mobile-390.png)

## Verified CMS research snapshot

- 21,165 facility-measure observations from 1,411 facilities
- 36 Virginia facilities and 540 Virginia facility-measure observations
- 728 state-measure benchmark observations across 14 retained measures
- Virginia screening for metabolic disorders: 90% versus 81% national
- Virginia 30-day follow-up: 57.7% versus 60.1% national
- Virginia medication continuation: 74.1% versus 77.0% national
- SAMHSA NSDUH 2023–2024 Virginia any mental illness: 23.1% (95% CI 21.0–25.4)
- Virginia serious mental illness: 5.5% (95% CI 4.6–6.6)
- Virginia major depressive episode: 8.3% (95% CI 7.1–9.6)
- DBHDS FY2024 state-hospital TDO admissions: 2,378, down 64.2% from the FY2019 peak
- December 23, 2024 forensic-status share of Virginia state-hospital beds: 60.2%

These are descriptive CMS quality measures with distinct reporting periods and are not a composite
hospital ranking.

## Architecture

```text
Official government pages and APIs
  -> source registry and discovery
  -> immutable local raw artifacts
  -> validation and schema profiling
  -> standardized staging
  -> DuckDB analytical warehouse
  -> curated aggregate CSV
  -> Streamlit / Excel / PDF / Power BI source project
```

## Current implemented surfaces

- Config-driven source registry with bounded HTTP retries and SHA-256 manifests
- DuckDB warehouse builder and quality profiling
- Virginia/national benchmark functions that preserve official units and periods
- Read-only Streamlit workspace with CSV and Excel exports
- Excel workbook and PDF report generators
- Executable Snowflake DDL, incremental `MERGE`, access controls, and marts
- Power Query and DAX source files plus an accessible report theme
- Unit, integration, real-data, and privacy checks
- Free-tier Docker and Render deployment definitions

## Local setup

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m scripts.build_pipeline
streamlit run app\streamlit_app.py
```

## Reproducibility

1. Review [config/datasets.yml](config/datasets.yml) and its official source pages.
2. Run source discovery; failures are recorded rather than hidden.
3. Run ingestion for enabled sources and verify checksums.
4. Build the curated warehouse and inspect `data/manifests/`.
5. Generate reports and run the test suite.

Tests separate synthetic fixtures from real-data acceptance. No patient-level matching is performed.
Suppressed or missing observations remain unavailable and are never replaced with zero.

## Data governance

- Public aggregate data only
- No PHI, credentials, or unauthorized extracts
- No individual diagnosis or disease prediction
- No unsupported causal or population inference
- Distinct grains for population estimates, clients, episodes, facilities, and quality measures

See [DATA_LICENSES.md](DATA_LICENSES.md), [SECURITY.md](SECURITY.md), and
[docs/methodology.md](docs/methodology.md).

## Optional Snowflake and Power BI

See the [Snowflake development manual](docs/SNOWFLAKE_DEVELOPMENT.md),
[test report](docs/SNOWFLAKE_TEST_REPORT.md) and [handoff](HANDOFF.md) for the isolated runtime evidence
and scheduled quality-task evidence. The recorded Power BI Desktop and PBIX evidence is independent of the
Snowflake task scheduler. The project does not create paid services.

The deployer supports approved browser authentication. Isolated local-input replay has a dedicated
database naming and Reader preflight. The full CLI migration passed twice in the same live
Snowflake session with unchanged fact snapshots. The scheduled quality task also passed and
its temporary test access was removed. See the [final acceptance record](docs/FINAL_ACCEPTANCE.md).

## Tests

```powershell
pytest -q
python scripts\privacy_scan.py
```

## Known limitations

- Government websites may apply anti-automation controls; 403/404 outcomes are preserved in the
  availability manifest.
- A cross-sectional hospital snapshot is not treated as a trend.
- Official complex-survey state estimates are preferred to ad hoc microdata weighting.
- Rendering a PBIX requires Windows Power BI Desktop and is not performed unless the application and
  its dependencies are available.
- No paid cloud resources are created without explicit authorization.

[Dataset guide and lineage](docs/DATASET_GUIDE.md)
