# Identity and SAML
Use maintained OIDC/SAML provider and libraries; no handmade crypto/password/token/XML signature implementation.
I01: Separate customer and platform BFF sessions; Secure HttpOnly SameSite cookies (explicit local dev exceptions), CSRF, rotation, logout; no localStorage tokens.
I02: Validate signature, issuer, audience, expiry, state, nonce, key rotation; distinguish ID/access tokens. Authenticate service workload and verified actor context, not arbitrary headers.
I03: Platform staff realm/client/audience separate; MFA/step-up for high-risk platform mutations, customer tokens rejected by admin API.
I04: Tenant-bound SAML connection, SP-initiated login, trusted metadata/certificates, request correlation, issuer/audience/recipient/destination/time/replay validation, no email-based auto-link. Group mapping grants explicit tenant roles only. SSRF-safe metadata import; rotate certificates and disable connections.
I05: Provider handles account recovery/MFA; local synthetic users only; no default production admin or secrets in repo. Choose compatible provider/version with evidence in planning.
