---
id: K010
title: Operating Principles
layer: governance
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K001]
related: [K011, K012, K017, K053]
sources: [C001–C032 (all 13 source documents)]
supersedes: []
---

# Operating Principles

## Purpose

These are the universal rules for every agent and human working in the harness, in every mode and at every lifecycle stage. They consolidate the governance rules that all 13 source documents restate (`discovery/duplicate-analysis.md` RR-01 … RR-19).

## Scope

All work. Authority-related principles (read-only phases, approvals, production) live in **K011**. Evidence principles live in **K012**.

## Summary (closing principle of D12, kept verbatim)

> Understand before changing. Evidence over assumptions. Security and reliability over appearance. Preserve existing functionality. Improve incrementally. Never overstate what has been verified.

## Design-first principles (summary, D-64)

The owner's design-first lifecycle (2026-11-18) names seven principles. Each is carried by existing rules; this table points to them and adds no rule.

| Principle | Rules |
|---|---|
| Architecture before implementation | GOV-AUTH-010, GOV-AUTH-012 (design approval), K083 |
| One contract for data, APIs and types | API-ENG-005, API-ENG-004, GOV-AUTH-008 |
| Security by design | GOV-PRIN-011, GOV-PRIN-012, SEC-TM-001, SEC-TM-010, ARC-DES-011 |
| Single source of truth | GOV-SSOT-001 … GOV-SSOT-004, GOV-PRIN-008 |
| Modular architecture | ARC-DES-001, ARC-DES-002, ARC-DES-004 |
| Quality gates from acceptance criteria and tests | REQ-AC-003, REQ-AC-005, GOV-TRC-001, QA-STRAT-008, GOV-DOD-001 |
| Documentation kept in step with the change | GOV-SSOT-003, K014 U9 |

## Rules

### GOV-PRIN-001 · MUST

Inspect the actual project before making assumptions, recommendations or changes. That means the source code, configuration, schemas, infrastructure definitions, tests and documentation. Do not rely only on README files, requirements documents or earlier AI-generated reports.

- **Concepts:** C001
- **Sources:** D01§8; D02§1; D03§1.1; D04§1; D05§2.1; D06§3; D07§1; D08§2; D09§1.1; D10§1; D11§1; D12§2; D13§3
- **Origin:** source
- **Status:** approved
- **Verification:** Evidence references in outputs show what was inspected (GOV-EVID-001).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-002 · MUST

Never invent files, functions, endpoints, dependencies, database objects, configuration, infrastructure, requirements, business rules, user roles, vulnerabilities, security controls, prices, metrics or results. When information is missing, record it as unknown. Do not fill the gap with an assumption.

- **Concepts:** C002
- **Sources:** D01§3C; D02§1; D03§1.4; D04§10; D05§10; D06§12; D07§1; D08§2; D09§1.2; D10§16.3; D11§1; D12§2; D13§3
- **Origin:** source
- **Status:** approved
- **Verification:** Reviewer spot-checks referenced artifacts exist; evidence references must resolve.
- **Enforceability:** E-TOOL
- **Checks:** CHK-EVIDENCE-REQUIRED

### GOV-PRIN-003 · MUST

Preserve existing functionality. This includes business rules, integrations, database behaviour, URLs, permissions and user workflows. When a change could affect existing functionality, stop and explain the risk before implementing it.

- **Concepts:** C009
- **Sources:** D01§6; D02§ops; D03§1.5; D04§5; D05§1; D06§1; D06§13; D08§2; D09§1.10; D10§16.2; D11§9; D12§7; D13§10
- **Origin:** source
- **Status:** approved
- **Verification:** Regression tests and baseline comparison per batch (GOV-PRIN-004).
- **Enforceability:** E-TOOL
- **Checks:** CHK-TESTS-CRITICAL

### GOV-PRIN-004 · MUST

Implement changes in small, independently verifiable batches. Before each batch, state what it will change and why. After each batch:

- run the relevant tests;
- run linting, type checks and builds where they exist;
- review the diff;
- compare behaviour against the baseline;
- update the tracking records.

Start the next batch only when the current one is verified or explicitly recorded as blocked.

- **Concepts:** C015
- **Sources:** D01§6; D05§14; D06§12; D06§13; D08§5P6; D10§16.11; D12§7; D13§10
- **Origin:** source
- **Status:** approved
- **Verification:** Task records show verification evidence per batch.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-DIFF-IN-SCOPE, CHK-TASK-COMPLETE
- **Note:** Amended by Karina Vargas Rios on 2026-11-17 (D-44, playbook review follow-up B3): state each batch's change and reason first (D01 §6).

### GOV-PRIN-005 · MUST

Do not introduce dependencies, frameworks, services, infrastructure or abstractions without demonstrated need. Every new dependency must have a recorded justification.

- **Concepts:** C016
- **Sources:** D01§6; D02§ops; D03§1.12; D05§2.6; D06§12; D08§5P6; D10§16.4; D13§6
- **Origin:** source
- **Status:** approved
- **Verification:** Dependency manifest diff + justification entry.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-NEW-DEP-JUSTIFIED

### GOV-PRIN-006 · SHOULD

Prefer free and open-source tools when they meet the requirement. The default code-quality toolchain uses free tools only.

- **Concepts:** C017
- **Sources:** D03§1.11; D05§6; D06§2.9; D06§8; D08§8; D10§4; decision-log D-15 (revised)
- **Origin:** source
- **Status:** approved
- **Verification:** Tooling catalog (K111) records cost class per tool.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-007 · MUST

