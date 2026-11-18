---
id: K038
title: Logging, Errors and Abuse Resistance
layer: standard
domains: [SEC-LOG, SEC-ERR, SEC-BIZ]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K032]
related: [K047, K055, K045]
sources: [D08 §3 A06 A08 A09 A10, D09 §3 4.8 4.10, D10 §5 §13, D06 §6, D03 §3, D12 §3D]
supersedes: []
---

# Logging, Errors and Abuse Resistance

## Purpose

This standard covers security observability, failing securely, and resisting misuse of legitimate functionality. Operational monitoring is covered separately in K047.

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-LOG-001 · MUST

Logs never contain passwords, tokens, secrets or personal data. This is the single home for this rule.

- **Concepts:** C127
- **Sources:** D06§6; D08§3A09; D10§13; D06 §6 Application security; D11 §5; decision-log D-27
- **Origin:** decision
- **Status:** approved
- **Verification:** Log scanning in test runs; code review of logging calls.
- **Enforceability:** E-TOOL
- **Checks:** CHK-LOG-SENSITIVE

### SEC-LOG-002 · MUST

Assess security logging and alerting:

- authentication events;
- authorization failures;
- administrative actions;
- suspicious activity;
- auditing of sensitive operations;
- audit trails;
- log integrity;
- alerting and monitoring.

- **Concepts:** C127
- **Sources:** D06§6; D08§3A09; D09§4; D10§13; D10 §5; D07 §6; D12 §3B
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-ERR-001 · MUST

Assess how exceptional conditions are handled:

- unhandled exceptions;
- fail-open behaviour;
- improper error handling;
- transaction failures;
- resource exhaustion;
- unexpected application states;
- information disclosure through errors (stack traces, database errors, inconsistent error responses).

- **Concepts:** C128
- **Sources:** D08§3A10; D09§3(4.8); D09 §3 4.8
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-ERRH tests; code review.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-ABUSE-001 · MUST

Assess rate limiting and abuse prevention on exposed endpoints, including bypass of rate limits.

- **Concepts:** C123
- **Sources:** D03§3; D05§7; D06§6; D07§6; D08§3A06; D09§3(4.10); D10§5; D12§3B; D08 §4
- **Origin:** source
- **Status:** approved
- **Verification:** Dynamic test in an authorized environment.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-BIZ-001 · MUST

Assess business-logic abuse:

- business-rule bypass;
- workflow manipulation and invalid state transitions;
- race conditions and time-of-check/time-of-use;
- transaction abuse;
- duplicate operations and submissions;
- price, quantity and financial manipulation;
- approval bypass.

Account enumeration is assessed under SEC-AUTHN-004.

- **Concepts:** C129
- **Sources:** D08§3A06; D09§3(4.10); D12§3D; D09 §3 4.10
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-BUSL tests; abuse-case review.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-INTEG-001 · MUST

Assess webhook authentication and signature verification.

- **Concepts:** C130
- **Sources:** D03§3; D08§3A08; D08§4; D03 §3 API security
- **Origin:** source
- **Status:** approved
- **Verification:** Code review of webhook handlers; negative test with forged signature.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-INTEG-002 · MUST

Assess data integrity and integration security: data tampering, third-party integrations, background jobs and queues, and external service integrations.

- **Concepts:** C130
- **Sources:** D03§3; D08§3A08; D08§4
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —
