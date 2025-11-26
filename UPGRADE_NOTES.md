# Dependency modernization notes

## Inventory (direct dependencies)
- Django==2.1.5
- requests==2.20.0
- pandas==0.25.3
- numpy==1.16.2
- scipy==1.2.1
- psycopg2==2.7.6
- celery==4.2.1
- urllib3==1.24.2

## Critical CVEs found (summary)
- Django 2.1.5 -> multiple CVEs are known in Django 2.1.x series (SQL injection, DoS via normalization, archive traversal, logging injection). 2.1.x is EOL and should be upgraded.
- urllib3 1.24.2 -> multiple CVEs (older versions contain critical TLS/CRLF issues). Upgrading to 2.x eliminates known issues.

We used `pip-audit` to scan the current packages where feasible; older packages failed to install on Python 3.14 which is typical when pinning very old versions.

## Chosen upgrade targets
- Django==4.2.26 -> LTS (addresses reported CVEs in 4.2.20+ series)
- requests==2.32.5 -> Latest stable
- pandas==2.3.3 -> Latest stable recommended for modern Python
- numpy==2.3.5 -> Latest stable
- scipy==1.16.3 -> Latest stable
- psycopg2==2.9.11 -> Latest stable; for greenfield projects consider psycopg (psycopg3)
- celery==5.5.3 -> Latest stable (5.x)
- urllib3==2.5.0 -> Latest stable

## Rationale for each critical bump
- Django: 2.1.x EOL, contains multiple CVEs and lacks modern security and features. 4.2 LTS provides long-term maintenance and security patches.
- urllib3: 1.24.2 contained several TLS/HTTP vulnerabilities; 2.x removes those and aligns with current requests versions.
- pandas/numpy/scipy: Upgraded to modern major versions compatible with today's Python and with better performance/security fixes.
- celrey/psycopg2/requests: Upgraded to recent stable versions to mitigate known issues and gain features.

## Before → After (summary)
- `Django==2.1.5` -> `Django==4.2.26`
- `requests==2.20.0` -> `requests==2.32.5`
- `pandas==0.25.3` -> `pandas==2.3.3`
- `numpy==1.16.2` -> `numpy==2.3.5`
- `scipy==1.2.1` -> `scipy==1.16.3`
- `psycopg2==2.7.6` -> `psycopg2==2.9.11`
- `celery==4.2.1` -> `celery==5.5.3`
- `urllib3==1.24.2` -> `urllib3==2.5.0`

## Remediation steps
1. Run `pip-audit` to find known CVEs and prioritize upgrades by severity.
2. Bump LTS/stable versions in `requirements.updated.txt`.
3. Run the test suite (pytest + Django tests + data-processing tests) to find regressions.
4. Address any code changes required for API differences (not done here; minimal project provided for test coverage).
5. Use `pip-audit` again to verify no known vulnerabilities remain.

## Notes
- Some old packages (like pandas 0.25.3) cannot be installed on Python 3.14; upgrading is necessary for compatibility.
- Upgrading to new major versions (e.g., Django 4/5 or Celery 4→5) may require code changes; tests help detect regressions.

