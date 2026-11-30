import pandas as pd


def validate_columns(frame: pd.DataFrame, expected: list[str]) -> list[str]:
    return sorted(set(expected) - set(frame.columns))


def profile_frame(frame: pd.DataFrame, key_columns: list[str] | None = None) -> dict:
    keys = key_columns or []
    missing = {str(column): int(frame[column].isna().sum()) for column in frame.columns}
    duplicate_rows = int(frame.duplicated().sum())
    duplicate_keys = int(frame.duplicated(keys).sum()) if keys else 0
    return {
        "rows": int(len(frame)),
        "columns": int(len(frame.columns)),
        "missing_values": sum(missing.values()),
        "missing_by_column": missing,
        "duplicate_rows": duplicate_rows,
        "duplicate_keys": duplicate_keys,
        "column_types": {str(column): str(dtype) for column, dtype in frame.dtypes.items()},
    }


def normalize_suppressed(series: pd.Series) -> pd.Series:
    tokens = {"", "*", "**", "n/a", "NA", "not available", "suppressed", "—"}
    cleaned = series.replace(tokens, pd.NA)
    return pd.to_numeric(cleaned.astype("string").str.replace(",", "", regex=False), errors="coerce")
