import io
import os
import re

from src.paths import ROOT


SQL_ORDER = [
    "001_foundation.sql",
    "002_incremental_load.sql",
    "003_access.sql",
    "004_cms_and_quality.sql",
    "005_copy_and_validation.sql",
    "006_public_aggregate_facts.sql",
]


def migration_targets(database: str, warehouse: str) -> dict[str, str]:
    database, warehouse = database.upper(), warehouse.upper()
    reader = "BH_READER" if database == "BEHAVIORAL_HEALTH_ANALYTICS" else f"{database}_READER"
    targets = {
        "BEHAVIORAL_HEALTH_ANALYTICS": database,
        "BH_XS": warehouse,
        "BH_READER": reader,
    }
    if any(not re.fullmatch(r"[A-Z_][A-Z0-9_$]{0,254}", value) for value in targets.values()):
        raise ValueError("Snowflake deployment requires unquoted database and warehouse identifiers.")
    return targets


def apply_migrations(connection, targets: dict[str, str] | None = None) -> None:
    tokens = re.compile(r"\b(?:BEHAVIORAL_HEALTH_ANALYTICS|BH_XS|BH_READER)\b")
    for name in SQL_ORDER:
        path = ROOT / "sql" / "snowflake" / name
        sql = path.read_text(encoding="utf-8")
        if targets:
            sql = tokens.sub(lambda token: targets[token.group()], sql)
        for cursor in connection.execute_stream(io.StringIO(sql), remove_comments=True):
            try:
                print(f"{name}: {cursor.sfqid}")
            finally:
                cursor.close()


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
    targets = migration_targets(values["SNOWFLAKE_DATABASE"], values["SNOWFLAKE_WAREHOUSE"])
    import snowflake.connector

    with snowflake.connector.connect(
        account=values["SNOWFLAKE_ACCOUNT"],
        user=values["SNOWFLAKE_USER"],
        password=values["SNOWFLAKE_PASSWORD"],
        warehouse=targets["BH_XS"],
        database=targets["BEHAVIORAL_HEALTH_ANALYTICS"],
        role=values["SNOWFLAKE_ROLE"],
        autocommit=False,
    ) as connection:
        apply_migrations(connection, targets)
        connection.commit()
    print("Snowflake deployment completed for the configured authorized account.")


if __name__ == "__main__":
    main()
