import duckdb
import pandas as pd

from src.paths import CURATED, WAREHOUSE
from src.validation.reconciliation import reconcile


def test_curated_grains_reconcile_to_warehouse():
    result = reconcile()
    assert result["failed"] == 0
    facility = pd.read_csv(CURATED / "ipf_quality.csv")
    state = pd.read_csv(CURATED / "cms_state_quality.csv")
    services = pd.read_csv(CURATED / "facility_services.csv")
    with duckdb.connect(str(WAREHOUSE / "behavioral_health.duckdb"), read_only=True) as db:
        assert db.execute("SELECT COUNT(*) FROM fact_ipf_quality").fetchone()[0] == len(facility)
        assert db.execute("SELECT COUNT(*) FROM fact_state_quality").fetchone()[0] == len(state)
        assert db.execute("SELECT COUNT(*) FROM fact_facility_services").fetchone()[0] == len(
            services
        )


def test_measure_metadata_covers_every_quality_row():
    quality = pd.read_csv(CURATED / "ipf_quality.csv")
    measures = pd.read_csv(CURATED / "dim_measure.csv")
    assert set(quality.measure_id) <= set(measures.measure_id)


def test_public_aggregate_tables_reconcile():
    for filename, table in (
        ("state_prevalence.csv", "fact_state_prevalence"),
        ("state_system_performance.csv", "fact_state_system_performance"),
        ("tdo_admissions.csv", "fact_tdo_admissions"),
        ("dbhds_operational_snapshots.csv", "fact_dbhds_operational_snapshot"),
    ):
        expected = len(pd.read_csv(CURATED / filename))
        with duckdb.connect(str(WAREHOUSE / "behavioral_health.duckdb"), read_only=True) as db:
            assert db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] == expected
