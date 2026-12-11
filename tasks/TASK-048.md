# TASK-048 — Independent administration and browser review

Phase: Administration. Kind: review. Dependencies: TASK-047.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Run real Playwright customer/admin tests; test token separation, matrix tampering, direct API access, CSRF, scope, audit and accessibility; fix scoped issues.

Required artifact: reviews/ADMIN_UI.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-048 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
