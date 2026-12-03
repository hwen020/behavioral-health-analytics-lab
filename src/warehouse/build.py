import json
from pathlib import Path

import duckdb
import pandas as pd

from src.paths import CURATED, WAREHOUSE


TABLE_SPECS = {
    "dim_geography": ("dim_geography.csv",),
    "dim_measure": ("dim_measure.csv",),
    "fact_state_prevalence": ("state_prevalence.csv",),
    "fact_state_system_performance": ("state_system_performance.csv",),
    "fact_tdo_admissions": ("tdo_admissions.csv",),
    "fact_dbhds_operational_snapshot": ("dbhds_operational_snapshots.csv",),
    "fact_facility_services": ("facility_services.csv",),
    "fact_ipf_quality": ("ipf_quality.csv",),
    "fact_state_quality": ("cms_state_quality.csv",),
    "fact_data_quality": ("data_quality.csv",),
}


def load_csv(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Missing curated dataset: {path}")
    return pd.read_csv(path, dtype_backend="numpy_nullable")


def build_warehouse(database: Path = WAREHOUSE / "behavioral_health.duckdb") -> dict:
    database.parent.mkdir(parents=True, exist_ok=True)
    temporary = database.with_suffix(".tmp.duckdb")
    temporary.unlink(missing_ok=True)
    row_counts = {}
    with duckdb.connect(str(temporary)) as connection:
        for table, (filename,) in TABLE_SPECS.items():
            frame = load_csv(CURATED / filename)
            connection.register("_frame", frame)
            connection.execute(f"CREATE TABLE {table} AS SELECT * FROM _frame")
            connection.unregister("_frame")
            row_counts[table] = int(len(frame))
        connection.execute("CREATE INDEX geography_code_idx ON dim_geography(geography_code)")
        connection.execute("CREATE INDEX measure_id_idx ON dim_measure(measure_id)")
    temporary.replace(database)
    (database.parent / "row_counts.json").write_text(
        json.dumps(row_counts, indent=2), encoding="utf-8"
    )
    return row_counts
