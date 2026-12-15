import pytest

from scripts.deploy_snowflake import SQL_ORDER, apply_migrations, migration_targets, required_environment


def test_snowflake_environment_fails_closed(monkeypatch):
    for key in (
        "SNOWFLAKE_ACCOUNT", "SNOWFLAKE_USER", "SNOWFLAKE_PASSWORD",
        "SNOWFLAKE_WAREHOUSE", "SNOWFLAKE_DATABASE", "SNOWFLAKE_ROLE", "SNOWFLAKE_AUTHENTICATOR",
    ):
        monkeypatch.delenv(key, raising=False)
    with pytest.raises(RuntimeError, match="not configured"):
        required_environment()


@pytest.mark.parametrize("method", ["externalbrowser", "OAUTH_AUTHORIZATION_CODE"])
def test_browser_auth_does_not_require_password(monkeypatch, method):
    monkeypatch.setenv("SNOWFLAKE_AUTHENTICATOR", method)
    for suffix in ("ACCOUNT", "WAREHOUSE", "DATABASE", "ROLE", "USER"):
        monkeypatch.setenv(f"SNOWFLAKE_{suffix}", "TEST")
    monkeypatch.delenv("SNOWFLAKE_PASSWORD", raising=False)
    if method == "OAUTH_AUTHORIZATION_CODE":
        monkeypatch.delenv("SNOWFLAKE_USER")
    config = required_environment()
    assert config["SNOWFLAKE_AUTHENTICATOR"] == method.lower()
    assert "SNOWFLAKE_PASSWORD" not in config


def test_snowflake_deployment_order_is_complete():
    assert SQL_ORDER == [
        "001_foundation.sql",
        "002_incremental_load.sql",
        "003_access.sql",
        "004_cms_and_quality.sql",
        "005_copy_and_validation.sql",
        "006_public_aggregate_facts.sql",
    ]


def test_migration_stream_is_consumed_and_copies_before_merge(monkeypatch):
    scripts = []
    closed = []

    class Cursor:
        sfqid = "test-query"

        def close(self):
            closed.append(self.sfqid)

    class Connection:
        def execute_stream(self, stream, *, remove_comments):
            assert remove_comments
            scripts.append(stream.read())
            yield Cursor()

    input_points = []
    monkeypatch.setattr(
        "scripts.deploy_snowflake.prepare_replay_inputs",
        lambda connection: input_points.append(len(scripts)),
    )
    apply_migrations(Connection(), migration_targets("BHA_QA", "BHA_QA_XS"), replay_inputs=True)

    assert len(scripts) == len(SQL_ORDER) == len(closed)
    assert "USE DATABASE BHA_QA;" in scripts[0]
    assert "GRANT USAGE ON WAREHOUSE BHA_QA_XS TO ROLE BHA_QA_READER;" in scripts[2]
    assert "CREATE ROLE" not in scripts[2]
    assert input_points == [1]
    assert "CREATE TEMPORARY TABLE IF NOT EXISTS STAGING.STATE_PREVALENCE_DELTA" in scripts[1]
    assert "WAREHOUSE = BHA_QA_XS" in scripts[4]
    assert "MERGE INTO CORE.FACT_STATE_QUALITY" not in scripts[3]
    assert scripts[4].index("COPY INTO STAGING.STATE_QUALITY_DELTA") < scripts[4].index(
        "MERGE INTO CORE.FACT_STATE_QUALITY"
    )


def test_snowflake_targets_reject_sql_fragments():
    with pytest.raises(ValueError, match="unquoted"):
        migration_targets("BHA_QA; SELECT 1", "BHA_QA_XS")
