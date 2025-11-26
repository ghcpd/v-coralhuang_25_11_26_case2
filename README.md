For reproducible cross-platform testing, use our Dockerfile: build and run tests in a Python 3.11 environment.
	```bash
	docker build -t modernize-test:latest .
	docker run --rm modernize-test:latest
	```
# Dependency Modernization (summary)

This repository implements an example modernization and safety audit for a Python project using the original `requirements.txt` in the repository. The main changes made are:

- Inventory: listed direct dependencies (Django, requests, pandas, numpy, scipy, psycopg2, celery, urllib3).
- CVE scan and recommendations: used `pip-audit` and OSV/NVD references to identify known vulnerabilities and propose upgrades.
- Update: modernized pinned package versions and included test/developer tooling.
- Tests: implemented data-processing functions and minimal Django endpoints plus tests to exercise key deps.
- Cross-platform scripts: `scripts/setup_env.*` and `scripts/run_tests.*` for Windows/macOS/Linux.

Notes:
- The original requirements file was backed up as `requirements-old.txt`.
- The updated pins are in `requirements.txt` and a readable `requirements-updated.txt` is added.

Quick start (Windows PowerShell):
```powershell
.\scripts\setup_env.ps1 requirements.txt
.\.venv\Scripts\Activate.ps1
.\scripts\run_tests.ps1
```

Quick start (macOS/Linux):
```bash
./scripts/setup_env.sh requirements.txt
source .venv/bin/activate
./scripts/run_tests.sh
```

Status summary
- Scripts added: `scripts/` for cross-platform setup and tests.
- New minimal Django app in `webapp/` along with `data_processing.py`.
- Tests under `tests/` exercising computations and web endpoints.
 - For consistent results we recommend using Python 3.11 (or use the provided Dockerfile). Some modern package wheels (NumPy, pandas, etc.) have limited platform support on Python versions newer than 3.11.

Rationale for chosen upgrade targets (short):
- Django==4.2.16 (LTS): long-term support release, security fixes and modern features.
- requests==2.32.5 / urllib3==2.5.0: latest stable releases to avoid CVEs in older versions.
- pandas==2.2.3 / numpy==1.26.3 / scipy==1.11.3: matching modern numeric stack; pandas 2.x works with numpy 1.x.
- psycopg2==2.9.10: up-to-date connection adapter with security fixes.
- psycopg2: optional database driver for PostgreSQL; if needed install `psycopg2-binary` on systems where pg_config is not available.
- celery==5.3.2: new Celery 5.x with bug and security fixes.

Next steps
- Run `pip-audit` against local environment to verify vulnerabilities (script includes `pip-audit` in dev deps).
- Run tests and fix application-specific deprecations after upgrading in a real application codebase.
How to audit dependencies
 - After creating the dev environment and activating the venv, run `scripts/run_audit.ps1` on Windows or run `pip-audit -r requirements.txt --format=columns` on macOS/Linux to produce a summary of known CVEs for pinned packages.

How to generate dependency tree
 - Use `pipdeptree --freeze` in the active venv to generate a frozen dependency list and record transitive dependencies.
