# Dependency diffs (before → after)

Below are the critical dependency bumps we applied, why the upgrade is needed, and the expected effect.

- Django 2.1.5 -> 4.2.12 (LTS)
  - Why: 2.1 is EOL, lacks many security fixes and modern features; 4.2 is the current LTS line receiving security backports.
  - Effect: Includes security fixes and modern API improvements. Some backward-incompatible changes to middleware/views/templates might require code changes if an application exists.

- requests 2.20.0 -> 2.31.0
  - Why: 2.20 is old; later versions fixed numerous security issues around redirection and low-level TLS/connection handling.
  - Effect: More secure default behavior, improved compatibility with latest urllib3.

- urllib3 1.24.2 -> 1.26.16
  - Why: 1.24 had known issues with redirects and hostname verification that were patched in later 1.26.x releases.
  - Effect: Better handling of redirects and security checks; necessary for safe use of requests.

- pandas 0.25.3 -> 1.5.3
  - Why: 0.25.x is outdated; 1.5.x brings performance and bug/security fixes and supports modern numpy.
  - Effect: Data processing APIs mostly stable; some deprecated behavior removed — tests will confirm behavior.

- numpy 1.16.2 -> 1.24.4
  - Why: Many performance improvements and bug/security fixes since 1.16; needed to support pandas 1.5.
  - Effect: Faster numeric code, better platform support and fewer bugs.

- scipy 1.2.1 -> 1.10.1
  - Why: Old release containing multiple bug fixes; 1.10.x is more robust.
  - Effect: Fewer numerical edge-case bugs; tests will verify consistency.

- psycopg2 2.7.6 -> 2.9.6
  - Why: Newer psycopg2 includes important fixes and better DB adapters; 2.9 improves compatibility and maintenance.
  - Effect: More reliable DB connectivity and maintained security surface.

- celery 4.2.1 -> 5.2.7
  - Why: Celery 4 is unsupported; 5.2 is the current stable line. 5.x changes worker/serializer defaults and improves reliability.
  - Effect: Some API/behavioral changes; preferred for security and active maintenance.
