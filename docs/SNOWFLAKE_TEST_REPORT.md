# Snowflake test report

## Verified in the isolated Snowflake account

| Check | Verified result | Evidence |
| --- | --- | --- |
| CORE IPF load | 21,165 total, 16,129 observed, 5,036 missing, 1,531 reported zeros. Previously reconciled to DuckDB and Power BI. | `01c90228-030a-7688-0014-052a00025136` |
| CMS staged replay | 728 loaded. Repeating with `FORCE=FALSE` processed zero files. | `01c906e4-030a-7830-0014-052a000331f2`, `01c906e4-030a-791a-0014-052a0003124e` |
| CMS negative COPY | Invalid numeric conversion rejected. The temporary destination stayed empty. | `01c911a4-030a-7eab-0014-052a0003f036` |
| Corrected COPY-to-MERGE path | The migration statements ran against temporary staging and target tables. Both contained 728 records. The target had 728 distinct keys, 11 NULL estimates, 238 fractional estimates and one true zero. | COPY `01c91316-030a-7a9c-0014-052a00045032`, MERGE `01c91316-030a-7a9c-0014-052a0004503a` |
| Benchmark views | 3 Virginia prevalence rows and 14 CMS rows, matching the earlier local check. | `01c906c8-030a-7830-0014-052a00033126` |
| Reader | Read 14 authorized MART rows. CORE write probe denied. The temporary user grant was revoked. | `01c906ca-030a-791a-0014-052a000311a2`, `01c906ca-030a-7688-0014-052a00025b56` |
| Quality check SQL | PASS and zero duplicate keys. Executed directly. | `01c906db-030a-7688-0014-052a00025b9e` |

The dedicated Standard X-Small warehouse was read back as `SUSPENDED` after the closeout replay.
Protected screenshot checkpoints for COPY, MERGE and readback are
`20261214T2318269840056Z-development`, `20261214T2318317566064Z-development` and
`20261214T2318362293730Z-passed`.

## Local checks

- `pytest tests/unit/test_snowflake_deploy.py -q`: 4 passed. Checks cover consuming the migration
  stream, configured database and warehouse binding, isolated Reader naming, rejecting invalid
  identifiers and COPY-before-MERGE.
- `ruff check scripts/deploy_snowflake.py tests/unit/test_snowflake_deploy.py`: passed.
- Previously verified baseline tests, CI, PBIX and Render deployment were reused. This run did not
  trigger CI or publish a new release.

## Open gates

- No scheduled task run with a successful Task History entry is available. The owner lacks
  `EXECUTE TASK` and the previously proposed persistent grant was rejected by automated review.
  Closeout readback confirmed SYSADMIN still owns the task and no role matching
  `BHA_ACCEPTANCE_TASK_OWNER%` was visible. Screenshot checkpoint:
  `20261214T2319251019746Z-checkpoint`.
  The subsequent task readback showed `suspended`, warehouse `BHA_ACCEPTANCE_XS_20261211` and
  no schedule. Screenshot: `20261214T2328227505336Z-passed`. The warehouse was suspended again.
- This verifies the changed SQL path in an isolated warehouse and the Python migration runner locally.
  Full authenticated 001–006 replay, including provisioning of the original prevalence delta input,
  still needs separate evidence. The staged CMS replay used the existing approved internal stage.

## December 15 authentication and replay checkpoint

- The installed Python Connector 5.4.0 opened official OAuth in the existing browser profile and
  connected as SYSADMIN. Read-only identity query `01c91743-030a-7e85-0014-052a0003e0ca` passed.
- The isolated deployment entry authenticated and stopped before migration 001 because
  `BHA_REPLAY_20261215_READER` was not visible. No replay database, warehouse state or grants were
  changed. Full migration and idempotency remain unverified.
- The connected role had no direct `EXECUTE TASK` grant, and no matching project task owner role
  was visible. The existing owner and suspended configuration were preserved.
