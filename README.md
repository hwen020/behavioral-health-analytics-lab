# Behavioral Health Data & Systems Analytics Lab

An independent public-data research and decision-support project for behavioral health systems,
with a Virginia focus and official national benchmarks.

> Independent research project based on publicly available government data. Not affiliated with
> or endorsed by SAMHSA, Virginia DBHDS, or CMS.

## Status

The repository is being implemented as evidence is discovered and verified. Large raw government
files are not committed. Official source URLs, checksums, observation periods, row counts, and
methodological limitations are recorded before results enter the public demo.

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

The repository includes executable Snowflake SQL and Power BI source artifacts. A runtime connection
requires an authorized, separately managed Snowflake account. Power BI Desktop and PBIX generation
are platform-dependent and will be reported as `POWER_BI_RUNTIME_NOT_VERIFIED` unless independently
opened and tested. The project does not create paid services.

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
