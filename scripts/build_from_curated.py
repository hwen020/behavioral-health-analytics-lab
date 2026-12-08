import json

from scripts.build_metadata import main as build_metadata
from src.analytics.cms_research import write_outputs
from src.analytics.government_research import write_studies
from src.paths import MANIFESTS, ROOT, WAREHOUSE
from src.reporting.reports import build_all
from src.validation.reconciliation import reconcile
from src.warehouse.build import build_warehouse


def main() -> None:
    build_metadata()
    row_counts = build_warehouse()
    write_outputs()
    build_all()
    write_studies()
    validation = reconcile()
    if validation["failed"]:
        raise RuntimeError(f"Reconciliation failed: {validation['failed']} check(s)")
    result = {
        "row_counts": row_counts,
        "reconciliation": validation,
        "warehouse": (WAREHOUSE / "behavioral_health.duckdb").relative_to(ROOT).as_posix(),
    }
    (MANIFESTS / "build_results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
