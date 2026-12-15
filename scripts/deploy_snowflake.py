import csv
import io
import os
import re

from src.paths import CURATED, ROOT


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


def prepare_replay_inputs(connection) -> None:
    columns = (
        "year", "state", "measure_id", "estimate", "lower_ci", "upper_ci",
        "national_estimate", "unit", "observation_period", "population_group", "source_id",
    )
    key_fields = ("source_id", "year", "state", "measure_id", "population_group")
    with (CURATED / "state_prevalence.csv").open(encoding="utf-8", newline="") as source:
        rows = [
            ("|".join(row[field] for field in key_fields), *(row[field] or None for field in columns))
            for row in csv.DictReader(source)
        ]
    if not rows or len({row[0] for row in rows}) != len(rows):
        raise ValueError("The curated prevalence input must contain unique, nonempty rows.")
    cms = "file://" + (CURATED / "cms_state_quality.csv").resolve().as_posix().replace("'", "''")
    with connection.cursor() as cursor:
        cursor.execute(
            "CREATE OR REPLACE TEMPORARY TABLE STAGING.STATE_PREVALENCE_DELTA "
            "LIKE CORE.FACT_STATE_PREVALENCE"
        )
        cursor.executemany(
            f"INSERT INTO STAGING.STATE_PREVALENCE_DELTA (record_id, {', '.join(columns)}) "
            f"VALUES ({', '.join(['%s'] * (len(columns) + 1))})",
            rows,
        )
        print(f"Prevalence staging: {cursor.sfqid}, source rows {len(rows)}")
        cursor.execute("CREATE STAGE IF NOT EXISTS RAW.PUBLIC_RELEASE_STAGE")
        upload = cursor.execute(
            f"PUT '{cms}' @RAW.PUBLIC_RELEASE_STAGE AUTO_COMPRESS=FALSE OVERWRITE=FALSE"
        ).fetchall()
        if not upload or any(row[6] not in {"UPLOADED", "SKIPPED"} for row in upload):
            raise RuntimeError("CMS staging upload failed.")
        print(f"CMS staging: {cursor.sfqid}")


def apply_migrations(
    connection, targets: dict[str, str] | None = None, *, replay_inputs: bool = False
) -> None:
    tokens = re.compile(r"\b(?:BEHAVIORAL_HEALTH_ANALYTICS|BH_XS|BH_READER)\b")
    for name in SQL_ORDER:
        path = ROOT / "sql" / "snowflake" / name
        sql = path.read_text(encoding="utf-8")
        if replay_inputs and name == "003_access.sql":
            # The scoped Reader must already exist and have been approved for this replay.
            sql = sql.removeprefix("CREATE ROLE IF NOT EXISTS BH_READER;")
        if targets:
            sql = tokens.sub(lambda token: targets[token.group()], sql)
        for cursor in connection.execute_stream(io.StringIO(sql), remove_comments=True):
            try:
                print(f"{name}: {cursor.sfqid}")
            finally:
                cursor.close()
        if replay_inputs and name == SQL_ORDER[0]:
            prepare_replay_inputs(connection)


def required_environment() -> dict[str, str]:
    authenticator = os.environ.get("SNOWFLAKE_AUTHENTICATOR", "snowflake").lower()
    if authenticator not in {"snowflake", "externalbrowser", "oauth_authorization_code"}:
        raise ValueError("Unsupported Snowflake deployment authenticator.")
    keys = [
        "SNOWFLAKE_ACCOUNT",
        "SNOWFLAKE_WAREHOUSE", "SNOWFLAKE_DATABASE", "SNOWFLAKE_ROLE",
    ]
    if authenticator != "oauth_authorization_code":
        keys.append("SNOWFLAKE_USER")
    if authenticator == "snowflake":
        keys.append("SNOWFLAKE_PASSWORD")
    values = {key: os.environ[key] for key in keys if os.environ.get(key)}
    missing = sorted(set(keys) - set(values))
    if missing:
        raise RuntimeError(
            "Snowflake runtime is not configured; missing: " + ", ".join(missing)
        )
    return {**values, "SNOWFLAKE_AUTHENTICATOR": authenticator}


def main() -> None:
    values = required_environment()
    targets = migration_targets(values["SNOWFLAKE_DATABASE"], values["SNOWFLAKE_WAREHOUSE"])
    replay_inputs = os.environ.get("SNOWFLAKE_REPLAY_LOCAL_INPUTS") == "1"
    if replay_inputs and not targets["BEHAVIORAL_HEALTH_ANALYTICS"].startswith("BHA_REPLAY_"):
        raise ValueError("Local replay input loading requires a BHA_REPLAY_ database.")
    if replay_inputs and (reader := os.environ.get("SNOWFLAKE_REPLAY_READER_ROLE")):
        reader = reader.upper()
        if not re.fullmatch(r"BHA_(?:ACCEPTANCE|REPLAY)_[A-Z0-9_]*READER(?:_[A-Z0-9]+)*", reader):
            raise ValueError("The replay Reader override must be a scoped Behavioral Health Reader.")
        targets["BH_READER"] = reader
    import snowflake.connector

    credentials = {
        parameter: values[key]
        for parameter, key in (("user", "SNOWFLAKE_USER"), ("password", "SNOWFLAKE_PASSWORD"))
        if key in values
    }
    with snowflake.connector.connect(
        account=values["SNOWFLAKE_ACCOUNT"],
        authenticator=values["SNOWFLAKE_AUTHENTICATOR"],
        warehouse=targets["BH_XS"],
        database=None if replay_inputs else targets["BEHAVIORAL_HEALTH_ANALYTICS"],
        role=values["SNOWFLAKE_ROLE"],
        autocommit=False,
        **credentials,
    ) as connection:
        if replay_inputs:
            reader = targets["BH_READER"]
            with connection.cursor() as cursor:
                cursor.execute(f"SHOW ROLES LIKE '{reader}'")
                name_index = next(i for i, column in enumerate(cursor.description) if column.name.lower() == "name")
                if not any(row[name_index] == reader for row in cursor):
                    raise RuntimeError(f"Isolated replay requires the approved Reader role {reader}.")
        try:
            if replay_inputs:
                with connection.cursor() as cursor:
                    cursor.execute(f"ALTER WAREHOUSE {targets['BH_XS']} RESUME IF SUSPENDED")
            apply_migrations(connection, targets, replay_inputs=replay_inputs)
            connection.commit()
        finally:
            if replay_inputs:
                with connection.cursor() as cursor:
                    cursor.execute(f"ALTER WAREHOUSE {targets['BH_XS']} SUSPEND")
                    print(f"Warehouse suspension: {cursor.sfqid}")
    print("Snowflake deployment completed for the configured authorized account.")


if __name__ == "__main__":
    main()
