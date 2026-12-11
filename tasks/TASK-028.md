# TASK-028 — OAuth consent and delegated grants

Phase: SSO and OAuth. Kind: build. Dependencies: TASK-027.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Persist client/principal/tenant/team/resource/scopes consent; no escalation beyond live rights; test replay and cross-tenant grant rejection.

Required artifact: services/oauth/grants/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-028 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
