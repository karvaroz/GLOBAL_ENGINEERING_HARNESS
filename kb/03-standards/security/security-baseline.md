---
id: K032
title: Security Baseline
layer: standard
domains: [SEC, SEC-CONFIG]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.2
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K010, K012, K013]
related: [K033, K034, K035, K036, K037, K038, K039, K050, K110]
sources: [D08, D09, D03 §3, D06 §6, D10 §5, D12 §3B, D05 §7, D07 §6, decision-log D-108, decision-log D-NEXT]
supersedes: []
---

# Security Baseline

## Purpose

This is the entry point for all security standards. It holds the cross-cutting security rules and points to the sub-standards:

| ID | Sub-standard |
|---|---|
| K033 | Authentication and sessions |
| K034 | Authorization and access control |
| K035 | Input handling and injection |
| K036 | Secrets, cryptography and environments |
| K037 | Supply chain |
| K038 | Logging, errors and abuse resistance |
| K039 | Threat modeling (written 2026-11-17, draft) |
| K050 | Privacy and data protection (written 2026-11-17). Its remaining open items are listed in its Gaps section (GAP-PRIV). |

The governance rules apply throughout: GOV-PRIN-011 (secure by design, fail securely), GOV-PRIN-012 (never weaken security controls), GOV-EVID-009 (no findings from tool output alone) and GOV-EVID-010 (no "secure" claim based only on an absence of findings).

## Scope

Every system in every mode. Technology-specific controls belong in profiles.

## Requirement candidates (D-25)

These items appear in the sources only as "consider / evaluate" checklist entries, so they are written as **assessments**. Promoting any of them to a requirement ("the system MUST …") needs a recorded decision. For work that builds or changes an application, D-120 (E1) is that decision, and GOV-DOD-007 applies it. In an audit they stay assessments:

| Candidate | Current assessment rule |
|---|---|
| Authentication on every protected endpoint | SEC-AUTHN-001 |
| Brute-force protection | SEC-AUTHN-002 |
| CSRF protection | SEC-SESS-002 |
| Server-side authorization at resource and operation level | SEC-AUTHZ-001 |
| Input validation and output encoding | SEC-INPUT-001 |
| File-upload validation | SEC-INPUT-004 |
| Webhook signature verification | SEC-INTEG-001 |
| No privileged keys exposed to clients | SEC-SECRETS-002 | The Supabase / PostgreSQL profile (K060) implements it as SEC-SUPA-007.

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013). When a task builds or changes an application, GOV-DOD-007 says which results must also pass, and which analyses must be complete.

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-BASE-001 · MUST

Security work uses the external standards pinned in K110, at the versions recorded there:

- OWASP Top 10:2025
- OWASP API Security Top 10 2023
- OWASP ASVS 5.0.0
- CWE Top 25 2025
- OWASP WSTG v4.2
- OWASP Developer Guide, pinned by access date 2026-11-12 (D-29; replaces the archived Secure Coding Practices)
- OWASP Cheat Sheet Series, pinned by commit in K110, as implementation guidance (D-84)

Do not cite an unversioned standard.

- **Concepts:** C110, C111, C112, C113, C114, C115
- **Sources:** D08§3; unversioned refs D03§3; D06§2; D07§6; D10§5; D12§3B; D08§1; D03§3; D06§6; D09§3; decision-log D-17; decision-log D-29; outdated-content.md §6; decision-log D-84
- **Origin:** decision
- **Status:** approved
- **Verification:** Findings and reports cite versioned references.
- **Enforceability:** E-DET
- **Checks:** CHK-KB-VERSIONS-PINNED

### SEC-BASE-002 · MUST

Assess the security configuration:

- server and application configuration;
- debug mode;
- default credentials;
- default files and administrative interfaces;
- publicly exposed resources;
- backup and temporary files;
- environment configuration;
- cloud and hosting configuration.

- **Concepts:** C124
- **Sources:** D03§3; D05§7; D06§6; D07§6; D08§3A02; D09§3(4.2); D10§5; D12§3B; D09 §3 4.2
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment (K095).
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-BASE-003 · MUST

Assess transport and browser-facing configuration: HTTPS enforcement, TLS configuration, HTTP security headers, and the CORS policy. This rule is the single home for CORS.

- **Concepts:** C124
- **Sources:** D03§3; D05§7; D06§6; D07§6; D08§3A02; D09§3(4.2); D10§5; D12§3B; D09 §3 4.2
- **Origin:** source
- **Status:** approved
- **Verification:** Configuration review; dynamic check in an authorized environment (GOV-AUTH-003).
- **Enforceability:** E-DET
- **Checks:** CHK-SEC-HEADERS, CHK-CORS-POLICY

### SEC-BASE-004 · MUST

Assess backup and recovery security: backup access, backup exposure, and the ability to restore.

- **Concepts:** C145
- **Sources:** D03§3; D05§7; D07§6; D08§4; D10§5; D12§3G
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-BASE-005 · MUST

Assess cache isolation and whether sensitive data is cached (server, CDN or browser, including browser cache weaknesses). This rule is the single home for caching.

- **Concepts:** C133
- **Sources:** D08§4
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-BASE-006 · MUST

