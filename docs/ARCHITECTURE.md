# Architecture

Python 3.11+ standard library only; SQLite via sqlite3. Package todo with db.py (repository), service.py (validation), __main__.py (argparse CLI). CLI depends on service; service depends on db; db never imports service or CLI. Schema canonical in contracts/schema.sql; load relative to checkout. Tests use unittest and isolated temporary databases. Run from repository root. Integer IDs, UTC timestamps, parameterized SQL, transactions per mutation, ascending ID ordering, physical deletion. No network or third-party packages. Contract changes require approval.
