import json

import duckdb
import pandas as pd

from src.paths import CURATED, WAREHOUSE


def test_duckdb_virginia_cms_benchmark_matches_python():
    frame = pd.read_csv(CURATED / "cms_state_quality.csv")
    expected = (
        frame[frame["state"].eq("VA")]
        [["measure_id", "estimate", "national_estimate"]]
        .dropna(subset=["national_estimate"])
        .copy()
    )
    expected["gap"] = expected["estimate"] - expected["national_estimate"]
    with duckdb.connect(str(WAREHOUSE / "behavioral_health.duckdb"), read_only=True) as db:
        actual = db.execute(
            """
            SELECT measure_id, estimate, national_estimate,
                   estimate - national_estimate AS gap
            FROM fact_state_quality
            WHERE state = 'VA' AND national_estimate IS NOT NULL
            ORDER BY measure_id
            """
        ).fetchdf().sort_values("measure_id").reset_index(drop=True)
    pd.testing.assert_frame_equal(
        expected.sort_values("measure_id").reset_index(drop=True),
        actual,
        check_dtype=False,
    )


def test_reconciliation_manifest_gate_is_complete():
    manifest = json.loads(
        (WAREHOUSE.parent / "manifests" / "reconciliation_results.json").read_text(
            encoding="utf-8"
        )
    )
    assert manifest["failed"] == 0
    assert manifest["passed"] >= 17
