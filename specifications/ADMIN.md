# Administration
ADMIN01: Tenant admin: org settings, invites, teams, versioned role/permission matrix and effective access, SSO connection, OAuth grants, MCP policies, audit, quotas.
ADMIN02: Separate Next.js platform app and Go admin-api; platform identity/audience. Manage provisioning/suspension/restoration, platform staff, global identity and OAuth/MCP onboarding policy, tool/server registry, feature flags, quotas, security events, health, audit.
ADMIN03: UI derives role/action controls from catalog; scope labels, expected version, preview effective access; server rechecks delegation. Platform support default metadata/health only. Require step-up, reason and audit on privileged changes. No unrestricted tenant access.
ADMIN04: PostgreSQL source for flags/quotas, backend enforcement, Redis optional acceleration. No paid billing. Admin interface accessibility, empty/error states, pagination, denial and audit tests.
