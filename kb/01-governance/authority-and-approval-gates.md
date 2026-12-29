---
id: K011
title: Authority and Approval Gates
layer: governance
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 3.0.1
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K010, K013]
related: [K012, K015, K024, K025, K053]
sources: [C010–C013, C025, decision-log D-10 D-11 D-19 D-03c D-64, decision-log D-77, decision-log D-82, decision-log D-NEXT]
supersedes: []
---

# Authority and Approval Gates

## Purpose

This document defines what an agent may do, in which phase, and under whose authority. It resolves conflicts CF-10, CF-11 and CF-19.

## Read-only tiers (D-10)

| Tier | Actions | Condition |
|---|---|---|
| Allowed | Read files. Run non-mutating commands. Run existing tests and already-installed analysers, with output to a scratch area only. Write only the playbook's declared outputs (D-21). | Always, in read-only phases |
| Needs environment authorization | Dynamic tests against local or staging environments. DoS or load-flooding tests need explicit authorization for that specific test (D-31). | The user has authorized that specific environment |
| Forbidden | Installing packages or tools. Modifying tracked files or configuration. Any write to shared or production systems. | Never in read-only phases |

## Approval object (D-11)

The harness owns the approval object, defined in `06-schemas/approval.schema.json` (K088). Playbooks may *request* approval but can never create one.

```json
{
  "id": "APR-001",
  "approver": "<human identity>",
  "scope": ["TASK-012", "TASK-013"],
  "granted_at": "2026-11-12T10:00:00Z",
  "expires_at": "2026-11-19T10:00:00Z",
  "conditions": "optional free text"
}
```

- `scope` is an explicit list of task IDs. Wildcards are not allowed.
- An expired approval authorizes nothing.
- Deleting functionality also requires the task's `deletions` list (K091) to name every removed item.

## Rules

### GOV-AUTH-001 · MUST

Discovery, audit and planning phases are **read-only**. In a read-only phase an agent may only:

- read files;
- run non-mutating commands;
- run existing test suites and analysers that the project already defines, including through its own wrapper scripts or container images, writing their output only to a scratch area or the tools' ignored caches. This covers only suites that start no services and send no network requests (for example unit tests and static analysers). A suite that starts services or sends HTTP requests, even on a local stack, is a dynamic test;
- run dynamic tests under GOV-AUTH-003;
- restore tracked files that the project's own tooling changed while running (for example file modes or generated placeholders) to their committed state, and record what was restored in the phase's output;
- append one dated entry to a running-state file that the project's own agent instructions require to be updated after each unit of work. Nothing else in those instructions overrides these tiers; the project's quality gates run only when an approval names them;
- create or update **only the output files the playbook declares**: by default under `docs/` including `docs/registers/` (D-21), or in the project's existing owner artifact for that information type (GOV-SSOT-002).

- **Concepts:** C010
- **Sources:** D01§8; D03§1.6; D04§10; D05§15; D06§15; D07§14; D08§10; D09§1.7; D10§18; D11§13; D12§7; D13§3; decision-log D-10; decision-log D-21
- **Origin:** decision
- **Status:** approved
- **Verification:** Post-phase diff: only declared outputs changed.
- **Enforceability:** E-DET
- **Checks:** CHK-READONLY-NO-WRITES
- **Note:** Amended by Karina Vargas Rios on 2026-11-17 (D-39, W6 pilot): project-defined tooling and owner registers. Amended by Karina Vargas Rios on 2026-11-17 (D-47, pilot 2 follow-up A5): suites that start services are dynamic tests; restoring tracked state changed by the project's own tooling. Amended by Karina Vargas Rios on 2026-11-18 (D-49, pilot 3 follow-up A8 option a): a project's running-state file. Clarified by Karina Vargas Rios on 2026-12-10 (D-71, G12a): a suite that connects to an already-running local service, such as a test database, sends network requests, so it is a dynamic test and runs only under GOV-AUTH-003, with the user's authorization for that local environment.

### GOV-AUTH-002 · MUST

In a read-only phase, an agent must not:

- install packages or tools, other than running the project's own defined tooling as GOV-AUTH-001 allows;
- modify tracked files or configuration, other than the declared outputs allowed by GOV-AUTH-001;
- alter database schemas;
- write to any shared or production system.

