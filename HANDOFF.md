# Behavioral Health Snowflake handoff

Acceptance database: `BHA_ACCEPTANCE_20261211`. Warehouse: `BHA_ACCEPTANCE_XS_20261211`.
Use the existing Snowsight worksheet and verify the current role and database. Formal release evidence
starts at `c840e19`. Check the working-tree diff before continuing. Local Snowflake changes do not
change the dashboard, published datasets or Power BI input tables.

## Resume point

The December 15 full CLI replay is complete. Connector 5.4.0 ran migrations 001?006 twice on one
browser-authenticated SYSADMIN connection in `BHA_REPLAY_20261215`, with the approved
`BHA_ACCEPTANCE_READER_20261211` scoped to that replay. The second pass preserved both fact tables.
See the [test report](docs/SNOWFLAKE_TEST_REPORT.md) for counts, Query IDs and warehouse suspension.
No new authentication or replay is needed unless the migration or inputs change.

The sole runtime gate is scheduled execution of the original acceptance quality task. Resume only
after the restricted owner plan in the [development manual](docs/SNOWFLAKE_DEVELOPMENT.md#administrator-review-request-for-task-acceptance)
is formally approved. The previous persistent grant proposal was rejected by automated review.
The passing CLI replay created a suspended task in the replay database.

**2026-12-15 03:10 UTC · scheduled run 20261215T0309076519889Z · PARTIAL**

Clean baseline `5b32ea7`. The offline runner exposed no interactive browser windows,
Snowflake profile, `SNOWFLAKE_*` variables or `snow` command. Python 3.8 and 3.12
lacked the connector. No login, SQL, grants or resource changes occurred. The task and
warehouse readbacks below are historical. Before and failure captures and incremental
backup were denied access to the protected evidence directory. Screenshots are missing.

1. Resume in an authorized session with protected evidence access. Check the isolated
   target, internal stage and original prevalence delta before running
   `python scripts/deploy_snowflake.py` with the connector and approved environment.
   That offline run preceded browser-authentication support. See the current checkpoint above.
   Checkpoint before deployment and immediately after confirmed changes.
2. In the existing worksheet run
   `SHOW TASKS LIKE 'VALIDATE_PUBLIC_LOADS' IN SCHEMA BHA_ACCEPTANCE_20261211.AUDIT;`.
   Migration 005 defines 04:15 UTC and suspends the task. Verify the live schedule.
   In Snowsight role administration, verify a separately approved restricted owner,
   account EXECUTE TASK, warehouse and database/schema USAGE, SELECT on
   `CORE.FACT_STATE_QUALITY` and INSERT on `AUDIT.FACT_DATA_QUALITY`.
   Do not retry the rejected elevated-role plan.

Manual collaboration checkpoint: the operator ran the session-context SELECT in the existing
Snowsight worksheet. It returned one row in 45 ms with role `SYSADMIN`, database
`BHA_ACCEPTANCE_20261211` and schema `AUDIT`. The protected screenshot is in
`20261214T2325093600508Z-passed`. Do not rerun this query unless the session changes.
Autonomous task readback: `VALIDATE_PUBLIC_LOADS` is owned by `SYSADMIN`, is suspended,
uses `BHA_ACCEPTANCE_XS_20261211` and has no schedule. A projection through `RESULT_SCAN`
required compute in this session. The dedicated warehouse was temporarily resumed and was
verified suspended again. Protected evidence: `20261214T2328227505336Z-passed`.
1. Read the [test report](docs/SNOWFLAKE_TEST_REPORT.md) for passing queries and the
   [development manual](docs/SNOWFLAKE_DEVELOPMENT.md) for the failure-to-fix sequence.
2. The remaining automation gate is a genuine scheduled execution of `AUDIT.VALIDATE_PUBLIC_LOADS`.
   Its original owner was `SYSADMIN`, and the actual error was `Cannot execute task , EXECUTE TASK
   privilege must be granted to owner role`. Account-level authorization was rejected by automated
   review for a plan that would retain an elevated role. Obtain a separately approved restricted
   owner configuration before any authorization change. The SQL body has already passed directly.
3. When an approved owner is in place, verify its scoped object privileges and the task schedule.
   Observe an actual scheduled Task History row with source `SCHEDULE`, state `SUCCEEDED` and a
   Query ID, then inspect the persisted audit row. Suspend the task and warehouse and verify both.
Avoid rerunning the verified IPF load, CMS duplicate/rejection cases, Reader checks, PBIX or Render
checks unless a relevant input changes. Keep the warehouse suspended between runs. The raw screenshots
are indexed in the existing protected Behavioral Health evidence tree. Do not publish those originals.
