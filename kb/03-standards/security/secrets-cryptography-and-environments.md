---
id: K036
title: Secrets, Cryptography and Environments
layer: standard
domains: [SEC-SECRETS, SEC-CRYPTO, INF-SECRETS]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K032]
related: [K041, K048, K049, K050]
sources: [D11 §5, D08 §3 A04, D09 §3 4.9, D03 §3, D06 §6, D07 §6]
supersedes: []
---

# Secrets, Cryptography and Environments

## Purpose

This standard covers protecting secrets, using cryptography correctly, and isolating environments. Product-specific secret-manager guidance, such as for Doppler, belongs in a profile (D-14).

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-SECRETS-001 · MUST

Never commit secrets or credentials to source control, including history, and never hardcode them. For logs, see SEC-LOG-001.

- **Concepts:** C125
- **Sources:** D03§3; D06§6; D08§3A03; D11§5; D12§3B; D06 §2 principle 11; D03 §3 Secrets and configuration
- **Origin:** source
- **Status:** approved
- **Verification:** Secret scanning of tree and history.
- **Enforceability:** E-DET
- **Checks:** CHK-SECRETS-TREE, CHK-SECRETS-HISTORY

### SEC-SECRETS-002 · MUST

Assess whether privileged keys (service-role, admin or server API keys) are exposed to clients or public configuration. Assess the handling of API keys, database credentials, private keys, tokens, environment secrets and deployment secrets.

- **Concepts:** C125
- **Sources:** D03§3; D06§6; D08§3A03; D11§5; D12§3B; D06 §6 Secret scanning; D06 §6 Supabase (service-role key exposure)
- **Origin:** source
- **Status:** approved
- **Verification:** Secret scanning; client bundle and public env-var review.
- **Enforceability:** E-DET
- **Checks:** CHK-SECRETS-TREE

### SEC-SECRETS-003 · SHOULD

Manage secrets with a secrets manager that supports per-environment scoping, CI/CD authentication, rotation, access control and auditability. The product (for example Doppler, named in D11) is a profile decision.

- **Concepts:** C147
- **Sources:** D11§5; decision-log D-14
- **Origin:** source
- **Status:** approved
- **Verification:** Environment architecture review (K049).
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-ENV-001 · MUST

Isolate environments:

- development never uses production credentials;
- staging uses independent staging resources wherever possible;
- access to production credentials is restricted.

- **Concepts:** C146
- **Sources:** D11§5
- **Origin:** source
- **Status:** approved
- **Verification:** Environment/secret mapping review.
- **Enforceability:** E-STRUCT
- **Checks:** —

### SEC-ENV-002 · MUST

Assess configuration risks: unsafe environment configurations, differences between production and development configuration, and overly permissive permissions.

- **Concepts:** C125
- **Sources:** D03§3; D06§6; D08§3A03; D11§5; D12§3B; D03 §3 Secrets and configuration
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### SEC-CRYPTO-001 · MUST

Assess cryptography:

- encryption in transit and at rest;
- password hashing;
- weak algorithms;
- insecure random number generation;
- hardcoded keys;
- key management, rotation and lifecycle;
- TLS configuration;
- insecure storage of credentials and tokens;
- sensitive information exposure.

- **Concepts:** C126
- **Sources:** D05§7; D08§3A04; D09§3(4.9); D09 §3 4.9; D07 §6
- **Origin:** source
- **Status:** approved
- **Verification:** WSTG-CRYP tests; code and config review.
- **Enforceability:** E-TOOL
- **Checks:** —