Every security finding records the following, using the `security` extension of K090:

- applicable references (CWE, OWASP Top 10:2025 category, ASVS 5.0.0 requirement, WSTG v4.2 test ID);
- a realistic attack scenario;
- exploitability and business impact;
- impact on confidentiality, integrity and availability;
- root cause;
- remediation;
- the regression tests required to prevent recurrence.

- **Concepts:** C136
- **Sources:** D06§6; D08§5P3; D09§7; D05 §7; D10 §5
- **Origin:** source
- **Status:** approved
- **Verification:** Schema validation of findings (exploitability and business_impact fields).
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### SEC-BASE-007 · MUST

Use CVSS 4.0 only where a meaningful score can be established. Record the vector and the scoring assumptions. Never invent a score.

- **Concepts:** C065
- **Sources:** D09§7
- **Origin:** source
- **Status:** approved
- **Verification:** K090 requires vector + assumptions when cvss_4_0 is present.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### SEC-BASE-008 · MUST

Keep three kinds of result separate: confirmed vulnerabilities, potential risks or code-quality weaknesses, and hardening recommendations.

- **Concepts:** C004
- **Sources:** D02§1; D03§1.9; D04§10; D07§14; D08§2; D09§1.6; D11§1; D12§4; D13§7; D09 §7; D03 §1
- **Origin:** source
- **Status:** approved
- **Verification:** Finding confidence and severity (Informational for hardening).
- **Enforceability:** E-STRUCT
- **Checks:** —

### SEC-BASE-009 · MUST

Do not stop after automated scanners. Assess every applicable control even when it is hard to automate.

- **Concepts:** C138
- **Sources:** D09§5; D09§11; D09 §3
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment covers all applicable K110 entries.
- **Enforceability:** E-STRUCT
- **Checks:** —

### SEC-BASE-010 · MUST

Verify security with the techniques that apply:

- SAST;
- software composition analysis;
- secret scanning;
- DAST, in authorized environments only (GOV-AUTH-003);
- unit, integration, security and regression tests;
- build and deployment checks.

- **Concepts:** C143
- **Sources:** D08§5P7; D08 §5 PHASE 7
- **Origin:** source
- **Status:** approved
- **Verification:** Report lists techniques executed and their evidence.
- **Enforceability:** E-STRUCT
- **Checks:** —

### SEC-BASE-011 · MUST

Assess security-sensitive operations end to end: trace each one from the frontend through the backend to the database. Identify entry points, trust boundaries, attack surfaces and the most important attack paths.

- **Concepts:** C144, C073
- **Sources:** D08§9; D09§2; D11§8; D08§5P1; D08 §2
- **Origin:** source
- **Status:** approved
- **Verification:** Discovery report trust-boundary section; attack paths in executive summary.
- **Enforceability:** E-STRUCT
- **Checks:** —

### SEC-BASE-012 · MUST

Base security assessments on the actual architecture and code. A generic OWASP checklist without investigating the repository is not an assessment.

- **Concepts:** C018
- **Sources:** D03§3; D05§2.3; D05§4; D06§2; D08§4; D12§3; D08 §10; D09 §11
- **Origin:** source
- **Status:** approved
- **Verification:** Every assessment row cites implementation evidence or NOT_VERIFIED.
- **Enforceability:** E-STRUCT
- **Checks:** —

### SEC-BASE-013 · MUST

Assess infrastructure and network exposure: publicly exposed services, server permissions, hosting configuration and HTTPS/TLS termination.

- **Concepts:** C124
- **Sources:** D03§3; D05§7; D06§6; D07§6; D08§3A02; D09§3(4.2); D10§5; D12§3B; D03 §3 Infrastructure and deployment; D08 §4
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-BASE-014 · MUST

Assess API security:

- authentication on protected endpoints;
- authorization at resource and operation level;
- request validation;
- rate limits;
- sensitive data exposure;
- API key handling;
- public versus private endpoints;
- abuse and enumeration protection.

Map findings to the OWASP API Security Top 10 2023 (K110). The API engineering standard (K040) references this rule.

- **Concepts:** C161
- **Sources:** D03§3; D03 §3 API security; D08 §4; D08 §1 (API Security Top 10)
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment per endpoint group.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-BASE-015 · MUST

Assess information-gathering exposure:

- fingerprinting and technology identification (servers, frameworks, applications);
- application entry points and execution paths;
- architecture and infrastructure discovery;
- exposed files, metafiles and metadata;
- information leakage, including through search engines and page content;
- HTTP methods allowed.

- **Concepts:** C073
- **Sources:** D08§5P1; D09§2; D11§8; D09 §3 4.1; D09 §3 4.2; WSTG v4.2 (K110)
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-INFO tests; WSTG-CONF-06.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-BASE-016 · MUST

Assess security design: missing security controls, abuse cases, sensitive workflows, insecure architectural decisions, and trust boundaries. Record these items as an assessment; where SEC-TM-001 requires a threat model, use the method in K039.

- **Concepts:** C144
- **Sources:** D08§9; D09§2; D11§8; D08 §3 A06
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment; abuse-case review.
- **Enforceability:** E-JUDG
- **Checks:** —
