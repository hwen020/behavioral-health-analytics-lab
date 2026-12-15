# Current Blockers

## SAMHSA automated artifact retrieval

The main `www.samhsa.gov` report and HTML endpoints return an AWS WAF browser challenge. Plain HTTP
receives 403; challenge responses were not ingested. The separate official
`datatools.samhsa.gov/saes/state` host is accessible and its official CSV export controls were used
for NSDUH state and national aggregates. No CAPTCHA, authentication bypass, or security-control
circumvention is attempted.

The closeout obtained the official CY2024 TEDS reports and reused the Virginia FY2025 URS and
2025 N-SUMHSS PDFs. Those aggregate results join the prior NSDUH analysis. Other product
vintages and detailed comparable outcome series remain incomplete.

Required resolution for the remaining products: a user-executed official browser download, a
SAMHSA-approved data transfer path, or a direct machine-readable source supplied by SAMHSA.

## Virginia DBHDS dashboards

The state hospital census/waitlist and CSB dashboards are Power BI Government Cloud embeds with no
confirmed public bulk export or REST endpoint. Static official sources now provide the FY2024/FY2025
annual reports and 2026 Bed Census aggregates; those are ingested with page citations. No dashboard
values or invented time series were substituted.

The public Locations Served directory now supplies 40 board/authority entries and their listed
localities. It does not supply deployment dates, population denominators or board-level metrics.
Dashboard-only measures still require a lawful bulk export, a comparable official publication
or an authorized DBHDS data request.

## Historical Power BI Desktop installation checkpoint

Microsoft's official Power BI Desktop installer was located and hash-verified. It required Windows
administrator/UAC confirmation; the unattended install was stopped at that boundary and did not
complete. PBIP/DAX/M/theme source artifacts remain available, but runtime refresh and PBIX export are
not yet verified.

Subsequent Desktop refresh, slicer and PBIX evidence closed this runtime item.
See the [final acceptance matrix](../FINAL_ACCEPTANCE.md).

## Historical Snowflake runtime checkpoint

No Snowflake account environment configuration is available. SQL is executable but has not been
connected, and no paid service has been created.

The subsequent isolated runtime, two-pass CLI, scheduled Task and cleanup checks passed.
See the [Snowflake test report](../SNOWFLAKE_TEST_REPORT.md).

## Public deployment

Resolved on 2026-11-30. The independent Render Free service is live at
`https://behavioral-health-analytics-lab.onrender.com`; HTTPS home, health endpoint, desktop
navigation, filters, CSV download, and 390px overflow checks passed.
