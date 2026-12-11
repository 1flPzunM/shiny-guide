# TASK-015 — Identity provider bootstrap

Phase: Identity and tenancy. Kind: build. Dependencies: TASK-014.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Configure local provider and synthetic users, distinct customer/platform client/audience, MFA fixture and secure development secrets; verify issuer/JWKS and real login.

Required artifact: infrastructure/identity/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-015 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
