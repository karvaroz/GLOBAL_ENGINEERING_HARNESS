---
id: K012
title: Evidence and Verification Model
layer: governance
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.2
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K010, K013]
related: [K025, K045, K090, K095]
sources: [C003–C008, C019, C040–C046, C064, C071, C137–C139, decision-log D-02 D-03 D-13 D-83, decision-log D-89]
supersedes: []
---

# Evidence and Verification Model

## Purpose

This document defines what counts as evidence and how verification is recorded. It is the main trust mechanism of the harness. It resolves CF-02 and part of CF-03.

## The four assessment fields (D-02)

| Field | Question it answers | Applies to | Values |
|---|---|---|---|
| `verdict` | Does the control pass? | Controls | PASS, FAIL, PARTIAL, NOT_VERIFIED, UNVERIFIABLE, NOT_APPLICABLE |
| `evidence_level` | How far has it been verified, and where? | Controls, requirements, features | DOCUMENTED < CONFIGURED < IMPLEMENTED_IN_CODE < VERIFIED_LOCAL < VERIFIED_TEST < VERIFIED_STAGING < VERIFIED_PRODUCTION |
| `confidence` | How sure is the assessor that a finding is real? | Findings | CONFIRMED, LIKELY, UNVERIFIED, INCONCLUSIVE |
| Domain enumeration | Domain-specific outcome | Specific playbooks | validation_status (D04), disposition (D01), provenance (D11), control_claim_status (D09) |

Definitions for every value are in K013.

## Verdict definitions (from D08 §7)

| Verdict | Definition |
|---|---|
| PASS | The control exists **and** has been verified |
| FAIL | A confirmed weakness, or a required control that is missing |
| PARTIAL | The control exists but its coverage is incomplete |
| NOT_VERIFIED | There is not yet enough evidence to establish whether the control is effective |
| UNVERIFIABLE | It cannot be verified with the available access or evidence. This triggers an access request or escalation. (D-02c) |
| NOT_APPLICABLE | The control does not apply. A justification is required. |

## Minimum evidence by claim

| Claim | Minimum evidence |
|---|---|
| verdict PASS | evidence_level ≥ IMPLEMENTED_IN_CODE **and** a verification evidence kind: test_run, command_output, runtime, telemetry or human_attestation (GOV-EVID-016, D-23). Code-only evidence never supports PASS. |
| work_status VERIFIED | evidence_level ≥ VERIFIED_LOCAL with a test-run or command-output reference, after IN_REVIEW by a non-author (GOV-AUTH-011) |
| work_status DONE | VERIFIED plus `accepted_by` (the approver) |
| VERIFIED_PRODUCTION | A telemetry or human-attestation reference only (GOV-AUTH-009) |
| confidence CONFIRMED | A trace or reproduction reference. Tool output alone is not enough (GOV-EVID-009). |

## Rules

### GOV-EVID-001 · MUST

Support every finding, verdict and status claim with concrete evidence. Each evidence reference must resolve to one of:

- a file and line;
- a configuration entry;
- command output;
- a test-run artifact;
- runtime or telemetry data;
- a human attestation.

- **Concepts:** C003
- **Sources:** D01§5B; D03§1.3; D04§4; D05§2.4; D06§3; D08§5; D09§1.13; D11§1; D12§4; D13§7
- **Origin:** source
- **Status:** approved
- **Verification:** Schemas require evidence for verdict PASS, confidence CONFIRMED, evidence_level VERIFIED_*, and work_status VERIFIED/DONE.
- **Enforceability:** E-DET
- **Checks:** CHK-EVIDENCE-REQUIRED, CHK-SCHEMA-VALID

### GOV-EVID-002 · MUST

Label every statement as one of: a confirmed fact, an assumption, a recommendation, or an unknown. Never present an assumption or a recommendation as a fact.

- **Concepts:** C004
- **Sources:** D02§1; D03§1.9; D04§10; D07§14; D08§2; D09§1.6; D11§1; D12§4; D13§7
- **Origin:** source
- **Status:** approved
- **Verification:** Report template sections separate facts, assumptions and recommendations.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-EVID-003 · MUST

The existence of code does not prove that functionality works. Code that compiles or builds is not operational until its behaviour has been verified.

- **Concepts:** C005
- **Sources:** D01§6; D02§2; D05§9; D07§1; D10§1; D10§11; D12§4; D09§1.5
- **Origin:** source
- **Status:** approved
- **Verification:** Status VERIFIED requires evidence_level ≥ VERIFIED_LOCAL.
- **Enforceability:** E-DET
- **Checks:** CHK-EVIDENCE-REQUIRED

