# Changelog

## 2025-11-26 - Dependency Modernization
- Upgraded direct dependencies to modern, secure, and supported versions (Django 4.2.26, requests 2.32.5, urllib3 2.5.0, pandas 2.2.3, numpy 1.26.3)
- Removed heavy or build-sensitive dependencies from the dev stack: `psycopg2` and `celery` (now optional). For PostgreSQL/production deployments, ensure the driver is installed and pinned appropriately.
- Replaced SciPy usage by pandas' `skew()` method to avoid heavy SciPy dependency.
- Added `pytest`, `pytest-django` test suite and example Django app with endpoints used in the tests.
- Added cross-platform environment scripts and Dockerfile for reproducible builds.
- Added initial `pip-audit` and `pipdeptree` dev tooling to help validate vulnerabilities and dependency tree.