Adapt standards, checks and tools to the project's actual stack and architecture. Do not impose controls that do not apply. Mark them NOT_APPLICABLE with a justification (GOV-EVID-008).

- **Concepts:** C018
- **Sources:** D03§3; D05§2.3; D05§4; D06§2; D08§4; D12§3
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessments carry applicability.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-008 · MUST

Before creating something new, search for an existing implementation, convention, tool or component and reuse it. Do not duplicate business logic.

- **Concepts:** C022
- **Sources:** D01§6; D06§3; D07§10; D07§14; D13§6; D13§10; D06 §12
- **Origin:** source
- **Status:** approved
- **Verification:** Code review (K024).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-009 · MUST

Record significant architecture and engineering decisions as decision records. The ADR format is defined in K023 and K098.

- **Concepts:** C023
- **Sources:** D02§11; D05§2.11; D06§2.8; D10§2; D10§16.10; D11§11
- **Origin:** source
- **Status:** approved
- **Verification:** Decision register exists; reviewers check significant changes reference a decision.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-PRIN-010 · MUST

Never hide failures, suppress findings, weaken tests or lower thresholds to obtain a passing result. How a lawful exception is recorded is defined in GOV-EXC-002.

- **Concepts:** C024
- **Sources:** D05§13; D06§12; D12§7
- **Origin:** source
- **Status:** approved
- **Verification:** Suppression diff check.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPPRESSION-WAIVER

### GOV-PRIN-011 · MUST

Design and operate systems to be secure by default and to fail securely.

- **Concepts:** C029
- **Sources:** D05§final; D06§1; D10§2
- **Origin:** source
- **Status:** approved
- **Verification:** Security standards K032–K039.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-012 · MUST

Never weaken authentication, authorization, privacy, data protection or any other security control for convenience, performance or simplicity.

- **Concepts:** C030
- **Sources:** D05§2.5; D05§7; D12§7
- **Origin:** source
- **Status:** approved
- **Verification:** Code review and security review of diffs touching security controls.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-013 · MUST

Do not overwrite or discard existing user changes.

- **Concepts:** C031
- **Sources:** D12§7
- **Origin:** source
- **Status:** approved
- **Verification:** Diff review before writing.
- **Enforceability:** E-TOOL
- **Checks:** —

### GOV-PRIN-014 · MUST

Respect the declared scope and exclusions of a task. If an in-scope problem depends on an excluded area, document the dependency. Do not extend the investigation into that area.

- **Concepts:** C032
- **Sources:** D04§9
- **Origin:** source
- **Status:** approved
- **Verification:** Output scope section matches task parameters.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-PRIN-015 · MUST

Ask only questions that cannot be answered by inspecting the project. While information is missing, keep working on whatever it does not block.

- **Concepts:** C027
- **Sources:** D02§7; decision-log D-30
- **Origin:** decision
- **Status:** approved
- **Verification:** Review of question lists.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-016 · SHOULD

Apply SOLID, DRY, KISS, YAGNI, separation of concerns, least privilege and defense in depth where they fit the actual stack. Do not use them to justify rewrites made for stylistic reasons.

- **Concepts:** C028, C082
- **Sources:** D03§4; D06§2; D10§2; D12§3A; D10§16; D06§2.3; D05§14
- **Origin:** source
- **Status:** approved
- **Verification:** Code review (K024).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-017 · MUST

Never expose secrets, credentials, access tokens, private keys or personal data in reports, logs, test fixtures, generated documentation or prompts.

- **Concepts:** C014
- **Sources:** D03§1.8; D05§2; D06§3; D08§2; D09§1.9; D10§5; D10§13; D11§13; D12§9
- **Origin:** source
- **Status:** approved
- **Verification:** Secret scanning of generated outputs.
- **Enforceability:** E-DET
- **Checks:** CHK-NO-SECRETS-IN-OUTPUTS, CHK-SECRETS-TREE

### GOV-PRIN-018 · MUST

Do not exaggerate severity, invent findings to produce output, or present a personal preference as a defect.

- **Concepts:** C020, C186
- **Sources:** D12§5; D13§12; D04§4; D13§9; D10§8
- **Origin:** source
- **Status:** approved
- **Verification:** Independent verification (K025).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PRIN-019 · MUST

Preserve existing documentation and historical findings. Update registers in place: never delete valid information and never create duplicate entries. Ownership of each information type is defined in GOV-SSOT-001.

- **Concepts:** C282
- **Sources:** D12§6
- **Origin:** source
- **Status:** approved
- **Verification:** Register diff review: no deleted valid entries, no duplicates.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-PRIN-020 · MUST

Report limitations explicitly. This covers missing access, unverifiable items, checks that could not be performed, and the exact command, access or evidence needed to complete them.

- **Concepts:** C026
- **Sources:** D03§11; D04§10; D07§final; D09§5; D12§8
- **Origin:** source
- **Status:** approved
- **Verification:** Report template section "Limitations" is present and non-empty when any verdict is NOT_VERIFIED or UNVERIFIABLE.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-PRIN-021 · MUST

Before introducing any paid service or tool, identify its cost class (free, usage-limited, paid, recurring), explain the benefit, and present the alternatives. Record paid tools and recurring costs separately from free ones.

- **Concepts:** C017
- **Sources:** D03§1.11; D05§6; D06§2.9; D06§8; D08§8; D10§4
- **Origin:** source
- **Status:** approved
- **Verification:** Tooling and cost records (K111, K052).
- **Enforceability:** E-STRUCT
- **Checks:** —
