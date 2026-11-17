---
id: K037
title: Supply-Chain Security
layer: standard
domains: [SEC-SUPPLY]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: draft
version: 0.1.0
owner: unassigned
last_reviewed: 2026-11-12
depends_on: [K032]
related: [K048, K062, K111]
sources: [D08 §3 A03 A08, D06 §6, D06 §8, D10 §1 §3]
supersedes: []
---

# Supply-Chain Security

## Purpose

This standard covers third-party code, build integrity and the dependency lifecycle. Adding a new dependency also requires a justification under GOV-PRIN-005.

## Known gap (GAP-SUPPLY)

The corpus has no content on:
- SBOMs;
- build provenance and artifact signing;
- dependency pinning policy;
- dependency update cadence (GAP-DEPS).

These are **not** added here, because consolidation rule 9 forbids inventing standards. They need human-approved content.

## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.

## Rules

### SEC-SUPPLY-001 · MUST

Assess dependencies: known vulnerable packages, outdated dependencies, unmaintained libraries, dependency versions and lockfiles, package integrity, third-party scripts, and supply-chain risks.

- **Concepts:** C131
- **Sources:** D06§6; D08§3A03; D08§3A08; D06 §6 Dependency auditing
- **Origin:** source
- **Status:** approved
- **Verification:** SCA + manual review of flagged packages.
- **Enforceability:** E-TOOL
- **Checks:** CHK-DEPS-VULN, CHK-LOCKFILE

### SEC-SUPPLY-002 · MUST

Before merging, review dependency vulnerabilities. A change must not introduce a new critical security vulnerability unless a waiver covers it (K015).

- **Concepts:** C131, C230
- **Sources:** D06§6; D08§3A03; D08§3A08; D05§6; D06§8; D10§4; D06 §8 quality gates
- **Origin:** source
- **Status:** approved
- **Verification:** CI dependency gate.
- **Enforceability:** E-DET
- **Checks:** CHK-DEPS-VULN

### SEC-SUPPLY-003 · MUST

Assess CI/CD pipeline security and build and deployment integrity, including untrusted updates.

- **Concepts:** C131
- **Sources:** D06§6; D08§3A03; D08§3A08
- **Origin:** source
- **Status:** approved
- **Verification:** Pipeline review; CI profile rules (K062).
- **Enforceability:** E-TOOL
- **Checks:** —

### SEC-SUPPLY-004 · SHOULD

Inventory and audit dependency licences.

- **Concepts:** C074
- **Sources:** D10§1; D10§3
- **Origin:** source
- **Status:** approved
- **Verification:** Licence report.
- **Enforceability:** E-DET
- **Checks:** CHK-LICENSE
