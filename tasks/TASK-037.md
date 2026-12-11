# TASK-037 — Independent API/MCP security review

Phase: Business and MCP. Kind: review. Dependencies: TASK-036.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Challenge confused deputy, token passthrough, discovery bypass, cross-tenant tools, stale consent and injection-like data; add negative end-to-end checks.

Required artifact: reviews/MCP.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-037 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
