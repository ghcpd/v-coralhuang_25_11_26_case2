# Dependency Modernization demo (minimal workspace)

This repository demonstrates an end-to-end dependency modernization exercise.

Key deliverables in this branch:

- Upgraded dependency manifest (`requirements.txt`) -> pinned safer & maintained versions.
- A short LTS-focused UPGRADE_PLAN.md and DEPENDENCY_DIFFS.md describing the rationales.
- Added a tiny Django + Celery demo app in `demo_project/` exercising web endpoints and background tasks.
- Robust, environment-tolerant data processing helpers under `data/processor.py`.
- Tests covering web endpoints and data-processing paths (designed to run even if heavy binary libs are missing).
- Cross-platform setup scripts in `scripts/` and a status report.

Quick start (Windows PowerShell)

```powershell
.\scripts\setup_windows.ps1
.\venv\Scripts\python.exe -m pytest -q
```

Quick start (macOS / Linux)

```bash
./scripts/setup_unix.sh
venv/bin/python -m pytest -q
```

Notes:
- Some heavy numeric packages (pandas/numpy/scipy) may require platform-specific binary wheels or older Python versions (3.10/3.11). The demo code and tests have been made tolerant so CI can run without those wheels (it uses fallbacks/mocks where needed).