### GOV-EVID-004 · MUST

Documentation does not prove implementation. For every documented control or feature, locate the implementation, confirm it is active, and record any drift between the documentation and the implementation.

- **Concepts:** C006, C072
- **Sources:** D07§1; D08§2; D09§1.3; D09§6; D10§1; D12§4; D05§3; D01§1
- **Origin:** source
- **Status:** approved
- **Verification:** Control assessments reference implementation evidence, not documents alone (evidence_level DOCUMENTED is not PASS).
- **Enforceability:** E-DET
- **Checks:** —

### GOV-EVID-005 · MUST

A configuration file being present does not mean the configuration is active. Verify that it is actually applied before treating it as evidence above CONFIGURED.

- **Concepts:** C071
- **Sources:** D09§2; D12§4
- **Origin:** source
- **Status:** approved
- **Verification:** evidence_level CONFIGURED cannot support verdict PASS.
- **Enforceability:** E-DET
- **Checks:** —

### GOV-EVID-006 · MUST

Never claim that tests passed, a control is verified, or a defect is fixed unless the check was actually executed. Retest before declaring a vulnerability or defect fixed.

- **Concepts:** C007, C141
- **Sources:** D03§8; D05§2.12; D05§16; D06§6; D06§12; D07§14; D08§5; D09§1.5; D10§9; D12§4; D09§8
- **Origin:** source
- **Status:** approved
- **Verification:** Every PASSED test result or fixed claim references a test-run artifact.
- **Enforceability:** E-DET
- **Checks:** CHK-TEST-CLAIM-BACKED

### GOV-EVID-007 · MUST

Never fabricate evidence. This includes screenshots, logs, test results, CVSS scores, prices, metrics, measurements and file paths.

- **Concepts:** C008, C213
- **Sources:** D03§5; D07§14; D09§7; D11§7; D12§4; D07§9
- **Origin:** source
- **Status:** approved
- **Verification:** Independent verification (K025).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-EVID-008 · MUST

Mark a control that does not apply as NOT_APPLICABLE and give a justification. Never record an inapplicable control as FAIL.

- **Concepts:** C019
- **Sources:** D03§3; D08§7; D09§6
- **Origin:** source
- **Status:** approved
- **Verification:** NOT_APPLICABLE rows require a justification field.
- **Enforceability:** E-DET
- **Checks:** CHK-NA-JUSTIFIED

### GOV-EVID-009 · MUST

Never report a vulnerability, defect or dead code based only on a keyword match or automated tool output. Tool output is a candidate. Classification requires tracing the execution path, including indirect references, dynamic execution, routing, events, RPCs and integrations.

- **Concepts:** C137, C102, C100
- **Sources:** D08§5P3; D09§4; D01§2; D01§3B; D04§3; D01§1; decision-log D-13
- **Origin:** source
- **Status:** approved
- **Verification:** Findings with confidence CONFIRMED reference trace evidence, not only tool output.
- **Enforceability:** E-JUDG
- **Checks:** CHK-DEAD-CANDIDATES

### GOV-EVID-018 · MUST

Every security or defect candidate that an agent raises during an assessment, whether from a tool, a code read, a crawl or a request probe, ends in exactly one recorded outcome in the assessment's report:

- a finding (K090) with confidence CONFIRMED, backed by a reproduction or by a complete source-to-sink trace with evidence that the path is reachable (GOV-EVID-009);
- a finding with confidence LIKELY, INCONCLUSIVE or UNVERIFIED (K013), which states what was tried, or why it was not tested (for example, a run limit was reached), and what evidence or access would settle it (GOV-PRIN-020);
- ruled out, naming the control that prevents it, where that control is (file and line, or the observed behaviour), and the evidence that it runs on every path that can reach the issue;
- not assessed here: out of scope (GOV-PRIN-014), or handed to the playbook named for it, as discovery does with its candidates.

Candidates with one root cause, such as repeated alerts of one rule on one code pattern, may share one outcome. None of these rules a candidate out on its own: general trust in a library, framework or helper; the absence of a tool alert; or one failed probe. A candidate is never dropped without one of these outcomes. When a tool's report is validated through K075, a candidate marked FALSE_POSITIVE must also meet the ruled-out evidence above.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-5-pack.md; decision-log D-83; idea adapted from github.com/usestrix/strix `strix/skills/analysis/counterevidence.md` (Apache-2.0, commit 60da59c)
- **Origin:** new
- **Status:** approved
- **Verification:** The assessment report's candidate log (K099 T11) lists every candidate raised, with its outcome (K013 `candidate_outcome`); each ruled-out entry names a control, its location and its path evidence; each not-assessed entry names the scope exclusion, the declared focus it falls outside, or the receiving playbook.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-83, harness inbox 2026-12-22 (5) pack, G1; harness note of 2026-12-22). The wording is the KB's own; no text was copied from the source.

