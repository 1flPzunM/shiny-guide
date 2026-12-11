# Product requirements
P01: Organizations are tenants; users can belong to multiple organizations. Teams belong to one organization. Membership/roles scoped.
P02: Customer web app: sign in, switch organizations, manage memberships, teams, roles, SSO, OAuth/MCP settings with authorization; team-scoped Todo CRUD and completion.
P03: Separate platform admin app/API: tenant provisioning/suspension/restoration, platform staff, security, global OAuth/MCP policy, feature flags, quotas, audit and health. No implicit customer-data access.
P04: OIDC and per-tenant SAML federation using mature maintained IdP/libraries, synthetic local identity provider.
P05: Dynamic OAuth client onboarding, consent, client grants, revocation and separate delegated/machine identities. Prefer compatible current MCP onboarding mechanisms, support controlled DCR compatibility.
P06: Dynamic scoped RBAC/custom roles and permission matrices for human, platform staff, service identities and MCP clients; explicit deny, default deny, grant ceilings, policy versioning.
P07: MCP exposes approved Todo tools; both discovery and execution enforce grants. Registry of MCP tools and servers; external server entries are metadata only in v1, no arbitrary execution. No administrative mutation tools over MCP.
P08: Durable security/business audit, tenant-specific views, correlation IDs; redact secrets.
P09: Reproducible local dev, CI, real integration/browser/MCP tests, observability and recovery.
Out of scope: live deployment, production customer data, payment processing, unrestricted impersonation, custom cryptography, external MCP execution, SCIM, Kubernetes. Sandbox AI reviews substitute for human engineering approval; business workflows may still have simulated consent/approval by authorized test identities.
