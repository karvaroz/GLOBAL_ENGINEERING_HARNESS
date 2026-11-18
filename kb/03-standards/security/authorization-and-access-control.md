---
id: K034
title: Authorization and Access Control
layer: standard
domains: [SEC-AUTHZ, DB-SEC, API-SEC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K032, K033]
related: [K040, K041, K045, K060]
sources: [D08 §3 A01, D09 §3 4.5, D09 §4, D07 §5, D03 §3, D10 §5, D06 §6]
supersedes: []
---

# Authorization and Access Control

## Purpose

This standard defines who may do what to which data, and how that is enforced. API engineering (K040) and database engineering (K041) depend on it. Permission tests are specified in K045 (QA-PERM-001).

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-AUTHZ-001 · MUST

Verify that authorization is enforced server-side on every sensitive operation, at both resource level and operation level. Being authenticated does not authorize access to a particular resource or operation.

- **Concepts:** C117
- **Sources:** D03§3; D07§5; D09§4; D10§5; D06§6; D06 §6 Application security
- **Origin:** source
- **Status:** approved
- **Verification:** Trace per protected operation (SEC-AUTHZ-005); permission tests (K045).
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-AUTHZ-002 · MUST

Verify that the backend enforces every restriction the frontend shows. Frontend restrictions (hidden buttons, disabled routes, client-side checks) alone are not access controls.

- **Concepts:** C117
- **Sources:** D03§3; D07§5; D09§4; D10§5; D06§6; D09 §3 4.11
- **Origin:** source
- **Status:** approved
- **Verification:** Negative API tests bypassing the UI.
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-AUTHZ-003 · MUST

Grant least-privilege permissions to users, roles, service accounts, API keys and database roles.

- **Concepts:** C118
- **Sources:** D03§3; D07§5; D08§3A01; D09§3(4.5); D10§5; D06 §2; D06 §6 Application security
- **Origin:** source
- **Status:** approved
- **Verification:** Role/grant inventory review.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-AUTHZ-004 · MUST

Assess access control:

- role-based and attribute-based access control;
- permission inheritance;
- horizontal and vertical privilege escalation;
- IDOR / BOLA and direct object access;
- tenant isolation and cross-user / cross-organization data access;
- protection of administrative functionality;
- database-level access restrictions;
- access after role changes and after account deactivation.

Directory traversal and file include are assessed under SEC-INPUT-002.

- **Concepts:** C118
- **Sources:** D03§3; D07§5; D08§3A01; D09§3(4.5); D10§5; D09 §3 4.5
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-ATHZ tests; role-permission matrix (QA-PERM-001).
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-AUTHZ-005 · MUST

For each protected operation, trace the request lifecycle. Determine the actual security boundary, the existing protections, any bypass possibilities and the related tests. Establish whether the caller is authorized for that specific resource and operation, not only whether the caller is authenticated.

- **Concepts:** C117
- **Sources:** D03§3; D07§5; D09§4; D10§5; D06§6
- **Origin:** source
- **Status:** approved
- **Verification:** Trace evidence attached to the control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-AUTHZ-006 · MUST

Assess database access controls:

- grants and privileges;
- row-level security on every relevant exposed table where the database supports it;
- policies and role boundaries;
- privileged functions (for example PostgreSQL SECURITY DEFINER);
- privilege escalation through the database;
- database credentials and connection security.

- **Concepts:** C134
- **Sources:** D03§3; D06§6; D07§6; D08§4; D09§2; D12§3B; D03 §3 Database security
- **Origin:** source
- **Status:** approved
- **Verification:** Catalog queries per database; Supabase specifics in K060 (SEC-SUPA-001 … -006).
- **Enforceability:** E-TOOL
- **Checks:** —