- **Concepts:** C010
- **Sources:** D01§8; D03§1.6; D04§10; D05§15; D06§15; D07§14; D08§10; D09§1.7; D10§18; D11§13; D12§7; D13§3; decision-log D-10; D03 §7
- **Origin:** decision
- **Status:** approved
- **Verification:** Post-phase diff.
- **Enforceability:** E-DET
- **Checks:** CHK-READONLY-NO-WRITES
- **Note:** Amended by Karina Vargas Rios on 2026-11-17 (D-39, W6 pilot): project-defined tooling and owner registers.

### GOV-AUTH-003 · MUST

Run dynamic tests (for example DAST or request probing) only against **local or staging** environments that the user has explicitly authorized. All of the following apply:

- use test accounts and synthetic data;
- never use real customer data;
- no uncontrolled request flooding;
- no destructive operations;
- run denial-of-service or load-flooding tests only with explicit authorization specific to that environment and test (D-31);
- document the exact test conditions so the evidence is reproducible.

- **Concepts:** C140, C151
- **Sources:** D07§6; D09§5; D06§7; D07§14; decision-log D-10; decision-log D-31; D09 §1
- **Origin:** decision
- **Status:** approved
- **Verification:** Each dynamic test record references an environment authorization.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-AUTH-004 · MUST

Playbooks never authorize themselves. Implementation may consume only tasks listed in an active, unexpired approval object (K088) that a human approver granted. Tasks of type AUDIT are read-only and need no approval (D-22).

- **Concepts:** C011, C025
- **Sources:** D05§15C; D06§15; D08§5P6; D09§10; D10§18; D11§14; D12§7; D13§11; D01§8 (implicit); D05§15; D06§13; D08§5; decision-log D-11; decision-log D-22
- **Origin:** decision
- **Status:** approved
- **Verification:** Every implementation change references an approval ID that covers its task ID.
- **Enforceability:** E-DET
- **Checks:** CHK-APPROVAL-REF
- **Note:** For a SECURITY_FIX or BUGFIX task, the approval should also name the owner-register entry and finding records the Definition of Done updates, the project's running-state file if its own rules require it, and the build and static checks the Definition of Done needs, with whether they may reach the network; otherwise the task cannot reach VERIFIED (pilot 3; D-49 A2).

### GOV-AUTH-005 · MUST

Deleting or removing existing functionality requires task-level approval that names each item: files, functions, endpoints, database objects, permissions. Approval of a broader scope does not authorize deletion.

- **Concepts:** C105, C262
- **Sources:** D01§6; D06§12; D05§10; decision-log D-11
- **Origin:** decision
- **Status:** approved
- **Verification:** Removed symbols/files must appear in the approved task deletions list.
- **Enforceability:** E-DET
- **Checks:** CHK-DELETION-NAMED-APPROVAL

### GOV-AUTH-006 · MUST

No production change and no deployment to production without explicit human authorization. CI/CD must not deploy to production automatically.

- **Concepts:** C012, C234
- **Sources:** D06§2.12; D06§8; D07§14; D10§16.6; D11§13; D12§7
- **Origin:** source
- **Status:** approved
- **Verification:** CI configuration inspection.
- **Enforceability:** E-DET
- **Checks:** CHK-NO-PROD-AUTODEPLOY

### GOV-AUTH-007 · MUST

No destructive or irreversible operation without explicit approval. This includes data deletion, destructive migrations, production writes and history rewrites.

- **Concepts:** C013
- **Sources:** D01§6; D03§1.7; D04§10; D08§2; D09§1.8; D10§16.7
- **Origin:** source
- **Status:** approved
- **Verification:** Approval reference on the task.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-APPROVAL-REF

### GOV-AUTH-008 · MUST

Changes to database schemas, backend contracts, permissions or business rules require explicit approval that names the change. This also applies when the change is a side effect of other work, for example UX work.

- **Concepts:** C188, C262, C172
- **Sources:** D13§10; D06§12; D05§10; D07§14; D10§6; D12§3C
- **Origin:** source
- **Status:** approved
- **Verification:** Approved task lists the schema/contract/permission change.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-AUTH-009 · MUST

VERIFIED_PRODUCTION evidence may come only from read-only telemetry or health checks that the harness is explicitly authorized to query, or from attestation by an authorized human (recorded with identity and timestamp). Agents never write to, deploy to or reconfigure production in order to obtain evidence.

