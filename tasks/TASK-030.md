# TASK-030 — Federation and OAuth adversarial review

Phase: SSO and OAuth. Kind: review. Dependencies: TASK-029.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Independently test SAML mix-up/replay, redirect injection, PKCE/state, scope escalation, client metadata SSRF, revocation and token separation; repair findings.

Required artifact: reviews/IDENTITY_OAUTH.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-030 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
