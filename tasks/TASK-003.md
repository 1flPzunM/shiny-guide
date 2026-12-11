# TASK-003 — Architecture, data and operational decisions

Phase: Planning. Kind: plan. Dependencies: TASK-002.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Pin Go/Node/Next/Postgres/Redis and build tools; choose internal transport, ownership, consistency, in-flight revocation, workload auth, outbox, latency/recovery environment; define migration and local resource budget.

Required artifact: architecture/adr/002-system.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Run bootstrap gates and validate artifact against requirements. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