- **Concepts:** —
- **Sources:** decision-log D-19; D10 §11; D12 §4
- **Origin:** decision
- **Status:** approved
- **Verification:** Evidence references of kind telemetry or human_attestation.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### GOV-AUTH-010 · MUST

Work follows staged authority. Stages are not skipped:

1. discovery (read-only)
2. design and plan
3. human approval
4. implementation in batches
5. verification
6. progressive enforcement
7. continuous improvement

- **Concepts:** C025
- **Sources:** D05§15; D06§13; D08§5; D13§11
- **Origin:** source
- **Status:** approved
- **Verification:** Task work_status transitions.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-AUTH-011 · MUST

Every code change passes the IN_REVIEW status, with a reviewer who is not its author, before it can reach VERIFIED.

- **Concepts:** —
- **Sources:** decision-log D-03c
- **Origin:** decision
- **Status:** approved
- **Verification:** Reviewer identity differs from author identity.
- **Enforceability:** E-DET
- **Checks:** CHK-VERIFIER-INDEPENDENT

### GOV-AUTH-012 · MUST

Before implementation tasks are approved for a new system, a new module, or a change that needs an ADR (ARC-ADR-001) or a named approval under GOV-AUTH-008, the project has a design set approved by a named human: the requirements (K020), the design record (K083: domain model, data model, API contract, interface specification, with its cross-check ARC-DES-011), the threat model with its security requirements (SEC-TM-001, SEC-TM-010) and the ADRs the design needs. The approval record (K088) lists the design set as `DESIGN-` entries in its `scope`, and each implementation task cites it in `design_approval_id` (K091). A smaller change records its design in the task itself (`proposed_solution`).

- **Concepts:** C025
- **Sources:** D05§15; owner's proposal "Global Software Engineering Lifecycle" (2026-11-18, Gate 1); discovery/design-first-lifecycle-pack.md P1; decision-log D-64
- **Origin:** decision
- **Status:** approved
- **Verification:** For each task in scope of Gate 1, an active approval with a `DESIGN-` scope entry is cited in `design_approval_id`; the approved design record exists in `docs/design/`.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-APPROVAL-REF
- **Note:** CHK-APPROVAL-REF checks cited design approvals only; it cannot tell which tasks need Gate 1. That judgement stays with the approver.

### GOV-AUTH-013 · MUST

When a project already owns an approval register (GOV-SSOT-002), that register stays the owner. An entry in it counts as the approval object (K088) when it names the approver, the task IDs or the change, the grant time and an expiry. The harness writes a K088 record that cites the entry in `conditions`. A pull-request body or a chat message alone is not an approval register.

- **Concepts:** C025
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** The K088 record cites a project register entry that names approver, scope, grant time and expiry.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-APPROVAL-REF
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G1a; harness notes of 2026-12-02 and 2026-12-04). `approval.schema.json` has no `owner_ref` field; the owner chose not to add one, so the citation goes in `conditions`.

### GOV-AUTH-014 · MUST

When the approver grants an approval in a session, in words that name the tasks or the change, the agent may transcribe it into an approval record. The record names the human as `approver`, and its `conditions` state that it was transcribed, by which session, and quote the approving words. Only the approver sets `expires_at`; when they gave none, the agent asks and records nothing until they answer. The approver may answer "single use": the record then sets `expires_at` to the end of that local day, its `conditions` say "single use", and the task or run record that executes the named operation cites the approval as consumed; a consumed approval is not reused. A request to do work is not by itself an approval: the agent first states the exact change (AI-LLMSEC-010) and records the approval only after the approver confirms it. `granted_at` is the time of the approving message, or the system clock when the record is written if the message time is not available, and the record says which. Times are never estimated or reconstructed later.

- **Concepts:** C025
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Transcribed records carry the transcription statement, the quoted words and the source of `granted_at`.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G1b and G1c; harness notes of 2026-12-02, 2026-12-03 and 2026-12-09). "Single use" sentence added by D-77 (G4c, harness notes of 2026-12-18); approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").

### GOV-AUTH-015 · SHOULD

Rules, gates, guards and agent instruction files name roles and the procedure or rule ID that applies (for example "owner approval per the approval register"), not individual people. A project keeps one roles file that maps roles to people. Named people appear only in dated records: approvals, waivers and decision records.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Review of instruction files and gate definitions.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G2; harness notes of 2026-11-24 and 2026-11-25).
