# TASK-036 — MCP interoperability and revocation

Phase: Business and MCP. Kind: build. Dependencies: TASK-035.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Test actual compatible external client against local service, dynamic onboarding, consent, discover/call, revocation, malformed input, disabled tools and denial matrix.

Required artifact: tests/mcp/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-036 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
