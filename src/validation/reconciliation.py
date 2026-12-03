import json

import duckdb
import pandas as pd

from src.paths import CURATED, MANIFESTS, WAREHOUSE


def reconcile() -> dict:
    state = pd.read_csv(CURATED / "cms_state_quality.csv")
    facility = pd.read_csv(CURATED / "ipf_quality.csv")
    services = pd.read_csv(CURATED / "facility_services.csv")
    measures = pd.read_csv(CURATED / "dim_measure.csv")
    checks = [
        {
            "check": "facility_measure_key_unique",
            "expected": 0,
            "actual": int(facility["record_id"].duplicated().sum()),
            "status": "PASS" if facility["record_id"].is_unique else "FAIL",
        },
        {
            "check": "facility_directory_unique",
            "expected": 0,
            "actual": int(services["facility_id"].duplicated().sum()),
            "status": "PASS" if services["facility_id"].is_unique else "FAIL",
        },
        {
            "check": "state_measure_key_unique",
            "expected": 0,
            "actual": int(state.duplicated(["state", "measure_id", "observation_period"]).sum()),
            "status": (
                "PASS"
                if not state.duplicated(["state", "measure_id", "observation_period"]).any()
                else "FAIL"
            ),
        },
        {
            "check": "quality_period_complete",
            "expected": 0,
            "actual": int(facility["observation_period"].isna().sum()),
            "status": "PASS" if facility["observation_period"].notna().all() else "FAIL",
        },
        {
            "check": "measure_metadata_covered",
            "expected": 0,
            "actual": int((~facility["measure_id"].isin(measures["measure_id"])).sum()),
            "status": (
                "PASS"
                if facility["measure_id"].isin(measures["measure_id"]).all()
                else "FAIL"
            ),
        },
        {
            "check": "virginia_facilities_present",
            "expected": 36,
            "actual": int(services["state"].eq("VA").sum()),
            "status": "PASS" if services["state"].eq("VA").sum() == 36 else "FAIL",
        },
    ]
    database = WAREHOUSE / "behavioral_health.duckdb"
    with duckdb.connect(str(database), read_only=True) as connection:
        for table, expected_rows in {
            "fact_ipf_quality": len(facility),
            "fact_state_quality": len(state),
            "fact_facility_services": len(services),
        }.items():
            actual = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            checks.append({
                "check": f"{table}_warehouse_row_count",
                "expected": expected_rows,
                "actual": int(actual),
                "status": "PASS" if actual == expected_rows else "FAIL",
            })
    result = {
        "checks": checks,
        "passed": sum(check["status"] == "PASS" for check in checks),
        "failed": sum(check["status"] == "FAIL" for check in checks),
    }
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    (MANIFESTS / "reconciliation_results.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    return result
