# Dependency Modernization - Summary

This repository contains a minimal example project and scripts used to modernize dependencies.

## What I did
- Collected current dependencies from `requirements.txt`.
- Created an upgraded dependency set `requirements.updated.txt` with modern LTS/stable versions.
- Installed upgraded dependencies in a venv and verified with `pip check` and `pip-audit`.
- Implemented minimal regression tests:
  - A Django endpoint test (`/api/ping/`) using `pytest-django`.
  - Data-processing tests using `pandas`, `numpy` and `scipy`.
- Executed tests and recorded passing results.
- Added cross-platform setup scripts: `setup_windows.ps1` and `setup_unix.sh`.

## How to reproduce (Windows)
1. Open PowerShell
2. `.\\


















4. Consider pinning minor/patch versions in `requirements.updated.txt` and use Dependabot or Renovate to keep them updated.3. Consider migrating to `psycopg` (psycopg3) for new projects; requires code changes.2. Add more tests to cover real endpoints and business logic.1. Review codebase for Django 4.x or later breaking changes if upgrading a real project (middleware, class-based views, etc.).## Next steps & recommendations- All regression tests pass on a modern Python environment (Python 3.14 in our run).- pip-audit scan after upgrades: no known vulnerabilities found for updated set (minimum Django vulnerabilities fixed by upgrading to 4.2.26).## Status3. `pytest -q`2. `source .venv/bin/activate`1. `bash setup_unix.sh`## How to reproduce (macOS / Linux)4. `pytest -q`3. `& .\\.venv\Scripts\Activate.ps1`un setup_windows.ps1`