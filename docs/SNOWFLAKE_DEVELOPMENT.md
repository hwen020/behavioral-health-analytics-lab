# Snowflake development manual

## Isolated runtime

Use the existing Snowsight Workspaces worksheet. Verify `CURRENT_ROLE()`, `CURRENT_DATABASE()` and
`CURRENT_WAREHOUSE()`. Run changes only against the acceptance environment described in
[HANDOFF](../HANDOFF.md). Capture the statement and actual output using the protected step index.

1. Stage the public CMS CSV from `data/curated/cms_state_quality.csv` using **Ingestion → Load files
   into a Stage**. The proven isolated path is `VALIDATION.PUBLIC_DATA/cms_state_quality.csv`.
2. Prepare the staging table and CSV format. Run the COPY with explicit column mapping,
   fixed-scale decimal conversion, `ON_ERROR=ABORT_STATEMENT` and `FORCE=FALSE`.
3. Run the CMS MERGE after COPY. Verify row count, distinct keys, missing values, fractional
   estimates and reported zeros. Keep any acceptance replay out of the existing verified CORE table.
4. Check the authorized MART reads with secondary roles disabled and record the expected CORE write
   denial. Remove temporary user role assignments after testing.
5. Confirm the warehouse returns to `SUSPENDED`. See the [test report](SNOWFLAKE_TEST_REPORT.md)
   for Query IDs and evidence locations.

## Failures and fixes

### Manual Task acceptance step 1

In the existing Snowsight worksheet, the operator selected and ran only the session-context SELECT.
The result grid returned one row in 45 ms with `SYSADMIN`, `BHA_ACCEPTANCE_20261211`, and `AUDIT`.
The protected screenshot and operation metadata are in `20261214T2325093600508Z-passed`.
The operator reported an earlier `unexpected SELECT` error because adjacent SQL statements lacked a
semicolon. Adding the delimiter and selecting only the intended statement corrected it. The original
error screenshot was not available. The successful readback is contemporaneous.

### Task configuration readback

From the existing worksheet, `SHOW TASKS` found `VALIDATE_PUBLIC_LOADS`. Projecting the four
metadata columns from `RESULT_SCAN` first failed because the warehouse was suspended. After
temporarily resuming only the dedicated warehouse, the query returned owner `SYSADMIN`, state
`suspended`, warehouse `BHA_ACCEPTANCE_XS_20261211`, and no schedule. The warehouse was suspended
again. Evidence: `20261214T2327515224236Z-checkpoint` and `20261214T2328227505336Z-passed`.

| Failure | Cause | Fix and evidence |
| --- | --- | --- |
| Missing live Virginia benchmark views | An outer `QUALIFY` lacked a window function in its query block. | Replaced it with an ordinary `WHERE` predicate. Live counts were 3 prevalence and 14 CMS rows. |
| Potential precision loss in staged estimates | The prior conversion used the default scale of `TRY_TO_NUMBER`. | Use `TRY_TO_DECIMAL(..., 18, 6)`. The live test preserved 12.340000, NULL and 0.000000. |
| Deployment script did not execute migration streams | It called the API on a cursor and did not iterate the result. | Use and consume `connection.execute_stream`, close yielded cursors, and log actual Query IDs. |
| CMS merge operated on an empty staging table | Migration 004 merged before migration 005 loaded the file. | Move the merge after COPY in 005 and specify the target columns, leaving `loaded_at` to its default. |
| COPY rejected `HBIPS-2` | A deliberate test cast a nonnumeric measure key to NUMBER. | The test correctly aborted the statement. The temporary target stayed empty. |
| Snowflake Task could not execute | The existing owner lacks account-level `EXECUTE TASK`. | The direct SQL check passed. Configure an approved task owner and confirm scheduled history before closing automation. |

