# TASK-016 — OIDC login and session lifecycle

Phase: Identity and tenancy. Kind: build. Dependencies: TASK-015.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Implement server session, login callback, PKCE/state/nonce, token validation/rotation/logout; test tampered tokens, wrong issuer/audience and CSRF.

Required artifact: services/identity/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-016 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
