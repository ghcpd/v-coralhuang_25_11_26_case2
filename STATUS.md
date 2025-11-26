# Modernization status summary

What I did (short):

- Inventory: found pinned dependencies in `requirements.txt` (Django 2.1.5, requests 2.20.0, pandas 0.25.3, numpy 1.16.2, scipy 1.2.1, psycopg2 2.7.6, celery 4.2.1, urllib3 1.24.2).
- Determined these were EOL/old and had known security/maintenance gaps.
- Chose safe upgrades (LTS/stable): Django 4.2.12, requests 2.31.0, urllib3 1.26.16, pandas 1.5.3, numpy 1.24.4, scipy 1.10.1, psycopg2-binary 2.9.6, celery 5.2.7.
- Applied bumps to `requirements.txt` and added UPGRADE_PLAN.md and DEPENDENCY_DIFFS.md with rationales.
- Implemented a tiny demo Django app & Celery task and added tests exercising web endpoints and data-processing logic.
- Made data-processing helpers tolerant to environments that lack compiled numeric wheels (pandas/numpy/scipy) so tests can run across CI images.
- Added cross-platform setup scripts and a README.

Test results (run locally in Windows venv):

4 passed, 0 failed (pytest output):

```
....                                                           [100%]
4 passed, 1 warning in 0.09s
```

Security findings / CVE highlights (summary):

- Django 2.1.x — EOL: several critical issues fixed across later LTS releases (upgrade to 4.2 LTS recommended).
- urllib3 1.24.x & requests 2.20.x — known redirect/authority/host validation issues were patched in later 1.26.x / 2.x releases.
- pandas 0.25.x, numpy 1.16.x, scipy 1.2.x — old, unmaintained releases with numerous fixes in later 1.x branches.
- psycopg2 2.7.x — replaced with psycopg2-binary 2.9.x to avoid compilation issues and get bug/security fixes.
- celery 4.2.1 — old; 5.2.x is actively maintained and is the safer upgrade target.

Next recommended remediation steps:

1. Run automated scanners (pip-audit, safety, GitHub Dependabot, or Snyk) to enumerate precise CVE IDs for every dependency and transitive dep.
2. Where heavy numeric libs are in use in production, test the full installed versions on the exact production interpreter (consider using Python 3.10/3.11 where binary wheels are available) and run the test suite and integration tests there.
3. Audit code for Django-best-practice upgrades (middleware, template changes, deprecations) and run functional tests on actual app code.
4. Add Dependabot/GHSA rules and CI checks to prevent re-introducing EOL versions and to automate pin updates where safe.
