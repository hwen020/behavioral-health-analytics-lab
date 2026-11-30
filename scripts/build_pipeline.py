import json

from src.discovery.discover import main as discover_sources
from src.paths import CURATED, DELIVERABLES, MANIFESTS, WAREHOUSE
from src.reporting.reports import build_all
from src.transformations.cms_ipfqr import transform
from src.analytics.cms_research import write_outputs
from src.warehouse.build import build_warehouse


def load_curated() -> None:
    required = {
        "state_prevalence.csv",
        "facility_services.csv",
        "ipf_quality.csv",
        "data_quality.csv",
        "dim_geography.csv",
        "dim_measure.csv",
    }
    missing = sorted(required - {path.name for path in CURATED.glob("*.csv")})
    if missing:
        raise FileNotFoundError(f"Missing required curated datasets: {missing}")


def main() -> None:
    discover_sources()
    transform()
    from scripts.build_metadata import main as build_metadata
    build_metadata()
    load_curated()
    row_counts = build_warehouse()
    findings = {
        "row_counts": row_counts,
        "warehouse": str(WAREHOUSE / "behavioral_health.duckdb"),
        "acceptance_status": "real curated data build",
    }
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    (MANIFESTS / "build_results.json").write_text(json.dumps(findings, indent=2), encoding="utf-8")
    DELIVERABLES.mkdir(parents=True, exist_ok=True)
    write_outputs()
    build_all()
    print(json.dumps(findings, indent=2))


if __name__ == "__main__":
    main()
