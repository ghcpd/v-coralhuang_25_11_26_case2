# Modernized Django Stack

This repository now ships a secure, tested Django **4.2 LTS** project (`modernapp`) with refreshed dependencies and regression coverage for key web and data-processing paths.

## Quickstart

### Windows (PowerShell)
```powershell
# From repo root
scripts\setup_env.ps1 -RunTests
```

### macOS/Linux (bash)
```bash
# From repo root
./scripts/setup_env.sh --run-tests
# or RUN_TESTS=1 ./scripts/setup_env.sh
```

Both scripts create `.venv`, install `requirements-dev.txt`, run migrations (SQLite), and optionally execute tests.

## Endpoints
- `GET /health` – health check with version
- `POST /stats` – JSON `{ "values": [..] }` → summary stats via pandas/numpy/scipy
- `POST /stats-task` – same as `/stats` but processed via Celery (memory broker, eager mode in settings)

## Tests
- Framework: `pytest`, `pytest-django`
- Coverage: data-processing (`compute_stats`), HTTP endpoints (`/health`, `/stats`), Celery task, `requests` integration, `psycopg2` import
- Run: `python -m pytest`

## Security & Dependency Management
- Current pins: see `requirements.txt`, dev tools in `requirements-dev.txt`
- Before/after & CVEs: `docs/dependency-report.md`
- Full inventory: `docs/dependency-inventory-after.txt`
- Audit commands:
  - `pip-audit -r requirements.txt`
  - `safety scan -r requirements.txt`

## Notes
- Default DB: SQLite (file `db.sqlite3`). Configure PostgreSQL by updating `modernapp/settings.py` and environment variables.
- Celery uses in-memory broker/backends for simplicity; adjust for production.
- Python target: 3.10.x (venv created by scripts).

## Repository Layout
- `modernapp/` – Django project & `core` app
- `tests/` – pytest suite
- `scripts/` – cross-platform setup
- `docs/` – dependency report & inventory
- `requirements*.txt` – pinned dependencies
