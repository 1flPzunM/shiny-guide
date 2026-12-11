# Definition of done
Planning: required artifacts, traceable requirements, documented choices and compatibility evidence; structural tests. No runtime claims. Independent planning review freezes baseline.
Implementation: bounded code, actual builds/lint/type checks, migrations, relevant positive/negative/integration tests, cumulative regression gates, documentation. No placeholders, no test weakening.
Review: independent fresh session, contract-derived negative tests, actual findings and scoped repairs, actual regression results. No human engineering approval required.
Release: trace P/T/I/A/O/M/ADMIN to tests; real Postgres/Redis/provider, browser/MCP interoperability, cross-tenant/privilege tests, security scans, load/restore, reproducible instructions and explicit gaps. Exact candidate CI evidence. If any critical gate missing, no release-complete claim. Local/CI demonstration only.
