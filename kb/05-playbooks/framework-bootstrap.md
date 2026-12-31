---
id: K080
title: Engineering Framework Bootstrap
layer: playbook
domains: [GOV, AI, CICD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 8.0.0
owner: kb-maintainer
last_reviewed: 2026-12-31
depends_on: [K070, K010, K011, K012, K013, K015, K016, K017, K022, K045, K048, K053, K061, K062, K071, K072, K073, K079, K078, K110, K111]
related: [K077, K100]
sources: [D05, D06, D10, duplicate-analysis DUP-01, decision-log D-06 D-12 D-18 D-20, decision-log D-107, decision-log D-108, decision-log D-118, decision-log D-127, decision-log D-134, decision-log D-139, decision-log D-NEXT]
supersedes: []
---

# Engineering Framework Bootstrap

## Purpose

Plan the adoption of this knowledge base as a project's engineering framework, adapted to its actual stack. That means: assess the project, decide which standards and profiles apply, and produce an approved plan (K091 tasks) to generate the agent instruction files, set up local and CI checks, set up tracking, and roll out enforcement progressively, all without breaking existing functionality. This playbook ends at Stage C (D-20); the harness implementation stage executes the approved tasks.

## When to use

When adopting the harness in a project for the first time, or when re-baselining. For existing applications, refactor progressively; for new applications, establish standards before implementation (D10 §16). Greenfield mode is runnable since 2026-11-17, when the greenfield gap documents (K020, K021, K023, K039, K040) were approved (D-12, D-34, D-36).

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `agent_tools` | no | Defaults to AGENTS.md + CLAUDE.md (D-06) |
| `starter` | no | A vetted starter from K111's starter manifest, at its vetted commit. Default: none (D-65) |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K010, K011, K012, K013, K015, K016, K017, K022, K045, K048, K053, K061, K062, K071, K072, K073, K078, K079, K110, K111.

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-002 | never invent |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-002 | forbidden in read-only |
| GOV-EVID-001 | evidence for every claim |
| GOV-EVID-002 | facts vs assumptions |
| GOV-PRIN-017 | no secrets in outputs |
| GOV-PRIN-020 | report limitations |
| GOV-PRIN-003 | preserve functionality |
| GOV-AUTH-006 | no production changes |
| GOV-AUTH-007 | no destructive operations |
| GOV-AUTH-008 | schema/contract changes approved |
| GOV-AUTH-011 | reviewer is not author |
| GOV-EVID-006 | no claim without execution |
| GOV-EVID-014 | progress vs verification |
| QA-STRAT-007 | regression test per fix |
| GOV-TRC-006 | feature traceability |
| GOV-AUTH-004 | approval before implementation |
| GOV-AUTH-010 | staged authority |
| GOV-PRIN-004 | small verified batches |
| GOV-PRIN-005 | justified dependencies |
| GOV-PRIN-006 | free tools default |
| GOV-PRIN-007 | adapt to stack |
| GOV-PRIN-010 | never hide failures |
| GOV-EXC-001 | waivers |
| GOV-SSOT-001 | one owner per type |
| GOV-SSOT-002 | existing owners stay |

## Allowed actions

- Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)
- Running K071 (with the sub-assessments it runs itself) and K078 as sub-assessments

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Executing stages D–H: they run in the harness implementation stage under an approval (D-20)
- Rewriting the application, or refactoring before a test baseline exists
- Duplicating standards that the project already owns (GOV-SSOT-002)
- Deploying anything
- Introducing paid services without explicit acceptance (GOV-PRIN-006)

## Procedure

Stages follow D05 §15 and GOV-AUTH-010:

| Stage | Name | Work |
|---|---|---|
| A | Discovery | K070 with the `framework` extension. Record the existing standards, tools and conventions. Look for the conventions that the code already follows, for each topic of K031, with evidence. |
| A2 | Assessment | For an existing application, run K071 (it runs K072, K074 and, where there is an interface, K079 itself; use `audit_depth: deep`, which adds K073, where test-level security assurance is needed) and K078 (existing architecture). In greenfield mode there is no code to audit: skip both and record why. The rules of K045 and the traceability model (K016) shape the testing baseline. |
| B | Design | In greenfield mode, start after K083 step 2 has proposed the architecture (K119 stage 3), and take the stack from it. Map the KB to the project. For each standard (every document in `kb/03-standards/`), mark it MANDATORY, RECOMMENDED, OPTIONAL or NOT_APPLICABLE (K013 `applicability`). Select profiles (K062 if GitHub Actions; others as written). Select tools from K111 (the free default, D-15). Propose the output layout (D-08), respecting existing owners. Draft the conventions record (CQ-CONV-001) as part of the approval request, not as a separate file. |
| C | Approval request | Present items **A–L** (below). Write K091 tasks for every stage D–H action, and request an approval scoped to those task IDs (K088). **This playbook ends here (D-20).** |
| D | Foundation *(implementation stage, after approval)* | Generate `AGENTS.md` and the `CLAUDE.md` adapter (D-06) with `kb/tools/gen_adapters.py`, which takes its rules from K010, K011, K053 and K054. Create the registers (K017). Record the standards-adoption decisions. Add the approved conventions record. |
| E | Automation *(implementation stage)* | Add local scripts and CI workflows that run the same checks (K048, K062), in **report-only** mode first. Where the project keeps JSON registers, CI also runs `check_outputs.py` from a pinned KB commit. For each check, the check list (CICD-PIPE-006) records where it runs, its mode and how it can be bypassed. |
| F | Verification *(implementation stage)* | Run the checks and report the actual results (K099 T3). |
| G | Enforcement *(implementation stage)* | Switch checks to blocking one at a time, using the baseline-diff gate (CICD-GHA-008). Existing violations are baselined; any suppression must carry a waiver ID (GOV-EXC-002). `check_outputs.py` blocks through `--strict`. |
| H | Continuous improvement *(implementation stage)* | Keep standards, findings, tests, debt and waivers under review. |

