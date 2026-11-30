import pandas as pd


def virginia_national_gap(frame: pd.DataFrame) -> pd.DataFrame:
    required = {"year", "state", "measure_id", "estimate", "national_estimate"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    working = frame.copy()
    working["gap"] = working["estimate"] - working["national_estimate"]
    working["relative_gap_pct"] = (
        working["gap"].div(working["national_estimate"].where(working["national_estimate"].ne(0)))
        * 100
    )
    return working


def weighted_rate(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    denominator = denominator.where(denominator.ne(0))
    return numerator.div(denominator).where(numerator.notna() & denominator.notna())


def latest_by_measure(frame: pd.DataFrame) -> pd.DataFrame:
    order = frame.sort_values(["measure_id", "year"])
    return order.groupby("measure_id", as_index=False).tail(1).sort_values("measure_id")
