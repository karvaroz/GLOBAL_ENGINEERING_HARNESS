# W1 Approval Pack — Governance Layer

**Prepared:** 2026-11-17 · **Applies to:** commit `cbde57a` on `main` · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17 (decision-log D-32)

This pack lists everything in wave W1 that needs a human decision before its rules can move from `draft` to `approved`. Rule text is copied verbatim from `kb/` by script, so what you approve here is exactly what is in the KB.

## Summary

| Part | What | Count | Effort |
|---|---|---|---|
| A | **New content** — not in your 13 source prompts; requires a named approver | 3 rules + 3 wording items | Read each carefully |
| B | **Decision rules** — wording derived from your decisions D-01 … D-31 | 20 | Check each matches what you decided |
| C | **Source rules** — restated from the source prompts | 47 | Skim; approve in bulk, list exceptions |
| | **Total W1 rules** | **70** | |

W1 rules by document:

| K-ID | Document | Rules |
|---|---|---|
| K010 | [Operating Principles](../kb/01-governance/operating-principles.md) | 21 |
| K011 | [Authority and Approval Gates](../kb/01-governance/authority-and-approval-gates.md) | 11 |
| K012 | [Evidence and Verification Model](../kb/01-governance/evidence-and-verification-model.md) | 16 |
| K013 | [Classification Vocabularies](../kb/01-governance/classification-vocabularies.md) | 5 |
| K015 | [Exceptions and Waivers](../kb/01-governance/exceptions-and-waivers.md) | 7 |
| K016 | [Traceability Model](../kb/01-governance/traceability-model.md) | 6 |
| K017 | [Single-Source-of-Truth Registry](../kb/01-governance/ssot-registry.md) | 4 |

Levels: 66 MUST, 4 SHOULD. Every rule is currently `Status: draft`.

**Not in this pack** (they belong to W2 or W0 and get their own review): CICD-GHA-004 (origin new, GitHub Actions profile K062), the K110 standards mapping, and OUT-10 (which Secure SDLC framework to adopt, if any).

## How to fill this in

1. Tick one box per item. For **Approve with change** or **Reject**, write the change or reason in *Notes*.
2. Part C can be approved in one tick; list any rule IDs you want to pull out for discussion.
3. Sign the block at the end and hand the pack back. Claude then applies it (next section).

### How approvals are applied

- Each approved rule gets `- **Status:** approved`. Each approved `origin: new` rule also gets `approved by <your name> on <date>` in its **Note** — `kb_check.py` fails an approved new rule without it (CHK-KB-PROVENANCE).
- Approvals are applied **in `kb/` directly**, as `kb/tools/build/README.md` requires ("once a human edits or approves a file in `kb/`, that file becomes the source of truth"). The approved files are then excluded from regeneration (`FROZEN` in `gen_w1_docs.py`).
- "Approve with change" edits are applied the same way, then re-checked with `kb_check.py`. A changed rule stays `draft` until you confirm the new text.
- The decisions are logged in `discovery/decision-log.md` as a new entry, so the approval itself is traceable.

---

## Part A — New content (needs a named approver)

These items were written during consolidation. None of your source prompts states them, so they cannot be approved by reference to a source.

### GOV-EXC-006 · MUST — [K015 Exceptions and Waivers](../kb/01-governance/exceptions-and-waivers.md)

> A waiver record also states the rule ID(s) it applies to, its scope (files, components, task IDs), the justification, and the risk accepted.

- **Why it is new:** These fields are not in the sources (D-24). Needs approver.
- **Based on:** decision-log D-24
- **Enforced by:** waiver.schema.json (K089). (E-DET)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### GOV-EXC-002 · MUST — [K015 Exceptions and Waivers](../kb/01-governance/exceptions-and-waivers.md)

> Any suppression added to lint, static-analysis, security-scanner or test configuration references a valid, unexpired waiver ID.

