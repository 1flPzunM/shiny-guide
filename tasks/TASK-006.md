# TASK-006 — Threat model and security acceptance

Phase: Planning. Kind: plan. Dependencies: TASK-005.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Enumerate assets/trust boundaries, attack paths and mitigations with concrete tests; include tenant RLS, OAuth/SAML/SSRF, admin separation, audit and recovery.

Required artifact: architecture/THREAT_MODEL.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Run bootstrap gates and validate artifact against requirements. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