**Connect** (only with the owner's approval), in this order. Until the baseline file of step 4 is on the main branch, the project is not connected, so GOV-DOD-008 decides about the merges of steps 1 to 4.

1. Merge the conventions record (CQ-CONV-001), the project's workflow for the harness and the check plan that the owner approved (GOV-DOD-011), together with the record of that approval. An application without tests gets its check plan with its first tests. For a new application, GOV-EXC-008 allows this before the baseline. The workflow runs every built check that the rule map links to a rule of GOV-DOD-007 and that applies to the project, or the owner has accepted in a record how that part is answered instead.
2. Let the workflow run on the main branch. Go on only when none of its jobs was skipped or cancelled, each ran to its end, and `rule_verdict.py` has read the run folder.
3. Assess the main branch, propose the first baseline (GOV-EXC-008), and have the owner approve it and the connection with its date. Breaches that may never be in a baseline are fixed first.
4. Merge the baseline file with the connection date and the entries. The project is now connected.
5. Take the first project status from a finished run of the workflow on the main branch: on the commit of step 4, or on a later one when that run could not finish or the baseline has changed since. Store its output unchanged, and name it in the baseline file, in a second change. A reviewer who is not the author compares it with the output of that run. Until this change is merged, only the work that "Before other work" in GOV-EXC-008 names may be merged.

**Starter (D-65).** When the `starter` parameter names a starter, each stage uses it as follows:

| Stage | Use of the starter |
|---|---|
| B | For a greenfield project on the starter's stack, select the starter at its vetted commit (K111, starter manifest). For a brownfield project it is a reference only, never copied over existing owners (GOV-SSOT-002) |
| C | Item K lists the starter's files and the overlays chosen. Item J states the opt-in cloud tools with their verified prices (K111) |
| D | Create the repository from the starter. Generate `AGENTS.md` and `CLAUDE.md`, replace the CODEOWNERS placeholders, set the Node version, and write the hosting and database settings records the profiles require (K064, K060) |
| E | The workflows already exist; set each check's mode as the starter's tool matrix records |
| F | Run every workflow once and record the results (K099 T3) |

**Assessment presentation, items A–L** (D10 §18, D06 §15):

| Item | Content |
|---|---|
| A | What exists |
| B | What works and has been verified |
| C | What is missing |
| D | What needs improvement |
| E | Critical risks |
| F | Recommended architecture |
| G | Recommended tools |
| H | Prioritized roadmap |
| I | Complexity and dependencies |
| J | Expected costs |
| K | Exact files proposed for creation or modification. Include the drafted conventions record; the owner approves it with the request. |
| L | Available infrastructure and tool compatibility, and the proposed framework structure |

**Roadmap ordering.** Order by dependency (D-18), with the tie-break: security P0 → test baseline → CI gates → the rest. Keep infrastructure setup separate from application refactoring (D05 §14). Identify parallel workstreams without conflicting file scopes (see K077 step 6). D10's 12-phase list is an **INFO** example:

1. discovery
2. critical security and operations
3. standards
4. code-quality automation
5. testing
6. CI/CD
7. architecture
8. DB/performance
9. UX
10. AI skills
11. monitoring
12. continuous improvement

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Discovery report | K099 T1 | `docs/engineering/discovery-report.md` |
| Standards adoption record | Table: standard × applicability × rationale | `docs/engineering/standards-adoption.md` |
| Planned for the implementation stage (tasks only) | K091 | `AGENTS.md`, `CLAUDE.md`, registers (K017), local checks + CI workflows, implementation report (T3) |
| Assessment reports | K071 / K072 / K073 / K074 / K078 / K079 outputs, including K095 control assessments | their declared locations |
| Approval request | K091 tasks + K088 request | `docs/engineering/implementation-plan.md` |

## Completion criteria

- [ ] Every created or modified file has a stated purpose
- [ ] Every automated check has an exact command
- [ ] Completed work is separated from proposed work
- [ ] No success is claimed without verification
- [ ] Cost analysis distinguishes free tools, usage limits and paid services

## Final report

At Stage C, present the A–L assessment with the task list. The implementation stage later reports with **T3**, including a K095 control table. Together, these cover the union of the deliverables in D05 §16, D06 §15 and D10 §17:
- inventory;
- framework mapping;
- repository structure;
- adopted standards;
- agent files;
- tooling configuration;
- testing framework;
- local scripts;
- CI workflows;
- traceability;
- backlog;
- existing and proposed architecture diagrams (K078);
- UX/UI and design system assessment (K079);
- AI skills architecture (K053, K096);
- security and performance reports (via K072/K073/K071);
- roadmap;
- validation results;
- technical debt register;
- cost analysis;
- success indicators;
- remaining risks.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-framework-bootstrap",
  "name": "Engineering Framework Bootstrap",
  "purpose": "Plan the adoption of this knowledge base as a project's engineering framework, adapted to its actual stack. That means: assess the project, decide which standards and profiles apply, and produce an approved plan (K091 tasks) to generate the agent instruction files, set up local and CI checks, set up tracking, and roll out enforcement progressively, all without breaking existing functionality. This playbook ends at Stage C (D-20); the harness implementation stage executes the approved tasks.",
  "when_to_use": "When adopting the harness in a project for the first time, or when re-baselining. For existing applications, refactor progressively; for new applications, establish standards before implementation (D10 §16). Greenfield mode is runnable since 2026-11-17, when the greenfield gap documents (K020, K021, K023, K039, K040) were approved (D-12, D-34, D-36).",
  "modes": [
    "greenfield",
    "brownfield-feature",
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K010",
    "K011",
    "K012",
    "K013",
    "K015",
    "K016",
    "K017",
    "K022",
    "K045",
    "K048",
    "K053",
    "K061",
    "K062",
    "K071",
    "K072",
    "K073",
    "K078",
    "K079",
    "K110",
    "K111"
  ],
  "inspection_procedure": [
    "K070 framework extension",
    "Existing standards and tools"
  ],
  "required_evidence": [
    "file per adoption decision",
    "check command outputs"
  ],
  "applicable_standards": [
    "GOV-PRIN-001",
    "GOV-PRIN-002",
    "GOV-AUTH-001",
    "GOV-AUTH-002",
    "GOV-EVID-001",
    "GOV-EVID-002",
    "GOV-PRIN-017",
    "GOV-PRIN-020",
    "GOV-PRIN-003",
    "GOV-AUTH-006",
    "GOV-AUTH-007",
    "GOV-AUTH-008",
    "GOV-AUTH-011",
    "GOV-EVID-006",
    "GOV-EVID-014",
    "QA-STRAT-007",
    "GOV-TRC-006",
    "GOV-AUTH-004",
    "GOV-AUTH-010",
    "GOV-PRIN-004",
    "GOV-PRIN-005",
    "GOV-PRIN-006",
    "GOV-PRIN-007",
    "GOV-PRIN-010",
    "GOV-EXC-001",
    "GOV-SSOT-001",
    "GOV-SSOT-002"
  ],
  "allowed_actions": [
    "Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)",
    "Running K071 (with the sub-assessments it runs itself) and K078 as sub-assessments"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Executing stages D–H: they run in the harness implementation stage under an approval (D-20)",
    "Rewriting the application, or refactoring before a test baseline exists",
    "Duplicating standards that the project already owns (GOV-SSOT-002)",
    "Deploying anything",
    "Introducing paid services without explicit acceptance (GOV-PRIN-006)"
  ],
  "execution_steps": [
    "A Discovery",
    "A2 Assessment",
    "B Design",
    "C Tasks and approval request"
  ],
  "validation_requirements": [
    "Every created or modified file has a stated purpose",
    "Every automated check has an exact command",
    "Completed work is separated from proposed work",
    "No success is claimed without verification",
    "Cost analysis distinguishes free tools, usage limits and paid services"
  ],
  "expected_report_format": "A–L presentation + report-templates.md T3 (implementation stage)",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Project root",
      "required": true
    },
    {
      "name": "agent_tools",
      "description": "Defaults to AGENTS.md + CLAUDE.md (D-06)",
      "required": false
    }
  ],
  "outputs": [
    "task.schema.json",
    "approval.schema.json",
    "control-assessment.schema.json",
    "report-templates.md#T1"
  ],
  "depends_on": [
    "K070",
    "K010",
    "K011",
    "K012",
    "K013",
    "K015",
    "K016",
    "K017",
    "K022",
    "K045",
    "K048",
    "K053",
    "K061",
    "K062",
    "K071",
    "K072",
    "K073",
    "K079",
    "K078",
    "K110",
    "K111"
  ]
}
```