### GOV-EVID-019 · MUST

Rate a finding's severity (K013) on the impact its evidence demonstrates, not on the worst case that a further, unproven chain could reach. Critical and High need evidence of the exploit or failure path and of its impact. For a finding whose path is not established (confidence LIKELY, INCONCLUSIVE or UNVERIFIED), rate the proven part, name the missing step, and record that step and the severity it would have if proven in the finding (`unproven_step`, `severity_if_proven`, K090), so triage does not lose it.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-5-pack.md; decision-log D-83; GOV-PRIN-018; idea adapted from github.com/usestrix/strix `strix/skills/analysis/severity_calibration.md` (Apache-2.0, commit 60da59c)
- **Origin:** new
- **Status:** approved
- **Verification:** Each Critical or High finding cites the exploit- or failure-path and impact evidence; findings with an unproven step name it and the severity it would have if proven (`unproven_step`, `severity_if_proven`).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-83, harness inbox 2026-12-22 (5) pack, G1; harness note of 2026-12-22).

### GOV-EVID-010 · MUST

Never conclude that something is secure, compliant or certified because no findings were reported or because automated tools passed.

- **Concepts:** C139
- **Sources:** D03§11; D08§10; D09§1.15; D09§11
- **Origin:** source
- **Status:** approved
- **Verification:** Report wording review.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-EVID-011 · MUST

Coverage percentages state their numerator and denominator explicitly. Untested items are never counted as passed.

- **Concepts:** C064
- **Sources:** D09§9
- **Origin:** source
- **Status:** approved
- **Verification:** Report template T4 requires numerator and denominator for any percentage; reviewer checks.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-EVID-012 · MUST

Record assessment outcomes in four separate fields, using the values in K013:

- `verdict` for controls;
- `evidence_level` for how far something has been verified;
- `confidence` for findings;
- the applicable domain enumeration.

Never merge them into a single status.

- **Concepts:** C040, C041, C043
- **Sources:** D06§14; D08§7; D12§4; D03§8; D01§4; D06§3; decision-log D-02a
- **Origin:** decision
- **Status:** approved
- **Verification:** Schema validation.
- **Enforceability:** E-DET
- **Checks:** CHK-VOCAB-VALID, CHK-SCHEMA-VALID

### GOV-EVID-013 · MUST

verdict PASS, confidence CONFIRMED, and any evidence_level of VERIFIED_LOCAL or higher each require at least one evidence reference. Each reference must state the environment in which the verification happened: source, local, test, staging, production or documentation.

- **Concepts:** C042
- **Sources:** D12§4; D10§11; decision-log D-02
- **Origin:** decision
- **Status:** approved
- **Verification:** Schema conditional requirements.
- **Enforceability:** E-DET
- **Checks:** CHK-EVIDENCE-REQUIRED

### GOV-EVID-014 · MUST

Track implementation progress (work_status) separately from verification (evidence_level and test results).

- **Concepts:** C292
- **Sources:** D06§11; decision-log D-03a
- **Origin:** source
- **Status:** approved
- **Verification:** Schema separates fields.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### GOV-EVID-016 · MUST

verdict PASS requires evidence_level IMPLEMENTED_IN_CODE or higher **and** at least one verification evidence reference: test_run, command_output, runtime, telemetry or human_attestation. A library, function or configuration that merely exists never supports PASS.

- **Concepts:** C005, C040
- **Sources:** D01§6; D02§2; D05§9; D07§1; D10§1; D10§11; D12§4; D09§1.5; D06§14; D08§7; decision-log D-23; D09 §1
- **Origin:** decision
- **Status:** approved
- **Verification:** control-assessment.schema.json PASS condition.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID, CHK-EVIDENCE-REQUIRED

### GOV-EVID-015 · MUST

Never accept an earlier review, audit, report or document as fact. Independently re-verify every claim you rely on before acting on it. The independent verification procedure is defined in K025.

- **Concepts:** C266
- **Sources:** D04§ROLE; D09§6
- **Origin:** source
- **Status:** approved
- **Verification:** Review-validation records (validation_status).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-EVID-017 · MUST

Do not edit a script, or a file it sources, while a run of it is in progress. A run during which its script changed is not evidence for either version; run it again.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Run timestamps compared with the script's change history.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G8; harness note of 2026-12-01). Shells read scripts incrementally, so such a run executes a mix of old and new text.
