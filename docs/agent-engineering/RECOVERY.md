# Recovery Guide

## Resume order

1. Read `TASK_STATUS.json`, this file, and `BLOCKERS.md`.
2. Use the existing source checkout; do not redownload CMS or rebuild from raw unless a manifest
   checksum, curated file, or official refresh requirement has changed.
3. Run the publication gate from the repository root:

```powershell
$env:PYTHONPATH = "$PWD;$env:PYTHONPATH"
python -m scripts.build_from_curated
pytest -q
python scripts\privacy_scan.py
ruff check .
```

4. Check `git status`, `git log -5`, and GitHub CI before making new changes.

## Verified checkpoint

For the newer isolated worktree at `8ddbaa2`, see
[continuation evidence](CONTINUATION_2026-12-08.md). The checkpoint below describes the
historical preview and includes raw artifacts and a warehouse that are absent from the isolated
checkout.

- Repository: `https://github.com/hwen020/behavioral-health-analytics-lab`
- Live demo: `https://behavioral-health-analytics-lab.onrender.com`
- Current preview release: `v0.2.0-preview`
- CMS artifacts: 3 downloaded and checksummed
- SAMHSA official interactive exports: 5 CSV exports
- DBHDS official PDFs: 3 reports downloaded and page-cited
- Curated data: 181 NSDUH rows, 14 state-system rows, 10 TDO years, 6 DBHDS snapshots,
  21,165 facility-measure rows, 728 state-measure rows, and 1,411 facilities
- Warehouse: 10 analytical tables
- Tests: 26 passing
- Reconciliation: 17 checks passing
- CI: passing
- Deployment: live and browser-verified
- Latest GitHub CI: `https://github.com/hwen020/behavioral-health-analytics-lab/actions/runs/47231664258`
- Latest Render deployment commit: `e62927ada90b4f0340747ceff50d5830bcb0efee`
- NSDUH raw interactive exports remain outside Git; versioned curated aggregates and checksums are
  committed.

## Safe next priorities

1. Extend SAMHSA through the official Data Tools export controls for additional lawful outcomes.
2. Extend DBHDS only from official static reports or a confirmed public export.
3. Improve coverage-oriented tests and research documentation without inventing observations.
4. Run Power BI validation after a human approves the official installer UAC prompt and disk has space.
5. Run Snowflake validation only if authorized environment variables are explicitly configured.

## Do not redo

- CMS facility/state/national download and checksum validation
- CMS wide-to-long transformation
- DuckDB build
- Render service creation
- GitHub repository and preview release creation
- desktop and 390px initial browser acceptance

## Known failure causes

- SAMHSA plain HTTP: 403; browser request returns AWS WAF challenge.
- DBHDS: no confirmed public bulk export behind government Power BI embeds.
- Power BI: Microsoft installer requires Windows UAC.
- Snowflake: no authorized account configuration.
- New Power BI Desktop and PBIX results must not be claimed until runtime refresh succeeds.
