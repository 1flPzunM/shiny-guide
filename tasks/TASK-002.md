# TASK-002 — Business service

Requires TASK-001 done. Implement todo/service.py and tests/test_service.py. Validate all BR-01..06: trim title, accept lengths 1 and 200, reject empty/whitespace/201/non-string; valid status filter or None; reject invalid filter; positive int IDs only, reject bool. Invalid calls leave database unchanged. Test duplicates, idempotency and missing IDs. Run regression suite. No schema/interface changes.
