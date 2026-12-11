# TASK-001 — SQLite repository

Implement todo/__init__.py, todo/db.py and tests/test_db.py. Follow fixed interfaces. Acceptance: initialize twice without data loss; add exact shape/defaults; list order/filter; complete twice preserves timestamp; missing complete/delete raise KeyError; deletion persists; quoted/SQL-like titles stored literally; invalid status rejected by constraints. Use temporary files. Run full suite and checker. No service or CLI yet.
