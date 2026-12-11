# Authorization
A01: Default deny; explicit deny overrides allow; unknown action/resource, missing scope, inactive principal/tenant, expired grant or unavailable authority => deny.
A02: Platform, org, team and machine domains separated. Org grants cover teams only in that org. Team grants cover one team. Platform roles never imply tenant business access.
A03: Every service checks action, verified identity, current membership/grants, policy version, tenant/team/resource scope and active status. Gateway alone insufficient.
A04: Delegated MCP allow = current human permission AND valid client grant AND token scope/audience AND tenant/team policy AND enabled tool. Machine identity uses its own explicit bounded grants. Revocation blocks new authoritative decisions even with unexpired token; specify in-flight semantics in architecture.
A05: Delegation requires explicit grant authority and ceiling. No self-escalation, tenant-to-platform grants, removal of last org owner or audit disable. Immutable built-in role templates; custom roles use catalog IDs.
A06: Versioned, transactional permission edits with optimistic version, audit, effective permission explanation and independent negative tests.
A07: Support access disabled by default; if implemented, narrow read-only scope, explicit reason, expiry, independent authorized staff approval in simulated application flow; no impersonation. This is a product security control, not a human development gate.
