# Current Blockers

## SAMHSA automated artifact retrieval

The main `www.samhsa.gov` report and HTML endpoints return an AWS WAF browser challenge. Plain HTTP
receives 403; challenge responses were not ingested. The separate official
`datatools.samhsa.gov/saes/state` host is accessible and its official CSV export controls were used
for NSDUH state and national aggregates. No CAPTCHA, authentication bypass, or security-control
circumvention is attempted.

Impact: NSDUH AMI, SMI, and MDE aggregates were analyzed; URS, TEDS, and N-SUMHSS files remain
discovered but not downloaded or analyzed.

Required resolution for the remaining products: a user-executed official browser download, a
SAMHSA-approved data transfer path, or a direct machine-readable source supplied by SAMHSA.

## Virginia DBHDS dashboards

The state hospital census/waitlist and CSB dashboards are Power BI Government Cloud embeds with no
confirmed public bulk export or REST endpoint. Static official sources now provide the FY2024/FY2025
annual reports and 2026 Bed Census aggregates; those are ingested with page citations. No dashboard
values or invented time series were substituted.

Required resolution for dashboard-only measures: a lawful bulk-export link, another official static
aggregate publication, or an authorized DBHDS data request.

## Power BI Desktop runtime

Microsoft's official Power BI Desktop installer was located and hash-verified. It required Windows
administrator/UAC confirmation; the unattended install was stopped at that boundary and did not
complete. PBIP/DAX/M/theme source artifacts remain available, but runtime refresh and PBIX export are
not yet verified.

Required human action: approve the Windows UAC prompt for official Microsoft Power BI Desktop setup,
then rerun the Power BI validation script.

## Snowflake runtime

No Snowflake account environment configuration is available. SQL is executable but has not been
connected, and no paid service has been created.

## Public deployment

Resolved on 2026-11-30. The independent Render Free service is live at
`https://behavioral-health-analytics-lab.onrender.com`; HTTPS home, health endpoint, desktop
navigation, filters, CSV download, and 390px overflow checks passed.
