---
id: K037
title: Supply-Chain Security
layer: standard
domains: [SEC-SUPPLY]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K032]
related: [K048, K062, K111]
sources: [D08 §3 A03 A08, D06 §6, D06 §8, D10 §1 §3]
supersedes: []
---

# Supply-Chain Security

## Purpose

This standard covers third-party code, build integrity and the dependency lifecycle. Adding a new dependency also requires a justification under GOV-PRIN-005.

## Gap content added in W7 (GAP-SUPPLY, GAP-DEPS)

The corpus has no content on SBOMs, build provenance, artifact signing, pinning, or the dependency update cadence. Consolidation rule 9 forbids inventing standards, so SEC-SUPPLY-005 … 009 are `origin: new`; they were approved by Karina Vargas Rios on 2026-11-17 (D-41). They set the practice; the numbers (update deadlines, cadence) are set by each project.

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

### SEC-SUPPLY-005 · MUST

Pin what the build uses. Commit a lockfile for every package manager in use, and install from it without updating it in CI. Pin CI actions, reusable workflows and container base images to an immutable reference (a commit SHA or an image digest).

- **Concepts:** C131
- **Sources:** D08 A03; missing-coverage.md GAP-SUPPLY
- **Origin:** new
- **Status:** approved
- **Verification:** Lockfiles present; CI install commands use the locked mode; references pinned.
- **Enforceability:** E-DET
- **Checks:** CHK-LOCKFILE
- **Note:** CICD-GHA-003 is the GitHub Actions implementation of the second sentence. Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### SEC-SUPPLY-006 · MUST

The justification that GOV-PRIN-005 requires for a new dependency records: why it is needed and the alternatives considered (including writing it in-house or using an existing dependency, GOV-PRIN-008); its licence (SEC-SUPPLY-004); its maintenance status (recent releases, number of maintainers); and its known vulnerabilities (SEC-SUPPLY-002). Code review checks the record (CQ-REVIEW-003).

- **Concepts:** C016
- **Sources:** D06§12; missing-coverage.md GAP-SUPPLY
- **Origin:** new
- **Status:** approved
- **Verification:** New dependency in a diff has a record with every field.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-NEW-DEP-JUSTIFIED
- **Note:** GAP-SUPPLY (W7). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack). Record format: the dependency-record schema K087, stored in `docs/registers/dependencies/` (D-51).

### SEC-SUPPLY-007 · SHOULD

Produce a software bill of materials (SBOM) for each release artifact, in a standard machine-readable format (for example CycloneDX or SPDX), and keep it with the release record (REL-DEPLOY-002).

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-SUPPLY
- **Origin:** new
- **Status:** approved
- **Verification:** Release record links an SBOM.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** GAP-SUPPLY (W7). Format names are examples, not requirements (GOV-PROF-004). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### SEC-SUPPLY-008 · SHOULD

Build release artifacts in CI from version control, not on a developer machine. Record their provenance (source commit, build workflow and run), and publish checksums or signatures that the deployment verifies before installing.

- **Concepts:** —
- **Sources:** D08 A08; missing-coverage.md GAP-SUPPLY
- **Origin:** new
- **Status:** approved
- **Verification:** Release record shows the build run, commit and checksum or signature; deployment logs show verification.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-SUPPLY (W7). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### SEC-SUPPLY-009 · MUST

Keep a dependency update policy and follow it: apply security updates for vulnerable dependencies within deadlines the project sets per severity; apply routine updates on a recorded cadence; make each major-version upgrade its own task with tests; and record runtimes, frameworks and libraries that are at or near end of life in the debt register (CQ-DEBT-001) with a plan to replace them.

- **Concepts:** C131
- **Sources:** D06§6; D10§14; missing-coverage.md GAP-DEPS
- **Origin:** new
- **Status:** approved
- **Verification:** Policy exists; open vulnerable dependencies are within their deadline; end-of-life items appear in the debt register.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-DEPS-VULN
- **Note:** GAP-DEPS (W7). The deadlines and cadence are set by the project. Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).
