# TASK-003 — CLI

Requires TASK-002 done. Implement todo/__main__.py and tests/test_cli.py. Subprocess tests with temporary database: add/list/filter/complete/delete across processes, exact JSON, default DB (temporary cwd with PYTHONPATH), help, invalid title/status/ID, missing record exit 2, unexpected database error exit 1, no success JSON on failure. Preserve previous tests. No web UI.
