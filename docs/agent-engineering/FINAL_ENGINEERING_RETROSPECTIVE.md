# Final Engineering Retrospective

## Completed

- Public repository, CI, and a Render Free service
- Real CMS IPFQR acquisition, transformation, analysis, warehouse, exports, and reports
- 21,165 facility-measure and 728 state-measure observations
- Desktop browser and 390px mobile verification
- 11 automated tests, lint, privacy scanning, workbook generation, and PDF generation
- Snowflake SQL and Power BI source artifacts with honest runtime limitations

## Most difficult issues

1. **SAMHSA anti-automation controls:** plain requests returned 403 and browser navigation reached an
   AWS WAF challenge. The implementation did not bypass the control; challenge HTML was rejected.
2. **Fresh-checkout module imports:** GitHub CI exposed a package-path difference not present in the
   local configured environment. A job-level `PYTHONPATH` corrected clean-checkout behavior.
3. **Container import path:** Render initially served Streamlit but failed to resolve `src`. Setting
   `PYTHONPATH=/app` fixed the container and was browser-verified.
4. **Power BI installation:** Microsoft setup was downloaded and hash-verified but required Windows
   UAC. Runtime validation remains blocked.

## Evidence discipline

No challenge page, inferred DBHDS value, or fabricated PBIX was treated as valid data. Preview status
reflects genuine completed outputs and explicit blockers.
