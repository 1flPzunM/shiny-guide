# TASK-010 — Local infrastructure and CI

Phase: Foundation. Kind: build. Dependencies: TASK-009.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Bring up pinned real PostgreSQL, Redis and selected IdP with health/readiness, synthetic fixtures, least-privilege users and generated local secrets; verify real connections in CI.

Required artifact: compose.yaml. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-010 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
