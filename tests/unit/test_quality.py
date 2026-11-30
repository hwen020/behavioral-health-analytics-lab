import pandas as pd

from src.analytics.benchmarks import virginia_national_gap, weighted_rate
from src.validation.quality import normalize_suppressed, profile_frame, validate_columns


def test_schema_validation_reports_exact_missing_columns():
    frame = pd.DataFrame({"state": ["Virginia"]})
    assert validate_columns(frame, ["state", "estimate"]) == ["estimate"]


def test_suppression_is_not_zero():
    values = normalize_suppressed(pd.Series(["*", "1,200", "—", "0"]))
    assert pd.isna(values.iloc[0]) and pd.isna(values.iloc[2])
    assert values.iloc[1] == 1200
    assert values.iloc[3] == 0


def test_profile_counts_duplicates_and_nulls():
    frame = pd.DataFrame({"id": [1, 1], "value": [None, None]})
    profile = profile_frame(frame, ["id"])
    assert profile["rows"] == 2
    assert profile["duplicate_rows"] == 1
    assert profile["duplicate_keys"] == 1
    assert profile["missing_values"] == 2


def test_gap_and_rate_handle_zero_denominator():
    gap = virginia_national_gap(pd.DataFrame({
        "year": [2023], "state": ["Virginia"], "measure_id": ["m"],
        "estimate": [12.0], "national_estimate": [10.0],
    }))
    assert gap.iloc[0].gap == 2.0
    assert pd.isna(weighted_rate(pd.Series([1]), pd.Series([0])).iloc[0])