- **Why it is new:** The sources forbid suppressing findings to pass (D06 §12) and require exception approval (D05 §13). Tying suppressions to waiver IDs is an extension. Needs approver.
- **Based on:** D05§13; D06§12; D12§7
- **Enforced by:** Diff check on suppression annotations and config. (E-DET)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### GOV-EXC-005 · MUST — [K015 Exceptions and Waivers](../kb/01-governance/exceptions-and-waivers.md)

> A waiver never covers exposing secrets or skipping authorization enforcement. Those problems must be fixed.

- **Why it is new:** New in W1: derived from GOV-PRIN-012 and GOV-PRIN-017. Needs approver.
- **Based on:** D05§2.5; D05§7; D12§7; D03§1.8; D05§2; D06§3; D08§2; D09§1.9; D10§5; D10§13; D11§13; D12§9
- **Enforced by:** Waiver validation rejects these rule IDs. (E-DET)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### A4 — Severity definitions (findings) — [K013](../kb/01-governance/classification-vocabularies.md)

The five level *names* come from the sources (D03 §8, D08 §5, D09 §7, D12 §5) and decision D-01a. The sources never define them; these definitions are new.

| Severity | Definition |
|---|---|
| Critical | Exploitable or already-occurring issue with severe impact: unauthorized data exposure, authentication or authorization bypass, data loss or corruption, exposed secrets, or system-wide failure |
| High | Significant security, functional or reliability impact that is likely to be exploited or encountered |
| Medium | Real defect with limited impact, or one that needs uncommon conditions to occur |
| Low | Minor impact |
| Informational | No direct impact: a hardening note or observation |

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### A5 — Priority definitions (tasks and requirements) — [K013](../kb/01-governance/classification-vocabularies.md)

The single P0–P3 scale is your decision D-01b. The wording of each universal definition below is new. The per-source examples in K013 are verbatim and are not up for approval.

| Priority | Universal definition |
|---|---|
| P0 | Must be resolved before anything else ships. Covers active critical exposure, data-integrity or data-loss risk, exposed secrets, or a blocker that prevents all other work. |
| P1 | Required for core functionality, or a foundation that unblocks significant later work. High-severity issues. |
| P2 | Important improvements and medium-severity issues, scheduled after P0 and P1 |
| P3 | Opportunistic enhancements, optimization and cleanup |

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### A6 — `task_type` values — [K013](../kb/01-governance/classification-vocabularies.md)

**Values:** FEATURE, BUGFIX, SECURITY_FIX, REFACTOR, REMOVAL, DOCS, AUDIT, CHORE.

Needed to enforce D-16 (every BUGFIX has a regression test), D-11 (REMOVAL needs named approval) and D-22 (AUDIT tasks need no approval). `task.schema.json` already requires the field.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---

## Part B — Rules derived from your decisions

Check that each statement says what you decided. Where a rule was graded MUST or SHOULD by decision rather than by the source wording (D-30), that is noted.

### K010 — [Operating Principles](../kb/01-governance/operating-principles.md)

#### GOV-PRIN-015 · MUST

> Ask only questions that cannot be answered by inspecting the project. While information is missing, keep working on whatever it does not block.

- **Implements:** D-30 — A plain, unqualified imperative in a source is MUST

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K011 — [Authority and Approval Gates](../kb/01-governance/authority-and-approval-gates.md)

#### GOV-AUTH-001 · MUST

> Discovery, audit and planning phases are **read-only**. In a read-only phase an agent may only:
>
> - read files;
> - run non-mutating commands;
> - run existing test suites and analysers that are already installed locally, writing their output only to a scratch area;
> - run dynamic tests under GOV-AUTH-003;
> - create or update **only the output files the playbook declares**, under `docs/` including `docs/registers/` (D-21).

- **Implements:** D-10 — Read-only phases follow a three-tier model; D-21 — Output-artifact exemption

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-AUTH-002 · MUST

> In a read-only phase, an agent must not:
>
> - install packages or tools;
> - modify tracked files or configuration, other than the declared outputs allowed by GOV-AUTH-001;
> - alter database schemas;
> - write to any shared or production system.

