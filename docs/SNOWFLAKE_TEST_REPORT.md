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

## December 15 scheduled quality task acceptance

| Result | Evidence |
| --- | --- |
| Automatic trigger at 14:14 PST | Task History `SCHEDULE / SUCCEEDED`, Query ID `01c91876-020a-7a07-0014-052a0004d0d6` |
| Persisted quality result | `state-quality-unique-2026-12-15 14:14:00.376 -0800`, `cms_ipfqr_state`, `PASS`, `0 duplicate keys` |
| Cleanup | Task suspended with SYSADMIN ownership restored and test schedule removed. Temporary role count 0. Warehouse suspended, with `AUTO_RESUME=FALSE` restored and 60-second auto-suspend preserved. |

The preceding scheduled runs failed with warehouse error `000608`, Query IDs
`01c9177f-030a-8151-0014-052a0004c0ea` and `01c91873-020a-75c8-0014-052a0004301a`.
The warehouse readback showed `AUTO_RESUME=FALSE` and a 60-second auto-suspend. The separately
approved correction enabled auto-resume only for one isolated schedule window and restored it
during cleanup. The isolated role had account-level `EXECUTE TASK`, scoped warehouse and data
privileges, and a temporary grant to ACCOUNTADMIN for operator access and cleanup. The trial owner
explicitly authorized the role relationship after the earlier review rejection.

Protected checkpoints: warehouse error/configuration `20261215T2212208188286Z-failed`,
permission and configuration `20261215T2212590312384Z-development`, scheduled history
`20261215T2214298071901Z-checkpoint`, quality row `20261215T2214357850758Z-checkpoint`,
rollback `20261215T2214478350628Z-checkpoint`, Task and Warehouse readbacks
`20261215T2215059694713Z-passed` and `20261215T2215120012235Z-passed`.

## December 15 complete CLI replay

Connector 5.4.0 ran migrations 001?006 twice in a single browser OAuth session as SYSADMIN.
The isolated target was `BHA_REPLAY_20261215` with the existing scoped Reader. The runner uploaded
the curated prevalence delta and CMS CSV. The baseline IPF reconciliation remains the prior evidence
above. The earlier missing Reader preflight and expired OAuth callback stopped before migration SQL.

| Check | Pass 1 Query ID | Pass 2 Query ID | Result in both passes |
| --- | --- | --- | --- |
| Prevalence delta | `01c91768-030a-7f81-0014-052a00044172` | `01c91768-030a-7f81-0014-052a00044196` | 181 rows and unique keys, 0 NULL, 181 fractional, 0 zeros |
| CMS quality | `01c91768-030a-7ea9-0014-052a0003c0fe` | `01c91768-030a-75e3-0014-052a000460da` | 728 rows and unique keys, 11 NULL, 238 fractional, 1 zero |
| CMS natural-key duplicate groups | `01c91768-030a-75e3-0014-052a000460be` | `01c91768-030a-7a9c-0014-052a0004518e` | 0 |

Both tables retained their aggregate data hashes and maximum load timestamps. The same process
suspended `BHA_ACCEPTANCE_XS_20261211` on exit (Query ID `01c91768-030a-7e85-0014-052a0003e142`).
The protected full log is `cli-closeout-20261215T174357Z.txt`. The replay task remained suspended.
Prior release `8c7076b` passed both jobs on
[run 49598974322](https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/49598974322).
