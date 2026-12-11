# TASK-052 — Final acceptance and reproducibility

Phase: Release verification. Kind: review. Dependencies: TASK-051.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Fresh checkout build and full end-to-end run; map requirements to actual tests and exact evidence, verify all previous gates, document limitations; no production deployment.

Required artifact: reviews/RELEASE.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-052 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
