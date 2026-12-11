# TASK-007 — Independent baseline review and freeze

Phase: Planning. Kind: review. Dependencies: TASK-006.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Challenge requirements, service contracts, compatibility and threat model independently; resolve inconsistencies, record residual gaps, freeze contract manifest and verify traceability. Add executable baseline validation; no human approval.

Required artifact: architecture/BASELINE_REVIEW.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-007 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