- **Implements:** D-10 — Read-only phases follow a three-tier model

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-AUTH-003 · MUST

> Run dynamic tests (for example DAST or request probing) only against **local or staging** environments that the user has explicitly authorized. All of the following apply:
>
> - use test accounts and synthetic data;
> - never use real customer data;
> - no uncontrolled request flooding;
> - no destructive operations;
> - run denial-of-service or load-flooding tests only with explicit authorization specific to that environment and test (D-31);
> - document the exact test conditions so the evidence is reproducible.

- **Implements:** D-10 — Read-only phases follow a three-tier model; D-31 — Denial-of-service and load-flooding tests are allowed only with explicit authorization specific to that environment and test (D09 §1.8)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-AUTH-004 · MUST

> Playbooks never authorize themselves. Implementation may consume only tasks listed in an active, unexpired approval object (K088) that a human approver granted. Tasks of type AUDIT are read-only and need no approval (D-22).

- **Implements:** D-11 — The harness owns the approval gate; D-22 — Tasks of type AUDIT are read-only and need no `approval_id`

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-AUTH-005 · MUST

> Deleting or removing existing functionality requires task-level approval that names each item: files, functions, endpoints, database objects, permissions. Approval of a broader scope does not authorize deletion.

- **Implements:** D-11 — The harness owns the approval gate

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-AUTH-009 · MUST

> VERIFIED_PRODUCTION evidence may come only from read-only telemetry or health checks that the harness is explicitly authorized to query, or from attestation by an authorized human (recorded with identity and timestamp). Agents never write to, deploy to or reconfigure production in order to obtain evidence.

- **Implements:** D-19 — VERIFIED_PRODUCTION evidence may come from exactly two sources

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-AUTH-011 · MUST

> Every code change passes the IN_REVIEW status, with a reviewer who is not its author, before it can reach VERIFIED.

- **Implements:** D-03c — "In review" is mandatory for every code change

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K012 — [Evidence and Verification Model](../kb/01-governance/evidence-and-verification-model.md)

#### GOV-EVID-012 · MUST

> Record assessment outcomes in four separate fields, using the values in K013:
>
> - `verdict` for controls;
> - `evidence_level` for how far something has been verified;
> - `confidence` for findings;
> - the applicable domain enumeration.
>
> Never merge them into a single status.

- **Implements:** D-02a — Four orthogonal fields

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-EVID-013 · MUST

> verdict PASS, confidence CONFIRMED, and any evidence_level of VERIFIED_LOCAL or higher each require at least one evidence reference. Each reference must state the environment in which the verification happened: source, local, test, staging, production or documentation.

- **Implements:** D-02 — Verdict, evidence and confidence vocabularies

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-EVID-016 · MUST

> verdict PASS requires evidence_level IMPLEMENTED_IN_CODE or higher **and** at least one verification evidence reference: test_run, command_output, runtime, telemetry or human_attestation. A library, function or configuration that merely exists never supports PASS.

- **Implements:** D-23 — verdict PASS requires evidence_level ≥ IMPLEMENTED_IN_CODE and at least one verification evidence kind: test_run, command_output, runtime, telemetry …

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K013 — [Classification Vocabularies](../kb/01-governance/classification-vocabularies.md)

#### GOV-VOC-001 · MUST

> Every enumerated field in a harness artifact (finding, task, requirement, test case, control assessment, report, KB document) uses only the values defined in `vocabularies.json`. Legacy terms are converted with the synonym map before they are stored.

- **Implements:** D-01 — Priority and severity scales; D-02 — Verdict, evidence and confidence vocabularies; D-03 — Status lifecycles; D-05 — Two separate fields

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-VOC-002 · MUST

> Severity applies to findings, and priority applies to tasks and requirements. Never use a severity value as a priority, or a priority value as a severity.

- **Implements:** D-01 — Priority and severity scales

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-VOC-003 · MUST

