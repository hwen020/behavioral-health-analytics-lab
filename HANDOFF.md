# Behavioral Health Snowflake handoff

Acceptance database: `BHA_ACCEPTANCE_20261211`. Warehouse: `BHA_ACCEPTANCE_XS_20261211`.
Use the existing Snowsight worksheet and verify the current role and database. Formal release evidence
starts at `c840e19`. Check the working-tree diff before continuing. Local Snowflake changes do not
change the dashboard, published datasets or Power BI input tables.

## Resume point

Manual collaboration checkpoint: the operator ran the session-context SELECT in the existing
Snowsight worksheet. It returned one row in 45 ms with role `SYSADMIN`, database
`BHA_ACCEPTANCE_20261211` and schema `AUDIT`. The protected screenshot is in
`20261214T2325093600508Z-passed`. Do not rerun this query unless the session changes.
Autonomous task readback: `VALIDATE_PUBLIC_LOADS` is owned by `SYSADMIN`, is suspended,
uses `BHA_ACCEPTANCE_XS_20261211` and has no schedule. A projection through `RESULT_SCAN`
required compute in this session. The dedicated warehouse was temporarily resumed and was
verified suspended again. Protected evidence: `20261214T2328227505336Z-passed`.
No CLI authentication configuration was visible. The deployed SQL now binds the configured
database and warehouse, and derives an isolated Reader role when using a nondefault database.
Resume with an authorized CLI connection and approved task owner configuration.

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
4. The Python connector runner has targeted local test coverage. A complete authenticated CLI replay
   of migrations 001–006 is a separate acceptance item. Use an approved database and stage, confirm
   inputs are provisioned before replay, and audit the object names in the migration scripts.

Avoid rerunning the verified IPF load, CMS duplicate/rejection cases, Reader checks, PBIX or Render
checks unless a relevant input changes. Keep the warehouse suspended between runs. The raw screenshots
are indexed in the existing protected Behavioral Health evidence tree. Do not publish those originals.
