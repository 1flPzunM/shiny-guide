# TASK-021 — Delegation and matrix mutation APIs

Phase: Identity and tenancy. Kind: build. Dependencies: TASK-020.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Enforce delegation ceiling, no self-escalation, optimistic versions, last owner invariants and audit; concurrent grant/revoke tests.

Required artifact: services/authorization/grants/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-021 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
