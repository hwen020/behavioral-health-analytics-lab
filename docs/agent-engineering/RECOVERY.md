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

- Repository: `https://github.com/hwen020/behavioral-health-analytics-lab`
- Live demo: `https://behavioral-health-analytics-lab.onrender.com`
- Preview release: `v0.1.0-preview`
- CMS artifacts: 3 downloaded and checksummed
- Curated data: 21,165 facility-measure, 728 state-measure, 1,411 facility rows
- Warehouse: 7 analytical tables
- Tests: 15 passing
- Reconciliation: 9 checks passing
- CI: passing
- Deployment: live and browser-verified

## Safe next priorities

1. Add a small official SAMHSA aggregate only if a lawful machine-readable URL becomes available.
2. Add verified DBHDS aggregate only if an official public export/static document is found.
3. Improve coverage-oriented tests and research documentation without inventing observations.
4. Run Power BI validation after a human approves the official installer UAC prompt.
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