For automated execution, use the existing task owner review process. See
[Snowflake task troubleshooting](https://docs.snowflake.com/en/user-guide/tasks-ts) and
[Python connector API](https://docs.snowflake.com/en/developer-guide/python-connector/python-connector-api).
Original evidence is protected. Any manual illustration should be a separately annotated and
irreversibly redacted copy.

## Browser-authenticated CLI replay

The runner accepts `SNOWFLAKE_AUTHENTICATOR=externalbrowser` for configured SAML or
`SNOWFLAKE_AUTHENTICATOR=OAUTH_AUTHORIZATION_CODE` for supported browser OAuth. Specify the account,
role, database and warehouse. Externalbrowser also requires a username. Browser modes do not read
the password variable. Complete authorization only in the official browser page.

Set `SNOWFLAKE_REPLAY_LOCAL_INPUTS=1` for an approved `BHA_REPLAY_` database and its preapproved
`<database>_READER` role. The runner checks role visibility before resource changes, stages the two
curated inputs after migration 001, executes 002–006 in the same session, and suspends the dedicated
warehouse on exit. This describes the replay configuration. Check the test report for what ran live.
Where a project Reader already exists, set `SNOWFLAKE_REPLAY_READER_ROLE` only after verifying that
its existing grants and assignments are appropriate for the isolated replay.

### December 15 replay and statement parsing

The first authenticated replay reached migration 005 after staging both curated inputs. Task DDL
failed with `1003 (42000)` (Query ID `01c91767-030a-8135-0014-052a0004a02a`). Connector
`execute_stream` split the task's single INSERT inside its unnecessary BEGIN/END wrapper. Use
`AS INSERT ... SELECT ...` with one trailing delimiter. Connector 5.4.0 parsed the corrected task
as one statement, and both subsequent live passes completed 001?006 on one connection. See the
[test report](SNOWFLAKE_TEST_REPORT.md#december-15-complete-cli-replay). Protected failure and fix
checkpoints are `20261215T1744315370587Z-failed` and `20261215T1744318245677Z-fixed`.

### Administrator review request for Task acceptance

This request is retained as the approval record. The trial registrant confirmed ownership and
explicitly approved the temporary inheritance relationship to ACCOUNTADMIN for operator access
and rollback. Following formal Agent approval, the task used its dedicated owner and the
minimum privileges below. Two real scheduled attempts received warehouse error `000608`.
The warehouse used a 60-second auto-suspend with auto-resume disabled. A separately approved
one-window change enabled `AUTO_RESUME` and the task passed at 14:14 PST
(`01c91876-020a-7a07-0014-052a0004d0d6`). Cleanup restored the original warehouse setting and task owner,
removed the test schedule and role, and suspended both resources.
See the [test report](SNOWFLAKE_TEST_REPORT.md#december-15-scheduled-quality-task-acceptance)
for screenshots and runtime evidence.

Approve a dedicated owner of `BHA_ACCEPTANCE_20261211.AUDIT.VALIDATE_PUBLIC_LOADS` with account-level
`EXECUTE TASK`, `USAGE` on the isolated database, its CORE and AUDIT schemas and
`BHA_ACCEPTANCE_XS_20261211`, `SELECT` on `CORE.FACT_STATE_QUALITY`, and `INSERT` on
`AUDIT.FACT_DATA_QUALITY`. Scope ownership and object access to this acceptance task. Do not grant
an administrator role to the owner. The account-level grant allows that role to run any task it owns,
so approve the role hierarchy, ownership and cleanup plan together. A bounded scheduling test may
consume trial compute. Capture a successful scheduled run and its Query ID, then suspend the task
and warehouse and revoke test-only assignments and privileges under the approved plan.


## Closeout evidence and release trace

The later original-gap closeout records the Excel Desktop steps, PDF page review, GitHub privacy
scope and annotated evidence in the [deliverable closeout guide](DELIVERABLE_CLOSEOUT.md).

The trial owner approved a bounded execution. The temporary owner used account-level
`EXECUTE TASK`, warehouse and schema `USAGE`, one CORE read and one AUDIT insert. The
temporary role relationship to ACCOUNTADMIN let the operator pause the task and restore
ownership. The approved test created no new permanent role or warehouse.

In the existing Snowsight worksheet, **Run selected** executed the scoped SQL and displayed the
result grid. The task definition is in [migration 005](../sql/snowflake/005_copy_and_validation.sql).
The first two scheduled runs reached Task History with `FAILED` and error `000608`.
The third temporarily set `AUTO_RESUME=TRUE`, used a calendar-specific UTC schedule, and queried
`INFORMATION_SCHEMA.TASK_HISTORY` for the exact scheduled minute. The operator then read the
persisted `AUDIT.FACT_DATA_QUALITY` row, suspended the task, restored SYSADMIN ownership, removed
the schedule and temporary role, restored `AUTO_RESUME=FALSE`, and suspended the warehouse.

1. [Scheduled failure and error evidence](screenshots/snowflake-closeout/01-scheduled-failure.png)
2. [Warehouse configuration fix](screenshots/snowflake-closeout/02-auto-resume-fix.png)
3. [Task History scheduled success](screenshots/snowflake-closeout/03-scheduled-success.png)
4. [Persisted quality audit result](screenshots/snowflake-closeout/04-quality-audit.png)
5. [Cleanup and role-count readback](screenshots/snowflake-closeout/05-cleanup.png)

The copies contain annotated excerpts from contemporaneous captures. Cropping removed the browser
chrome, account URL, other tabs, and unrelated workspace details. The complete original captures
and associated SQL remain in protected local storage. See the [test report](SNOWFLAKE_TEST_REPORT.md)
for the capture IDs and exact Query IDs.

For the release chain, [CI run 49606639064](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/49606639064)
verified runtime commit `52bea6c`. The [final acceptance record](FINAL_ACCEPTANCE.md) ties the
previously verified Render live deployment to `c840e19`, Power BI Desktop and PBIX to `3520676`,
and the published preview to its release. The [development history](agent-engineering/EXECUTION_TIMELINE.jsonl),
[CI history](agent-engineering/CI_HISTORY.csv), and [deployment history](agent-engineering/DEPLOYMENT_HISTORY.csv)
retain earlier steps and attempts. The [project handoff](../HANDOFF.md) records the maintenance freeze.

[Dataset guide and lineage](DATASET_GUIDE.md)
