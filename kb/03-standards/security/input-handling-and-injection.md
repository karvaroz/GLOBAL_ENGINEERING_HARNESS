---
id: K035
title: Input Handling and Injection
layer: standard
domains: [SEC-INPUT, SEC-CLIENT]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-10
depends_on: [K032]
related: [K040, K042, K045]
sources: [D08 §3 A05 A08, D09 §3 4.7 4.11, D03 §3, D06 §6, D05 §7]
supersedes: []
---

# Input Handling and Injection

## Purpose

This standard covers untrusted input reaching interpreters, the filesystem, outbound requests and the browser.

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-INPUT-001 · MUST

Assess input validation at trust boundaries and output encoding for the context in which output is used.

- **Concepts:** C120
- **Sources:** D03§3; D06§6; D08§3A05; D09§3(4.7); D06 §6 Application security; D05 §7
- **Origin:** source
- **Status:** approved
- **Verification:** Code review; INPV/CLNT tests.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-INPUT-002 · MUST

Assess injection:

- SQL injection and unsafe queries;
- NoSQL injection;
- command injection;
- LDAP injection;
- server-side template injection;
- reflected, stored and DOM-based XSS;
- insecure deserialization;
- path traversal and file include (single home);
- HTTP parameter pollution.

- **Concepts:** C120
- **Sources:** D03§3; D06§6; D08§3A05; D09§3(4.7); D09 §3 4.7
- **Origin:** source
- **Status:** approved
- **Verification:** SAST candidates + traced confirmation (GOV-EVID-009); WSTG-INPV tests.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SAST-NEW

### SEC-INPUT-003 · MUST

Where the system makes outbound requests influenced by input, assess server-side request forgery (SSRF).

- **Concepts:** C121
- **Sources:** D03§3; D05§7; D07§6; D08§4; D09§3; D10§5; D12§3B
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-INPV-19.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-INPUT-004 · MUST

Assess file upload and download security: validation, type and content checks, storage location, path handling, integrity, and malicious or unexpected files.

- **Concepts:** C122
- **Sources:** D03§3; D05§7; D06§6; D07§6; D08§4; D09§3; D10§5; D12§3B; D06 §6 Application security ("File upload validation"); D08 §3 A08
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-BUSL-08/09; code review.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-CLIENT-001 · MUST

Assess client-side security:

- DOM-based vulnerabilities;
- JavaScript execution;
- client-side storage;
- clickjacking;
- web messaging;
- browser-side information disclosure;
- client-side authorization assumptions;
- redirect targets taken from input (open redirect), client- and server-side: resolve the URL as the browser does and compare its origin with an allowlist; prefix or text checks are not enough.

CORS is assessed under SEC-BASE-003.

- **Concepts:** C132
- **Sources:** D09§3(4.11); D09 §3 4.11
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-CLNT tests.
- **Enforceability:** E-TOOL
- **Checks:** —
- **Note:** Amended by Karina Vargas Rios on 2026-12-10 (D-71, G10; harness note of 2026-12-03): open redirects added to the list.
