---
id: K045
title: Testing and Quality Assurance
layer: standard
domains: [QA]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 6.0.1
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K012, K013, K016, K021]
related: [K056, K034, K035, K039, K040, K041, K026, K092, K093, K076, K046, K049, K055]
sources: [D07, D05 §9, D06 §7, D10 §9, D03 §6, D12 §3F, decision-log D-16, decision-log D-105, decision-log D-108, decision-log D-116, decision-log D-NEXT]
supersedes: []
---

# Testing and Quality Assurance

## Purpose

This standard defines what to test, how test cases are specified, and when evidence is sufficient. It consolidates D07 in full plus the testing sections of D03, D05, D06, D10 and D12.

Governance rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-TRC-001 | Every requirement has a test or a blocker |
| GOV-EVID-006 | No "passed" claim without execution |
| GOV-EVID-011 | Coverage denominators |
| GOV-AUTH-003 | Dynamic tests only in authorized environments |

## Known gaps (`missing-coverage.md` GAP-TEST)

The corpus does not cover:
- a test-data management standard;
- a test-environment strategy;
- coverage numbers: project-set by design (D10 §9 asks for expectations but gives none; D-26, D-56).

Flaky tests are covered by QA-STRAT-010 (D-58).

These are not invented here.

## Rules

### QA-STRAT-001 · MUST

Design the testing strategy for the project's actual architecture. Inspect the existing testing tools and conventions before recommending new ones.

- **Concepts:** C190, C022
- **Sources:** D03§6; D05§9; D06§7; D07§10; D10§9; D12§3F; D01§6; D06§3; D07§14; D13§6; D13§10
- **Origin:** source
- **Status:** approved
- **Verification:** Automation strategy section cites existing tooling.
- **Enforceability:** E-JUDG
- **Checks:** —

### QA-STRAT-002 · MUST

Consider every applicable test level and record the reason for any level that is excluded:

- unit, integration, API, component, functional, end-to-end;
- regression, security, authorization/permission, database, smoke;
- performance, accessibility;
- build validation and deployment verification.

- **Concepts:** C190
- **Sources:** D03§6; D05§9; D06§7; D07§10; D10§9; D12§3F
- **Origin:** source
- **Status:** approved
- **Verification:** Strategy table, one row per level.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-STRAT-003 · MUST

Identify critical business workflows and security-sensitive components, and cover them first with automated regression tests. Identify code that exists but has never been tested or executed.

- **Concepts:** C191
- **Sources:** D03§6; D05§9; D06§7; D10§9; D12 §3F
- **Origin:** source
- **Status:** approved
- **Verification:** Coverage matrix of critical workflows.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-TESTS-CRITICAL

### QA-STRAT-004 · MUST

Measure coverage, but never treat a coverage percentage as proof of correctness.

- **Concepts:** C192
- **Sources:** D06§7
- **Origin:** source
- **Status:** approved
- **Verification:** Coverage reports state what they measure.
- **Enforceability:** E-DET
- **Checks:** CHK-COVERAGE-REPORT

### QA-STRAT-005 · MUST

Never replace working functionality with mocks just to make tests pass.

- **Concepts:** C193
- **Sources:** D06§7
- **Origin:** source
- **Status:** approved
- **Verification:** Code review of test doubles.
- **Enforceability:** E-JUDG
- **Checks:** —

### QA-STRAT-006 · MUST

Tests never modify production data. Dynamic tests also follow GOV-AUTH-003.

- **Concepts:** C194
- **Sources:** D06§7; D07§14
- **Origin:** source
- **Status:** approved
- **Verification:** Test environment configuration review.
- **Enforceability:** E-TOOL
- **Checks:** —

### QA-STRAT-007 · MUST

Every bug fix includes a regression test that fails before the fix and passes after it. An exception requires a waiver (K015).

- **Concepts:** C195
- **Sources:** D10§9; D08§5P6; D09§7; decision-log D-16
- **Origin:** decision
- **Status:** approved
- **Verification:** Task schema requires tests or a waiver for BUGFIX and SECURITY_FIX.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SCHEMA-VALID, CHK-RTM-COMPLETE

### QA-STRAT-008 · SHOULD

Every new feature has documented acceptance criteria and the appropriate automated tests.

- **Concepts:** C196
- **Sources:** D10§9
- **Origin:** source
- **Status:** approved
- **Verification:** Requirement and task records.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-TASK-COMPLETE

### QA-STRAT-009 · MUST

Track whether each test is implemented (exists) separately from its result. Record results with the test_result vocabulary (K013): D10's "not executed" is NOT_RUN and "blocked by missing infrastructure" is BLOCKED.