> Assign priority by judgment, informed by severity, dependencies (critical path) and business value. It is not computed mechanically from severity.

- **Implements:** D-01b — Priority applies to tasks

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-VOC-004 · MUST

> Record complexity (risk and difficulty) and effort (size) as separate fields. Effort never uses time units.

- **Implements:** D-05 — Two separate fields

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-VOC-005 · MUST

> Work status follows this lifecycle:
>
> NOT_STARTED → READY → IN_PROGRESS → IN_REVIEW → IMPLEMENTED_UNVERIFIED → VERIFIED → DONE
>
> BLOCKED and NOT_APPLICABLE may be entered from any state.
>
> - READY requires the dependencies to be met and the acceptance criteria to be defined.
> - BLOCKED requires the blocker to be named.
> - NOT_APPLICABLE requires a justification.
> - DONE requires VERIFIED **and** acceptance by the approver (`accepted_by`).

- **Implements:** D-03b — Work status uses 9 values

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K015 — [Exceptions and Waivers](../kb/01-governance/exceptions-and-waivers.md)

#### GOV-EXC-007 · SHOULD

> A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver.

- **Implements:** D-24 — Waivers apply to MUST rules only

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K017 — [Single-Source-of-Truth Registry](../kb/01-governance/ssot-registry.md)

#### GOV-SSOT-001 · MUST

> Each information type in the registry has exactly one owner artifact. Other artifacts reference the owner by path or ID and never copy its normative content.

- **Implements:** D-09 — K017 holds an SSOT registry

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-SSOT-002 · MUST

> When a project already has an owner artifact for an information type, that artifact stays the owner. Its location overrides the default layout.

- **Implements:** D-08 — Playbooks write under `docs/`, using lower-kebab file names and one home per artifact type

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### GOV-SSOT-004 · MUST

> Before creating a new folder or document type in a project, check for an existing location and recommend one first.

- **Implements:** D-30 — A plain, unqualified imperative in a source is MUST

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---

## Part C — Rules restated from the source prompts

These carry the grade their source wording implies (D-30: a plain imperative is MUST; "should / prefer / consider" is SHOULD). The **Sources** column points to the prompt sections (D01–D13, see `discovery/document-catalog.md`).

**Bulk decision:** ☑ Approve all Part C rules except those listed here: *none*

