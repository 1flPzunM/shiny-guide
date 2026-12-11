# TASK-027 — Dynamic client onboarding

Phase: SSO and OAuth. Kind: build. Dependencies: TASK-026.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Implement compatible CIMD/pre-registration and controlled DCR as specified by pinned protocol; validate redirect/metadata, SSRF, rate limits and approval policy; prove actual registration.

Required artifact: services/oauth/registration/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-027 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