- **Concepts:** C205, C051
- **Sources:** D10§9; D07§3
- **Origin:** source
- **Status:** approved
- **Verification:** Schema validation.
- **Enforceability:** E-DET
- **Checks:** CHK-VOCAB-VALID

### QA-STRAT-010 · MUST

A flaky test is one that passes and fails on the same code. Take it out of the blocking suite only with a waiver ID on the skip or quarantine marker (GOV-EXC-002) and an expiry date, and record it in the debt register (CQ-DEBT-001). Fix it or remove it before the waiver expires. Never retry a failing test until it passes to make a gate green (GOV-PRIN-010).

- **Concepts:** C024
- **Sources:** GOV-EXC-002; GOV-PRIN-010; CQ-DEBT-001; missing-coverage.md GAP-TEST; decision-log D-56
- **Origin:** new
- **Status:** approved
- **Verification:** Every skip or quarantine marker cites a live waiver (CHK-SUPPRESSION-WAIVER); the debt register lists each quarantined test; CI configuration has no retry-until-pass.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPPRESSION-WAIVER
- **Note:** A retry that only diagnoses flakiness, and still reports the failure, is allowed; a retry that turns a failure into a pass is not. CHK-SUPPRESSION-WAIVER already counts skipped and focused tests. Approved by Karina Vargas Rios on 2026-11-18 (D-58, GAP-DB and GAP-TEST rules pack).

### QA-STRAT-011 · MUST

Agent-run simulations, evals and new test modes target a non-production project. Where only production exists, every write path the run can reach (including end-of-run extraction, notifications and outbound messages) is shown to be stubbed, with evidence, before a new mode runs. A run that wrote to production is an incident (K027).

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Run configuration names a non-production target, or stub evidence exists for every write path.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G6; harness note of 2026-11-23). Extends QA-STRAT-006 to agent-run simulations.

### QA-STRAT-012 · MUST

