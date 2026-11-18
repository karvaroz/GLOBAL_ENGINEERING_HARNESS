---
id: K033
title: Authentication and Sessions
layer: standard
domains: [SEC-AUTHN, SEC-SESS]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K032]
related: [K034, K036, K040, K042, K045]
sources: [D08 §3 A07, D09 §3 4.3 4.4 4.6, D07 §6, D03 §3, D06 §6, D05 §7]
supersedes: []
---

# Authentication and Sessions

## Purpose

This standard covers proving identity and maintaining an authenticated session. Authorization is in K034. Storage of credentials and tokens is in K036.

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-AUTHN-001 · MUST

Assess whether every protected endpoint and operation requires authentication.

- **Concepts:** C116
- **Sources:** D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D06 §6 Application security; D03 §3 API security
- **Origin:** source
- **Status:** approved
- **Verification:** Route/handler inventory vs. authentication middleware; negative tests without credentials.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-AUTHN-002 · MUST

Assess the protection of authentication against brute force.

- **Concepts:** C116, C123
- **Sources:** D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D05§7; D08§3A06; D09§3(4.10); D10§5; D12§3B; D06 §6 Application security; D09 §3 4.4
- **Origin:** source
- **Status:** approved
- **Verification:** Lock-out / throttling test (WSTG-ATHN-03).
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-AUTHN-003 · MUST

Assess the authentication mechanisms:

- credential transport over encrypted channels;
- default credentials;
- password policy;
- password storage (hashing);
- MFA, where applicable;
- password change, reset and account recovery workflows;
- authentication bypass;
- alternative authentication channels;
- remember-password functions.

Browser cache weaknesses are assessed under SEC-BASE-005.

- **Concepts:** C116, C126
- **Sources:** D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D05§7; D08§3A04; D09§3(4.9); D09 §3 4.4; WSTG v4.2 (K110)
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment; WSTG-ATHN tests.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-AUTHN-004 · MUST

Assess identity management:

- role definitions;
- user registration;
- account provisioning;
- account lifecycle, including deactivation and reactivation;
- identity verification;
- account enumeration and guessable accounts (single home for enumeration);
- username policy.

- **Concepts:** C116
- **Sources:** D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D09 §3 4.3; D07 §4; WSTG v4.2 (K110)
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-IDNT tests.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-SESS-001 · MUST

Assess session and token management:

- token properties;
- cookie security attributes;
- session fixation;
- exposed session variables;
- logout and invalidation;
- session timeout and expiration;
- concurrent sessions;
- session puzzling and hijacking;
- JWT and token validation and expiration.

- **Concepts:** C119
- **Sources:** D05§7; D07§6; D08§3A07; D09§3(4.6); D09 §3 4.6; WSTG v4.2 (K110)
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-SESS tests.
- **Enforceability:** E-TOOL
- **Checks:** —
- **Note:** WSTG v4.2 has no dedicated JWT test ID; JWT is assessed under WSTG-SESS-01 and ASVS 5.0.0 V9 (K110).

### SEC-SESS-002 · MUST

Assess CSRF protection on state-changing requests wherever the authentication mechanism is vulnerable to it (for example cookie-based sessions).

- **Concepts:** C119
- **Sources:** D05§7; D07§6; D08§3A07; D09§3(4.6); D06 §6 Application security ("CSRF protection where applicable"); D09 §3 4.6
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-SESS-05; code review of state-changing routes.
- **Enforceability:** E-TOOL
- **Checks:** —
