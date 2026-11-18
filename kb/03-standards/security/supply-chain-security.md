---
id: K037
title: Supply-Chain Security
layer: standard
domains: [SEC-SUPPLY]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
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

## Licence policy (D-54)

SEC-SUPPLY-010 needs a licence policy. A project records its own in `docs/registers/licence-policy.json`; without one, this default applies (`kb/tools/check_project.py` carries the same lists). A project may tighten the default; loosening it needs its own recorded approval.

| List | Licences (SPDX) | What a package on it needs |
|---|---|---|
| **Allow** | 0BSD, MIT, MIT-0, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, Apache-2.0 WITH LLVM-exception, Zlib, BSL-1.0, Unlicense, CC0-1.0, BlueOak-1.0.0, Python-2.0, PSF-2.0, PostgreSQL, Unicode-3.0, GPL-2.0-only WITH Classpath-exception-2.0, GPL-3.0-only WITH GCC-exception-3.1; CC-BY-4.0 for non-code assets only, with attribution | Nothing more |
| **Review** | MPL-2.0, EPL-2.0, CDDL-1.0, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LGPL-3.0-or-later, WTFPL, and any other OSI-approved licence not listed here | One recorded review per package, in its dependency record (K087 `licence_review`): file-level copyleft (MPL, EPL, CDDL) used unmodified or with modified files published, notices shipped; LGPL kept a separate, replaceable unit, or the relinking path recorded when bundled or minified |
| **Deny for shipped code** | GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, AGPL-3.0-only, AGPL-3.0-or-later, OSL-3.0, EUPL-1.2, CC-BY-SA-4.0 (as code); not open source: SSPL-1.0, BUSL-1.1, Elastic-2.0, CC-BY-NC-4.0 and any non-commercial or field-of-use clause | A waiver against SEC-SUPPLY-010 (K015) naming `package@version` |
| **Unknown** | No licence, `NOASSERTION`, `UNKNOWN`, free text | Never PASS: a person identifies the SPDX expression and records it in the K087 record |

- **Expressions:** `A OR B` passes if any branch passes, and the record names the branch chosen; `A AND B` passes only if every part passes; `X WITH exception` is judged as its own entry.
- **Dev-only dependencies** (lockfile dev section, absent from build output): the same lists, except that strong copyleft (GPL-*, AGPL-*) is allowed when unmodified and not network-served, and the other denied licences move to Review. Non-open-source licences stay in Review.
- **Distribution model:** the policy record states `not-distributed`, `network-served` or `distributed`. Only a `not-distributed` project may move GPL-* from Deny to Review, by recording that choice (`gpl_to_review: true`); that is a justification, not a waiver.
- This is a policy, not legal advice.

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
- **Note:** SEC-SUPPLY-010 (D-54) adds the licence policy this inventory is judged against.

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

### SEC-SUPPLY-010 · MUST

Every shipped dependency's licence is on the project's licence policy's allow-list, or is on its review list with the recorded review its conditions require, or is covered by a waiver (K015). An unknown licence is resolved before release: it is never treated as allowed. The default policy is in this document's "Licence policy" section.

- **Concepts:** C074
- **Sources:** D10§1; D10§3; SEC-SUPPLY-004; discovery/licence-policy-and-gaps-pack.md (D-54)
- **Origin:** new
- **Status:** approved
- **Verification:** Licence inventory of the shipped set (CHK-LICENSE) against the policy, the dependency records (K087) and the waiver register.
- **Enforceability:** E-TOOL
- **Checks:** CHK-LICENSE
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-54, licence policy option 2). MUST, so a denied or unknown licence in shipped code needs a waiver; SEC-SUPPLY-004 stays SHOULD.
