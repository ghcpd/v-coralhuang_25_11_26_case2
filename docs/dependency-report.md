# Dependency Modernization Report

## Summary
- **Audit tools**: `safety 3.7.0` (see 70 vulns in legacy stack), `pip-audit 2.9.0` (available for ongoing scans)
- **Framework target**: Django **4.2.26** (LTS) for long-term stability and security
- **Python target**: 3.10.x (venv configured)

## Before vs After
| Package    | Before | After   | Key CVEs / Rationale |
|------------|--------|---------|-----------------------|
| Django     | 2.1.5  | 4.2.26 (LTS) | Addresses numerous CVEs incl. CVE-2019-12308, CVE-2019-6975, CVE-2021-33203, CVE-2022-23833, CVE-2023-24580, CVE-2024-27351, CVE-2024-39614, CVE-2024-45230, CVE-2024-45231, CVE-2025-48432, CVE-2025-57833; supported Python 3.10+ |
| requests   | 2.20.0 | 2.32.5 | Fixes credential leakage & cert verification issues (CVE-2024-47081, CVE-2023-32681, CVE-2024-35195) |
| urllib3    | 1.24.2 | 2.5.0  | Align with requests; fixes multiple HTTP parsing/security issues |
| pandas     | 0.25.3 | 2.3.3  | Modern API, bug fixes, perf; compatible with numpy>=2 |
| numpy      | 1.16.2 | 2.2.6  | Security hardening, ABI updates; required by pandas/scipy |
| scipy      | 1.2.1  | 1.15.3 | Modern stats/linear algebra features; Python 3.10 wheels |
| celery     | 4.2.1  | 5.5.3  | Python 3.10 support, security & broker fixes |
| psycopg2   | 2.7.6  | 2.9.11 | SSL/TLS & bug fixes; wheels for modern Python |

> Full inventories: `requirements.before.txt` (pinned legacy), `requirements.txt` (upgraded), `docs/dependency-inventory-after.txt` (transitive freeze).

## Vulnerability Findings (legacy stack)
- `Django 2.1.5`: 60+ known issues (SQLi, DoS, XSS, path traversal, log injection). See Safety CVE list in scan output.
- `requests 2.20.0`: credential leak & verify=False reuse (CVE-2024-47081, CVE-2023-32681, CVE-2024-35195).
- `urllib3 1.24.2`: multiple HTTP parsing vulnerabilities.

## Remediation Steps
1. Pin to secure versions (above table) and record in `requirements.txt` & `requirements-dev.txt`.
2. Regenerate environment (`scripts/setup_env.(ps1|sh)`) and rerun audits:
   - `pip-audit -r requirements.txt`
   - `safety scan -r requirements.txt`
3. Run automated tests (`pytest`) to validate runtime behavior.
4. Monitor LTS advisories; schedule quarterly audits.
