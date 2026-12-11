# TASK-042 — Customer Todo and team management

Phase: Administration. Kind: build. Dependencies: TASK-041.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Build Todo CRUD, completion, filters, invitations and teams; browser tests of workflows and denial states.

Required artifact: apps/web/features/tasks/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-042 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
