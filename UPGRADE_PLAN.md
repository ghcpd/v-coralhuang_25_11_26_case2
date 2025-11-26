# Dependency upgrade plan

Summary of selected upgrade targets and rationale (safe, LTS, and compatibility focused):

- Django: 4.2.12 (4.2 is the current LTS line — chosen for long-term support and security backports)
- requests: 2.31.0 (latest stable 2.x line; keeps compatibility with urllib3 1.26)
- urllib3: 1.26.16 (stable and widely used in the 1.26.x family — resolved several redirect/host verification issues)
- numpy: 1.24.4 (stable 1.x series compatible with pandas 1.5)
- pandas: 1.5.3 (1.5.x is a stable line with fewer breaking changes than 2.x)
- scipy: 1.10.1 (recent stable patch to avoid older 1.2 security/bug issues)
- psycopg2: 2.9.6 (newer, maintained 2.9 series)
- celery: 5.2.7 (migrate to Celery 5 line for improved security and active maintenance)

Rationale:
- All previous pinned versions were EOL and many have security and maintenance gaps. The chosen versions favor LTS or well-supported stable branches to minimize breaking changes while removing known security problems.
- Where possible, minor/patch-level upgrades within the same major version are favored (e.g., pandas 1.5.x) unless a major upgrade is required for security or compatibility.

Next steps:
- Implement a small sample app + tests that exercise web endpoints + data processing using these deps.
- Run tests in CI and locally on Windows/macOS/Linux using environment scripts.
