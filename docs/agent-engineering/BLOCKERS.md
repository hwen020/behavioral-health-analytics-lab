# Current Blockers

## SAMHSA automated artifact retrieval

Official report and HTML endpoints return an AWS WAF browser challenge. Plain HTTP receives 403;
Chrome preserves the official session but returns challenge HTML before a file. Challenge responses
were not ingested. No CAPTCHA, authentication bypass, or security-control circumvention is attempted.

Impact: NSDUH, URS, TEDS, and N-SUMHSS artifacts are discovered but not downloaded or analyzed.

Required resolution: a user-executed official browser download, a SAMHSA-approved data transfer path,
or a direct machine-readable source supplied by SAMHSA.

## Virginia DBHDS dashboards

The state hospital census/waitlist and CSB dashboards are Power BI Government Cloud embeds with no
confirmed public bulk export or REST endpoint. No invented values were substituted.

Required resolution: a lawful bulk-export link, an official static aggregate publication, or an
authorized DBHDS data request.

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
