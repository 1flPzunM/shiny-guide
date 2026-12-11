# Tenancy
T01: Non-null org UUID on tenant-owned data, team UUID on team data; composite foreign keys prevent cross-tenant references. Request tenant ID is never proof of access.
T02: Stable identity = issuer + subject, not email; verify membership on every relevant operation; switching org requires membership.
T03: PostgreSQL RLS on tenant tables plus application policy checks. Transaction-local tenant context, restricted non-owner/non-BYPASSRLS runtime roles; test pooled reuse, missing context, cross-tenant reads/writes, rollback.
T04: Redis is never authority for permissions or business records; tenant-scoped cache keys; authoritative policy checks every decision, fail closed. Redis loss never increases privilege.
T05: Tenant suspension blocks next authoritative decision. No physical org deletion in v1. Services own databases or schemas, never share writable tables.
