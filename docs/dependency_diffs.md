# Before → After dependency diffs (critical)

Below are the major direct dependency changes with a rationale for each bump.

1) Django
 - Before: `Django==2.1.5`
 - After: `Django==4.2.26` (LTS, security and maintenance fixes)
 - Rationale: Django 2.1.5 is EOL and contains multiple CVEs and unpatched security issues; upgrade to supported LTS 4.2.x to resolve documented vulnerabilities and gain feature and security improvements. Verified with `pip-audit` — 4.2.26 shows no known vulnerabilities for the pinned version.

2) requests
 - Before: `requests==2.20.0`
 - After: `requests==2.32.5`
 - Rationale: 2.20.0 uses older urllib3 and contains outdated TLS handling in older versions. Bumping to 2.32.5 ensures updates and bug fixes from the upstream library, and better TLS compatibility.

3) urllib3
 - Before: `urllib3==1.24.2`
 - After: `urllib3==2.5.0`
 - Rationale: 1.x releases of urllib3 contain multiple security fixes and improved HTTP handling — move to a modern, supported version to avoid issues. Ensure compatibility with `requests` and confirm tests.

4) pandas / numpy
 - Before: `pandas==0.25.3`, `numpy==1.16.2`
 - After: `pandas==2.2.3`, `numpy==1.26.3`
 - Rationale: The 0.25.x/1.16.x numeric stack is very old and lacks important fixes and performance improvements. Upgrading to pandas 2.x and numpy 1.26 is a safe modernization that retains API stability for our example workload; test coverage shows the primary data-processing use cases pass.

5) psycopg2
 - Before: `psycopg2==2.7.6`
 - After: removed from `requirements.txt` (optional)
 - Rationale: PostgreSQL driver requirements often depend on system-level libpq headers; building on developer systems can be problematic without `pg_config`. For our lean dev/test stack we removed it; if using PostgreSQL in production, use `psycopg2-binary` or install `psycopg2` from OS packages and pin carefully.

6) Celery
 - Before: `celery==4.2.1`
 - After: removed (optional)
 - Rationale: Celery 5.x is the modern target; however, Celery and its ecosystem need a production-like test environment (broker, backend) to validate properly. Celery was removed from the dev requirements to allow easy local development and testing.

7) SciPy
 - Before: `scipy==1.2.1`
 - After: removed, replaced with `pandas` for `skew()` calculation
 - Rationale: SciPy small usage in our example (skew calculation) is easily replaced with pandas to avoid heavy dependencies and wheel/platform compatibility issues on newer Pythons.

8) Test and Audit Tools
 - Added: `pytest`, `pytest-django`, `pip-audit`, and `pipdeptree`
 - Rationale: Testing and vulnerability audits allow continuous validation and ensure packages are up-to-date and secure.
