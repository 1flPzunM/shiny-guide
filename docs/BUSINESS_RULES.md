# Business rules

BR-01: Positive integer ID, title trimmed of outer whitespace, 1–200 Unicode characters, status pending or completed, UTC created_at.
BR-02: New tasks pending; duplicate titles allowed.
BR-03: List ascending ID, optional status filter.
BR-04: Complete idempotently; preserve title and timestamp.
BR-05: Delete permanently. Missing complete/delete raises KeyError.
BR-06: Invalid title, status or nonpositive/noninteger ID at service raises ValueError; bool invalid as ID. Failed calls leave data unchanged.
BR-07: Persistence across process restarts. No personal data, accounts, remote access or concurrency SLA.
