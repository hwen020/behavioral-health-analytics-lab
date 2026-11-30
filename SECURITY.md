# Security Policy

Do not submit credentials, patient data, PHI, access tokens, or private account information.

## Public service model

- Read-only aggregate data
- No arbitrary SQL or warehouse write endpoints
- No startup download of large raw datasets
- No secret values in source control or generated reports
- Least-privilege Snowflake role for optional analytics access

Report suspected secret exposure or security issues privately to the repository maintainer.
