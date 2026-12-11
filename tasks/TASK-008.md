# TASK-008 — Go workspace and service skeleton

Phase: Foundation. Kind: build. Dependencies: TASK-007.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Create pinned Go modules/workspace, shared error/log/context libraries and real health endpoint tests; no fake implementation; register build, vet, race gates.

Required artifact: services/go.mod. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-008 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
