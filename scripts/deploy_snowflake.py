import os
import io
from pathlib import Path

from src.paths import ROOT


SQL_ORDER = [
    "001_foundation.sql",
    "002_incremental_load.sql",
    "003_access.sql",
    "004_cms_and_quality.sql",
    "005_copy_and_validation.sql",
    "006_public_aggregate_facts.sql",
]


def required_environment() -> dict[str, str]:
    keys = [
        "SNOWFLAKE_ACCOUNT", "SNOWFLAKE_USER", "SNOWFLAKE_PASSWORD",
        "SNOWFLAKE_WAREHOUSE", "SNOWFLAKE_DATABASE", "SNOWFLAKE_ROLE",
    ]
    values = {key: os.environ[key] for key in keys if os.environ.get(key)}
    missing = sorted(set(keys) - set(values))
    if missing:
        raise RuntimeError(
            "Snowflake runtime is not configured; missing: " + ", ".join(missing)
        )
    return values


def main() -> None:
    values = required_environment()
    import snowflake.connector

    with snowflake.connector.connect(
        account=values["SNOWFLAKE_ACCOUNT"],
        user=values["SNOWFLAKE_USER"],
        password=values["SNOWFLAKE_PASSWORD"],
        warehouse=values["SNOWFLAKE_WAREHOUSE"],
        database=values["SNOWFLAKE_DATABASE"],
        role=values["SNOWFLAKE_ROLE"],
        autocommit=False,
    ) as connection:
        cursor = connection.cursor()
        for name in SQL_ORDER:
            path = Path(ROOT / "sql" / "snowflake" / name)
            cursor.execute_stream(io.StringIO(path.read_text(encoding="utf-8")))
        connection.commit()
    print("Snowflake deployment completed for the configured authorized account.")


if __name__ == "__main__":
    main()
