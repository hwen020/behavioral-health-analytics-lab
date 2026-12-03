import pytest

from scripts.deploy_snowflake import SQL_ORDER, required_environment


def test_snowflake_environment_fails_closed(monkeypatch):
    for key in (
        "SNOWFLAKE_ACCOUNT", "SNOWFLAKE_USER", "SNOWFLAKE_PASSWORD",
        "SNOWFLAKE_WAREHOUSE", "SNOWFLAKE_DATABASE", "SNOWFLAKE_ROLE",
    ):
        monkeypatch.delenv(key, raising=False)
    with pytest.raises(RuntimeError, match="not configured"):
        required_environment()


def test_snowflake_deployment_order_is_complete():
    assert SQL_ORDER == [
        "001_foundation.sql",
        "002_incremental_load.sql",
        "003_access.sql",
        "004_cms_and_quality.sql",
        "005_copy_and_validation.sql",
        "006_public_aggregate_facts.sql",
    ]