### K010 — [Operating Principles](../kb/01-governance/operating-principles.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-PRIN-001 | MUST | Inspect the actual project before making assumptions, recommendations or changes. That means the source code, configuration, schemas, infrastructure definitions, tests and documentation. Do not rely only on README files, requirements documents or earlier AI-generated reports. | D01§8; D02§1; D03§1.1; D04§1; D05§2.1; D06§3; D07§1; D08§2; D09§1.1; D10§1; D11§1; D12§2; D13§3 | ☐ |
| GOV-PRIN-002 | MUST | Never invent files, functions, endpoints, dependencies, database objects, configuration, infrastructure, requirements, business rules, user roles, vulnerabilities, security controls, prices, metrics or results. When information is missing, record it as unknown. Do not fill the gap with an assumption. | D01§3C; D02§1; D03§1.4; D04§10; D05§10; D06§12; D07§1; D08§2; D09§1.2; D10§16.3; D11§1; D12§2; D13§3 | ☐ |
| GOV-PRIN-003 | MUST | Preserve existing functionality. This includes business rules, integrations, database behaviour, URLs, permissions and user workflows. When a change could affect existing functionality, stop and explain the risk before implementing it. | D01§6; D02§ops; D03§1.5; D04§5; D05§1; D06§1; D06§13; D08§2; D09§1.10; D10§16.2; D11§9; D12§7; D13§10 | ☐ |
| GOV-PRIN-004 | MUST | Implement changes in small, independently verifiable batches. After each batch:<br><br>- run the relevant tests; - run linting, type checks and builds where they exist; - review the diff; - compare behaviour against the baseline; - update the tracking records.<br><br>Start the next batch only when the current one is verified or explicitly recorded as blocked. | D01§6; D05§14; D06§12; D06§13; D08§5P6; D10§16.11; D12§7; D13§10 | ☐ |
| GOV-PRIN-005 | MUST | Do not introduce dependencies, frameworks, services, infrastructure or abstractions without demonstrated need. Every new dependency must have a recorded justification. | D01§6; D02§ops; D03§1.12; D05§2.6; D06§12; D08§5P6; D10§16.4; D13§6 | ☐ |
| GOV-PRIN-006 | SHOULD | Prefer free and open-source tools when they meet the requirement. The default code-quality toolchain uses free tools only. | D03§1.11; D05§6; D06§2.9; D06§8; D08§8; D10§4; decision-log D-15 (revised) | ☐ |
| GOV-PRIN-007 | MUST | Adapt standards, checks and tools to the project's actual stack and architecture. Do not impose controls that do not apply. Mark them NOT_APPLICABLE with a justification (GOV-EVID-008). | D03§3; D05§2.3; D05§4; D06§2; D08§4; D12§3 | ☐ |
| GOV-PRIN-008 | MUST | Before creating something new, search for an existing implementation, convention, tool or component and reuse it. Do not duplicate business logic. | D01§6; D06§3; D07§10; D07§14; D13§6; D13§10; D06 §12 | ☐ |
| GOV-PRIN-009 | MUST | Record significant architecture and engineering decisions as decision records. The ADR format is defined in K023 and K098. | D02§11; D05§2.11; D06§2.8; D10§2; D10§16.10; D11§11 | ☐ |
| GOV-PRIN-010 | MUST | Never hide failures, suppress findings, weaken tests or lower thresholds to obtain a passing result. How a lawful exception is recorded is defined in GOV-EXC-002. | D05§13; D06§12; D12§7 | ☐ |
| GOV-PRIN-011 | MUST | Design and operate systems to be secure by default and to fail securely. | D05§final; D06§1; D10§2 | ☐ |
| GOV-PRIN-012 | MUST | Never weaken authentication, authorization, privacy, data protection or any other security control for convenience, performance or simplicity. | D05§2.5; D05§7; D12§7 | ☐ |
| GOV-PRIN-013 | MUST | Do not overwrite or discard existing user changes. | D12§7 | ☐ |
| GOV-PRIN-014 | MUST | Respect the declared scope and exclusions of a task. If an in-scope problem depends on an excluded area, document the dependency. Do not extend the investigation into that area. | D04§9 | ☐ |
| GOV-PRIN-016 | SHOULD | Apply SOLID, DRY, KISS, YAGNI, separation of concerns, least privilege and defense in depth where they fit the actual stack. Do not use them to justify rewrites made for stylistic reasons. | D03§4; D06§2; D10§2; D12§3A; D10§16; D06§2.3; D05§14 | ☐ |
| GOV-PRIN-017 | MUST | Never expose secrets, credentials, access tokens, private keys or personal data in reports, logs, test fixtures, generated documentation or prompts. | D03§1.8; D05§2; D06§3; D08§2; D09§1.9; D10§5; D10§13; D11§13; D12§9 | ☐ |
| GOV-PRIN-018 | MUST | Do not exaggerate severity, invent findings to produce output, or present a personal preference as a defect. | D12§5; D13§12; D04§4; D13§9; D10§8 | ☐ |
| GOV-PRIN-019 | MUST | Preserve existing documentation and historical findings. Update registers in place: never delete valid information and never create duplicate entries. Ownership of each information type is defined in GOV-SSOT-001. | D12§6 | ☐ |
| GOV-PRIN-020 | MUST | Report limitations explicitly. This covers missing access, unverifiable items, checks that could not be performed, and the exact command, access or evidence needed to complete them. | D03§11; D04§10; D07§final; D09§5; D12§8 | ☐ |
| GOV-PRIN-021 | MUST | Before introducing any paid service or tool, identify its cost class (free, usage-limited, paid, recurring), explain the benefit, and present the alternatives. Record paid tools and recurring costs separately from free ones. | D03§1.11; D05§6; D06§2.9; D06§8; D08§8; D10§4 | ☐ |

