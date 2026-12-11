# TASK-047 — Platform security, registry, flags and quotas UI

Phase: Administration. Kind: build. Dependencies: TASK-046.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Build OAuth/MCP global controls, audit/security views, health, flags/quotas and tenant lifecycle; test denied actions and redacted events.

Required artifact: apps/admin/features/platform/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-047 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
