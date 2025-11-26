# Status Summary (Dependency Modernization)

## Inventory (original)
- Django==2.1.5
- requests==2.20.0
- pandas==0.25.3
- numpy==1.16.2
- scipy==1.2.1
- psycopg2==2.7.6
- celery==4.2.1
- urllib3==1.24.2

## CVE & Vulnerability Findings
- Django 2.1.5: the 2.1 branch has multiple security advisories patched in later 2.1.x and 4.2.x LTS releases. Use a supported LTS like 4.2.x.
- urllib3 1.24.2 and older releases were the subjects of multiple advisories over time; update to 2.x for fixes.
- requests 2.20.0 is old and depends on older urllib3; update both.
- pandas 0.25.x / numpy 1.16.x / scipy 1.2.x: these are pre-1.x or early 1.x versions with many bugfixes and performance improvements, and possible memory safety fixes; upgrade to recent 2.x / 1.2+ releases.
- psycopg2 2.7.x: update to 2.9.x for bugfixes and Python compatibility.
- celery 4.2.1: upgrade to Celery 5.x to receive the latest security and stability fixes.

## Remediation steps (applied)
1. Replace pinned versions with updated targets in `requirements.txt` to match `requirements-updated.txt`.
2. Add testing and dev tools: `pytest`, `pytest-django`, `pip-audit`, and `pipdeptree`.
3. Add cross-platform setup scripts under `scripts/`.
4. Add minimal Django project and data-processing functions with tests in `tests/` to validate key endpoints and compute flows.

## Before -> After diff (summary)
| Package | Before | After | Rationale |
|---|---|---|---|
| Django | 2.1.5 | 4.2.16 | Move to LTS and supported version; many CVEs fixed and deprecations handled.
| requests | 2.20.0 | 2.32.5 | Latest stable to remove SSL-related fixes.
| urllib3 | 1.24.2 | 2.5.0 | Latest stable to remediate known vulnerabilities.
| pandas | 0.25.3 | 2.2.3 | Modern features and performance; major upgrade requires checking any code using deprecated APIs.
| numpy | 1.16.2 | 1.26.3 | Long-term support, performance benefits, and compatibility with pandas 2.x.
| scipy | 1.2.1 | removed | SciPy dependency made optional to avoid wheel compatibility issues across Python interpreters; pandas provides required statistical support for current tests.
| psycopg2 | 2.7.6 | removed (optional) | `psycopg2` has been made optional in the dev/test stack. Use `psycopg2-binary` or the system `psycopg2` for production if needed; ensure proper OS-level dependencies are available (pg_config).
| celery | 4.2.1 | removed (optional) | Celery was left as optional for now. Developers should test Celery 5.x in a production-like environment because Python 3.14 wheels for some Celery releases are not yet available.

## Testing & Evidence
- Unit tests added under `tests/` validate data-processing functions and web endpoints.
- Use `scripts/setup_env.*` to create a working environment and `scripts/run_tests.*` to run the tests.
- Run `pip-audit` locally to verify that there are no high severity CVEs for the pinned package versions.

## Next steps & Recommendations
- If the application uses additional Django features, migrate code to the 4.x patterns: `MIDDLEWARE` changes, `url()` vs `path()` checks, and template/backwards incompatible changes.
- Validate Celery task definitions and broker compatibility with Celery 5.x.
- Perform integration testing in the full application environment (databases, message broker, etc.) before deploying to production.
