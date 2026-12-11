# TASK-004 — API, event and database contracts

Phase: Planning. Kind: plan. Dependencies: TASK-003.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Create versioned machine-readable OpenAPI/internal API/event schemas and data model per service, errors, idempotency, pagination, tenant constraints. No shared writable data. Map endpoints to actions.

Required artifact: contracts/SERVICE_CONTRACTS.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Run bootstrap gates and validate artifact against requirements. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