### K011 — [Authority and Approval Gates](../kb/01-governance/authority-and-approval-gates.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-AUTH-006 | MUST | No production change and no deployment to production without explicit human authorization. CI/CD must not deploy to production automatically. | D06§2.12; D06§8; D07§14; D10§16.6; D11§13; D12§7 | ☐ |
| GOV-AUTH-007 | MUST | No destructive or irreversible operation without explicit approval. This includes data deletion, destructive migrations, production writes and history rewrites. | D01§6; D03§1.7; D04§10; D08§2; D09§1.8; D10§16.7 | ☐ |
| GOV-AUTH-008 | MUST | Changes to database schemas, backend contracts, permissions or business rules require explicit approval that names the change. This also applies when the change is a side effect of other work, for example UX work. | D13§10; D06§12; D05§10; D07§14; D10§6; D12§3C | ☐ |
| GOV-AUTH-010 | MUST | Work follows staged authority. Stages are not skipped:<br><br>1. discovery (read-only) 2. design and plan 3. human approval 4. implementation in batches 5. verification 6. progressive enforcement 7. continuous improvement | D05§15; D06§13; D08§5; D13§11 | ☐ |

### K012 — [Evidence and Verification Model](../kb/01-governance/evidence-and-verification-model.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-EVID-001 | MUST | Support every finding, verdict and status claim with concrete evidence. Each evidence reference must resolve to one of:<br><br>- a file and line; - a configuration entry; - command output; - a test-run artifact; - runtime or telemetry data; - a human attestation. | D01§5B; D03§1.3; D04§4; D05§2.4; D06§3; D08§5; D09§1.13; D11§1; D12§4; D13§7 | ☐ |
| GOV-EVID-002 | MUST | Label every statement as one of: a confirmed fact, an assumption, a recommendation, or an unknown. Never present an assumption or a recommendation as a fact. | D02§1; D03§1.9; D04§10; D07§14; D08§2; D09§1.6; D11§1; D12§4; D13§7 | ☐ |
| GOV-EVID-003 | MUST | The existence of code does not prove that functionality works. Code that compiles or builds is not operational until its behaviour has been verified. | D01§6; D02§2; D05§9; D07§1; D10§1; D10§11; D12§4; D09§1.5 | ☐ |
| GOV-EVID-004 | MUST | Documentation does not prove implementation. For every documented control or feature, locate the implementation, confirm it is active, and record any drift between the documentation and the implementation. | D07§1; D08§2; D09§1.3; D09§6; D10§1; D12§4; D05§3; D01§1 | ☐ |
| GOV-EVID-005 | MUST | A configuration file being present does not mean the configuration is active. Verify that it is actually applied before treating it as evidence above CONFIGURED. | D09§2; D12§4 | ☐ |
| GOV-EVID-006 | MUST | Never claim that tests passed, a control is verified, or a defect is fixed unless the check was actually executed. Retest before declaring a vulnerability or defect fixed. | D03§8; D05§2.12; D05§16; D06§6; D06§12; D07§14; D08§5; D09§1.5; D10§9; D12§4; D09§8 | ☐ |
| GOV-EVID-007 | MUST | Never fabricate evidence. This includes screenshots, logs, test results, CVSS scores, prices, metrics, measurements and file paths. | D03§5; D07§14; D09§7; D11§7; D12§4; D07§9 | ☐ |
| GOV-EVID-008 | MUST | Mark a control that does not apply as NOT_APPLICABLE and give a justification. Never record an inapplicable control as FAIL. | D03§3; D08§7; D09§6 | ☐ |
| GOV-EVID-009 | MUST | Never report a vulnerability, defect or dead code based only on a keyword match or automated tool output. Tool output is a candidate. Classification requires tracing the execution path, including indirect references, dynamic execution, routing, events, RPCs and integrations. | D08§5P3; D09§4; D01§2; D01§3B; D04§3; D01§1; decision-log D-13 | ☐ |
| GOV-EVID-010 | MUST | Never conclude that something is secure, compliant or certified because no findings were reported or because automated tools passed. | D03§11; D08§10; D09§1.15; D09§11 | ☐ |
| GOV-EVID-011 | MUST | Coverage percentages state their numerator and denominator explicitly. Untested items are never counted as passed. | D09§9 | ☐ |
| GOV-EVID-014 | MUST | Track implementation progress (work_status) separately from verification (evidence_level and test results). | D06§11; decision-log D-03a | ☐ |
| GOV-EVID-015 | MUST | Never accept an earlier review, audit, report or document as fact. Independently re-verify every claim you rely on before acting on it. The independent verification procedure is defined in K025. | D04§ROLE; D09§6 | ☐ |

