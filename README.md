# Shiny Guide Enterprise

Autonomous AI software engineering experiment. Branch: enterprise. Original Python experiment remains on main. Goal: a reusable multi-tenant SaaS foundation with Todo as first business module. Go microservices, PostgreSQL, Redis, separate Next.js customer and platform admin applications, OIDC, enterprise SAML SSO, dynamic OAuth client onboarding, MCP, configurable scoped permissions.

## Start
Copy RESUME_PROMPT.md into a new ChatGPT chat with GitHub write access; repeat the identical prompt after each task. One active worker at a time. No human approval tasks. Fresh AI review tasks independently review earlier work and can repair bounded defects. The user need not identify tasks or approve routine technical decisions. Use a coding environment with terminal/Docker for runtime implementation where possible; GitHub Actions executes CI when only GitHub access is available.

Read AGENTS.md. Queue is canonical; PROJECT_STATE.md is generated from it. Bootstrap commands: python3 scripts/check_state.py; python3 scripts/run_gates.py. Python is orchestration only. The product is not yet implemented. All credentials/data must be synthetic in the local/CI sandbox; never deploy to production or use live systems.
