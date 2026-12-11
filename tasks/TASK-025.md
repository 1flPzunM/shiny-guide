# TASK-025 — SAML federation and group mapping

Phase: SSO and OAuth. Kind: build. Dependencies: TASK-024.
Required reading: AGENTS.md, specifications/PRODUCT.md, specifications/DEFINITION_OF_DONE.md, architecture/SYSTEM.md, architecture/DECISIONS.md, contracts/README.md; all relevant specifications, contracts, accepted ADRs and dependency outputs.

## Scope and acceptance
Real synthetic SAML IdP/SP login through selected provider; correlate requests, validate issuer/audience/time/replay via supported libraries; explicit group mapping, no email auto-link.

Required artifact: tests/saml/README.md. This artifact must contain the actual deliverable or documented implementation/test evidence, not a placeholder. Register a real cumulative gate under TASK-025 in ci/gates.json; run prior gates plus independent positive/negative checks. Record decisions, changed files, commands and actual observed outcomes. Update queue/state atomically as candidate; stop. Do not change unrelated functionality or weaken previous tests.
