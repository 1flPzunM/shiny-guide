# TASK-002 — Provider and protocol compatibility

Phase: Planning. Kind: plan. Dependencies: TASK-001.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Research official maintained provider, Go SDK, OIDC/SAML, OAuth discovery/CIMD/DCR and client versions. Prove compatible local approach with sourced evidence; select supported versions, document gaps and safe alternatives.

Required artifact: architecture/adr/001-identity-protocols.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Run bootstrap gates and validate artifact against requirements. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
