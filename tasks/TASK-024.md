# TASK-024 — Tenant SAML connection configuration

Phase: SSO and OAuth. Kind: build. Dependencies: TASK-023.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Implement tenant-bound trusted metadata, safe import, certificate rotation and connection enable/disable via provider; reject SSRF and cross-tenant updates.

Required artifact: services/identity/saml/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-024 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