A test that creates a temporary git repository unsets the variables git sets for hooks (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` and the other `GIT_*` variables) and checks the repository it is about to write to before writing.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Code review of test helpers that create git repositories.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G7; harness note of 2026-12-01). Under a hook, `git -C <tmp>` otherwise acts on the real repository.

### QA-STRAT-013 · SHOULD

Tests do not assert absolute wall-clock bounds. They measure elapsed time with a monotonic clock, use an injected or fake clock, or assert relative bounds. A timing test that fails under load is flaky (QA-STRAT-010).

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-pack.md; decision-log D-77
- **Origin:** new
- **Status:** approved
- **Verification:** Code review of tests that measure time.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended"), G8; harness notes of 2026-12-10 and 2026-12-14 (a millisecond bound failing under full-suite load; wall-clock steps under a virtualized clock).

### QA-CASE-001 · MUST

Write test cases to K092: unique ID, requirement link, scenario, preconditions, test data, exact steps, verifiable expected result, priority, type (positive / negative / edge case), automation status, and result.

- **Concepts:** C197, C198
- **Sources:** D07§3
- **Origin:** source
- **Status:** approved
- **Verification:** Schema validation.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### QA-CASE-002 · MUST

Functional test design covers:

- core functionality;
- business rules and validations;
- forms and input validation;
- CRUD operations;
- API endpoints;
- database operations;
- calculations and workflows;
- notifications and integrations;
- file uploads and downloads;
- search, filters, sorting and pagination;
- error handling;
- edge cases;
- invalid, missing, duplicated and unexpected data;
- concurrent operations;
- state transitions;
- data consistency.

- **Concepts:** C198
- **Sources:** D07§3
- **Origin:** source
- **Status:** approved
- **Verification:** Coverage by functional area in the QA report.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-PERM-001 · MUST

Build a role-permission matrix from the documented roles. For each role, record what it may view, create, edit, delete, approve, export and manage, and which records it may access (scoped by organization, ownership, assignment or other documented rules).

Test every permission positively and negatively, including:

- unauthorized attempts;
- privilege escalation, horizontal and vertical;
- direct URL access;
- API access without permission;
- access after a role change;
- access after account deactivation;
- cross-user and cross-organization access.

- **Concepts:** C199
- **Sources:** D07§5
- **Origin:** source
- **Status:** approved
- **Verification:** Matrix + test cases with role field.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-JRN-001 · MUST

For every user type, test complete end-to-end journeys with an expected outcome at each important step. Cover where applicable:

- first-time use;
- registration and onboarding;
- authentication and logout;
- main workflows;
- profile management;
- data creation and updates;
- approvals;
- notifications;
- documents;
- financial transactions;
- administration;
- error and recovery;
- account deactivation and reactivation.

- **Concepts:** C200
- **Sources:** D07§4
- **Origin:** source
- **Status:** approved
- **Verification:** Journey catalogue with E2E test IDs.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-SEC-001 · MUST

Each security test case states the attack scenario, execution method, expected secure behaviour, severity and evidence required. Together, the security tests cover the assessments in K032–K038.

- **Concepts:** C140
- **Sources:** D07§6; D09§5
- **Origin:** source
- **Status:** approved
- **Verification:** Test-case security extension (K092).
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-DATA-001 · MUST

Test data integrity:

- constraints and required fields;
- foreign keys, unique constraints and relationships;
- referential integrity;
- transactions and rollbacks;
- duplicate prevention;
- concurrent updates;
- data consistency;
- soft and permanent deletes;
- audit history;
- data isolation;
- migration compatibility;
- backup and restoration.

Verify that a failed operation never leaves partial or inconsistent data.

- **Concepts:** C173, C174
- **Sources:** D07§7
- **Origin:** source
- **Status:** approved
- **Verification:** DB integrity test suite.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-API-001 · MUST

For every API endpoint and external integration, document:

- method;
- authentication and permissions;
- request and response schemas;
- validation rules;
- success and failure scenarios;
- rate limits;
- timeout, retry and idempotency behaviour;
- logging and monitoring.

Test invalid tokens, missing permissions, malformed payloads, unexpected responses, service failures and integration outages.

- **Concepts:** C160
- **Sources:** D07§8
- **Origin:** source
- **Status:** approved
- **Verification:** API test catalogue.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-NFR-001 · MUST

Define measurable non-functional tests where applicable: performance, load, stress, scalability, availability, reliability, accessibility, browser compatibility, mobile responsiveness, usability, error recovery and observability.

Use only documented thresholds. Record any missing target as requiring clarification, and never invent one.

- **Concepts:** C201, C213
- **Sources:** D07§9; D03§5
- **Origin:** source
- **Status:** approved
- **Verification:** NFR plan lists target source or "clarification required".
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-AUTO-001 · MUST

The automation strategy states:

- which tests belong at which level;
- existing and missing coverage;
- recommended tools (reusing existing ones first);
- test data and environment requirements;
- CI/CD integration;
- execution frequency;
- reporting and evidence storage.

Prioritize automation by business risk and regression impact.

- **Concepts:** C190, C191
- **Sources:** D03§6; D05§9; D06§7; D07§10; D10§9; D12§3F
- **Origin:** source
- **Status:** approved
- **Verification:** Automation strategy document.
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-DEF-001 · MUST

Keep a defect and gap register covering:

- missing, ambiguous and untestable requirements;
- missing acceptance criteria;
- unimplemented functionality;
- incorrect behaviour;
- security and permission gaps;
- missing tests;
- integration risks;
- technical dependencies;
- environment blockers.

Each entry records severity, impact, the related requirement, the recommended action and the responsible area.

- **Concepts:** C203
- **Sources:** D07§11
- **Origin:** source
- **Status:** approved
- **Verification:** Register at docs/registers/defects-and-gaps.md (K017).
- **Enforceability:** E-STRUCT
- **Checks:** —

### QA-REL-001 · MUST

Before a release is called ready, evaluate at least these gates:

- critical requirements validated;
- critical and high-priority tests passed;
- no unresolved critical vulnerabilities;
- role and permission tests passed;
- data integrity validated;
- critical journeys passed;
- regression testing completed;
- integration testing completed;
- backup and recovery requirements validated;
- performance targets met, where the requirements set them (QA-NFR-001);
- where the project has a load target for throughput, concurrency or latency (K046): peak load demonstrated (PERF-ENG-009) in an environment authorized under GOV-AUTH-003, with its differences from production recorded, or by production telemetry (GOV-AUTH-009), behaviour above peak tested (BE-ENG-006) and scaling limits recorded (INF-SCALE-001);
- where an obligations register exists or LEGAL-OBL-001 requires one: no open gap blocks a function in this release (LEGAL-OBL-003), and questions waiting for counsel are listed with the owners' decision to proceed or not;
- known limitations documented;
- required evidence available.

Never mark a release ready on assumptions or incomplete evidence.

- **Concepts:** C204
- **Sources:** D07§12; D06§8; D10§14; decision-log D-64 (performance gate)
- **Origin:** source
- **Status:** approved
- **Verification:** Release readiness checklist with evidence per gate.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The performance gate was added by D-64 (design-first lifecycle pack P8); it applies only to targets the requirements set and invents none. Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all"). The load-target gate was added on 2026-12-24 (D-105, "Approve all"). The legal gate was added on 2026-12-29 (D-116).