### K015 — [Exceptions and Waivers](../kb/01-governance/exceptions-and-waivers.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-EXC-001 | MUST | Every exception to a **MUST** rule is a recorded waiver that has an approver, an expiry date, and a periodic review. | D05§4; D05§13; decision-log D-24 | ☐ |
| GOV-EXC-003 | MUST | An expired waiver no longer exempts anything. The affected check fails until the waiver is renewed or the issue is fixed. | D05§4; D05§13 | ☐ |
| GOV-EXC-004 | MUST | Review each waiver no later than its review date. List open waivers, with their review and expiry dates, in the waiver register. | D05§4; D05§13 | ☐ |

### K016 — [Traceability Model](../kb/01-governance/traceability-model.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-TRC-001 | MUST | Every requirement is linked to at least one test case (VERIFIES) or to an explicit, named blocker. | D07§2; D07§15 | ☐ |
| GOV-TRC-002 | MUST | Every finding with confidence CONFIRMED or LIKELY is linked to a task (ADDRESSES) or carries an explicit disposition. Dispositions include FALSE_POSITIVE, ALREADY_FIXED, OUT_OF_SCOPE, an accepted waiver, or NOT_APPLICABLE. | D04§8; D05§9; D06§7; D07§2; D10§11; D02§10; D01 §7 | ☐ |
| GOV-TRC-003 | MUST | Every task is linked to at least one requirement (SATISFIES) or finding (ADDRESSES), and to the milestone it belongs to (PART_OF) when milestones exist. | D04§8; D05§9; D06§7; D07§2; D10§11; D02§10; D02§5; D04§7 | ☐ |
| GOV-TRC-004 | MUST | Preserve original requirement IDs and source references. Record an imported item's original identifier in `source_ref`. | D02§2; D07§2; D07§1; D07§11 | ☐ |
| GOV-TRC-005 | MUST | Every PASSED, FAILED or INCONCLUSIVE test result is linked to an evidence artifact (EVIDENCES). A BLOCKED result names its blocker. | D03§8; D05§2.12; D05§16; D06§6; D06§12; D07§14; D08§5; D09§1.5; D10§9; D12§4; D04§8; D05§9; D06§7; D07§2; D10§11; D02§10 | ☐ |
| GOV-TRC-006 | SHOULD | Trace each feature to its business requirement, frontend implementation, backend implementation, database dependencies, permissions, security requirements, automated tests and verification evidence. | D04§8; D05§9; D06§7; D07§2; D10§11; D02§10 | ☐ |

### K017 — [Single-Source-of-Truth Registry](../kb/01-governance/ssot-registry.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-SSOT-003 | MUST | Documentation describes the actual implementation. Update it in the same change that alters architecture, workflows, APIs or operational procedures. | D10§12; D11§13 | ☐ |

---

## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| Part A decisions recorded above | ☑ |
| Part B decisions recorded above | ☑ |
| Part C bulk decision recorded above | ☑ |

Once signed, ask Claude to "apply the W1 approval pack". Rules you rejected or changed stay `draft`; the rest become `approved`, and `kb_check.py` is re-run to confirm.
