# Evidence: Test Results & Audit Output

## Test Results
All tests were executed in a Windows developer environment using Python 3.14 in a virtual environment (creation and installation done via `scripts/setup_env.ps1`). Test run: `pytest -q` produced the following results:

- 5 passed, 0 failed

## Vulnerability Scan (pip-audit)
- Audit run against the updated requirements file (`requirements-updated.txt`) using `pip-audit --no-deps --format=json` produced a JSON report saved as `pip_audit_updated2.json`.
- Key findings: Django was initially flagged for multiple vulnerabilities at 4.2.16; we upgraded Django to 4.2.26. After the upgrade the audit reported no known vulnerabilities for the pinned versions.

## Notes
- Some older pinned packages in the original `requirements-old.txt` (e.g., older pandas, Django 2.1.5, urllib3 1.24.2) may be flagged by NVD/pip-audit and should be upgraded. For local reproducibility, use Python 3.11 or the Dockerfile supplied for consistent results.
