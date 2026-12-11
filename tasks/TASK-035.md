# TASK-035 — MCP tool execution and permission matrix

Phase: Business and MCP. Kind: build. Dependencies: TASK-034.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Map every tool to contract and backend; live human/client/scope/resource/tool intersection, deny direct calls, machine identity and audit; test all tool/profile pairs.

Required artifact: services/mcp/tools/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-035 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
