# TASK-005 — Policy semantics and test vectors

Phase: Planning. Kind: plan. Dependencies: TASK-004.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Define principal, scope, deny/allow precedence, delegation ceiling, machine identity, MCP intersection, version/revocation; include allowed and adversarial denied vectors; cross-check catalog.

Required artifact: contracts/policy-vectors.json. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Run bootstrap gates and validate artifact against requirements. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
