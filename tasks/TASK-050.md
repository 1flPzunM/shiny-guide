# TASK-050 — Independent whole-system security verification

Phase: Release verification. Kind: review. Dependencies: TASK-049.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Run all suites plus dependency/SBOM/security scan; independently test trust boundaries, tenant isolation, permission revocation and audit; fix scoped issues or block.

Required artifact: reviews/SECURITY.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-050 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
