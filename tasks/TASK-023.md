# TASK-023 — Tenant and authorization adversarial review

Phase: Identity and tenancy. Kind: review. Dependencies: TASK-022.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Independently attack cross-org/team IDs, pooled RLS, forged context, privilege escalation, stale roles, Redis outage, last owner and audit redaction; add real negative tests and repair.

Required artifact: reviews/TENANCY_AUTHZ.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-023 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
