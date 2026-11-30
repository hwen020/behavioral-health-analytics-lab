from functools import lru_cache

import pandas as pd

from src.paths import CURATED, DELIVERABLES, REPORTS


@lru_cache(maxsize=32)
def load_curated(name: str) -> pd.DataFrame:
    path = CURATED / f"{name}.csv"
    if not path.is_file():
        raise FileNotFoundError(f"Curated dataset is unavailable: {name}")
    return pd.read_csv(path)


def available_reports() -> list[tuple[str, object]]:
    paths = list(REPORTS.glob("*.pdf"))
    workbook = DELIVERABLES / "behavioral-health-analysis-workbook.xlsx"
    if workbook.is_file():
        paths.append(workbook)
    return [(path.name, path) for path in sorted(paths)]
