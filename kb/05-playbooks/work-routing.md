---
id: K084
title: Work Routing
layer: playbook
domains: [GOV, AI-ORCH]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 10.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010, K011, K012, K013, K014, K088, K090, K091, K093]
related: [K000, K056, K115, K027, K053, K070, K071, K072, K073, K074, K075, K076, K077, K078, K079, K080, K082, K083, K085, K119]
sources: [discovery/workflow-routing-p0-pack.md, discovery/knowledge-architecture.md §6, decision-log D-109, decision-log D-110, decision-log D-114, decision-log D-116, decision-log D-117, decision-log D-118, decision-log D-122, decision-log D-124, decision-log D-127, decision-log D-134, decision-log D-NEXT]
supersedes: []
---

# Work Routing

## Purpose

Turn a request into the right work: how much process it needs (one **track**) and which knowledge it needs (its **facets**). This playbook chooses and orders the other playbooks. It repeats none of their steps, and it adds no stage to GOV-AUTH-010.

## When to use

First, for every request, before any other playbook. Again whenever the work reveals something the route did not cover. It also holds the short procedure for small changes (LIGHT).

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `request` | yes | What the user asked for, in their words |

## Required context

Load these KB documents, plus their `depends_on` closure: K010, K011, K012, K013, K014.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The route names a playbook | That playbook, with its closure |
| The route names a facet | The documents the Facets table lists for it, without their closures |
| LIGHT, and the edit changes an application | K058, and the section "Area states" of K100 |

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| AI-ORCH-011 | route before acting |
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-008 | reuse existing |
| GOV-PRIN-014 | respect the scope |
| GOV-PRIN-015 | ask only what's needed |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-004 | approval before implementation |
| GOV-AUTH-010 | staged authority |
| GOV-AUTH-011 | author is not the reviewer |
| GOV-AUTH-012 | design approval (Gate 1) |
| UX-UI-010 | substantial interface work and its specification |
| AI-VERIFY-001 | independent verification |
| QA-STRAT-007 | regression test for a defect |
| GOV-DOD-002 | Definition of Done in the task |
| GOV-DOD-008 | "partly enforced" and missing proofs |
| GOV-PRIN-020 | report limitations |
| AI-CONDUCT-003 | implementation report |
| GOV-AUTH-014 | approvals given in a session |
| GOV-TRC-003 | task traceability |
| GOV-DOD-007 | results that must pass when an application changes |
| GOV-DOD-009 | report of applicable rules attached to an application change |
| GOV-VOC-005 | work status lifecycle |
| OBS-IR-003 | incidents keep the approval gates |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, to choose the route
- Writing the records in the Outputs table, before the approval where the track needs them (GOV-AUTH-001)
- LIGHT only: the edit the approval names

## Prohibited actions

- Changing files before the track's approval exists (GOV-AUTH-004)
- Choosing a lighter track to avoid an approval, a design or a review
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

1. **Restate** the outcome the user wants in one sentence. Inspect the project before asking. Ask only when two readings lead to different tracks.
2. **Choose the track**: the first row of the Tracks table that fits, read from top to bottom. When unsure between two, take the one with more process. Do not choose STANDARD with a plan to upgrade it later: if you expect a design trigger, choose DESIGN_FIRST now, and step down only when discovery shows that none is needed. A fix that restores intended behaviour without needing a design trigger is STANDARD.
3. **Name the facets.** Use what inspection shows, not only the words of the request.
4. **Check the profiles.** Compare the technologies of the work with the `stack` row of the Facets table, as soon as inspection shows them. When one has no profile, stop before any design, plan or file change, and ask the owner to choose:
   - write the profile first, as a separate request; or
   - continue with the general rules only. The status is then "partly enforced" (GOV-DOD-008).

   "Technologies without a profile" below says what counts and when an earlier answer is reused.
5. **State the route** in one line: track, facets, playbooks, and the approval ID or "read-only". An ANSWER needs no route line.
6. **Follow the track's stages in order**, without asking for permission between read-only stages. Stop for a human only at step 4 and at the gates in the Tracks table.
7. **Route again** when a new facet, file, technology or requirement appears. Stop changing files until the new route has its approvals.

A request with several outcomes gets one route per outcome when they can land separately, and otherwise the route with the most process.

### Tracks

| Track | Choose it when | Stages, in order | Human gates |
|---|---|---|---|
| INCIDENT | Production is failing now | Gather evidence read-only, then follow the project's incident procedure and K027. Route the permanent fix as its own request | Each production action (OBS-IR-003) |
| ANSWER | A question; nothing is produced or changed | Inspect, answer with evidence | None |
| ASSESS | An audit, investigation or research; or a goal too vague to build, such as "make it faster" | K070, then the playbook from the ASSESS table. Tasks it proposes are routed as new requests | None, except dynamic tests (GOV-AUTH-003) and the deployment that stage 8 of K119 asks for (GOV-AUTH-006) |
| DESIGN_FIRST | GOV-AUTH-012 or UX-UI-010 requires a design approval, or the request probably needs something that does, for example a new or changed table, API contract, role, permission or business rule, new infrastructure, a new module, or a new or redesigned screen | K070 → K083 → Gate 1 → K077 → approval → K082 | Design set; tasks; acceptance |
| LIGHT | Every LIGHT condition below holds | The LIGHT procedure below | The exact edit; acceptance |
| STANDARD | Anything else that changes tracked files | K070 (`targeted`) → record the request and write its task (below) → approval → K082 | Criteria and task together; acceptance |

**New product.** When the product does not exist yet and the user brings ideas or documents for it, the track is DESIGN_FIRST and K119 runs it: K119 places K070, K083, K080, K076, K077, K082 and K071 in order and adds the stages before design and after the build.

An existing project adopting the harness starts with K080. K077 is skipped when the work is a single task; the approval request then carries that task (K091). On every track, whoever writes a task that touches an interface sets `interface_change`; a SUBSTANTIAL one also cites `design_approval_id`.

**Interface work.** UX-UI-010 defines substantial interface work, which is DESIGN_FIRST even when no data, contract or permission changes; K083 then follows its interface path. When the interface already exists, K079 runs before K083, limited to the screens in question, unless a current audit covers them. K083 takes over what K079 found instead of repeating it, and K079 then asks for no implementation approval: that request comes from K083. Every other interface change is STANDARD, or LIGHT for static text.

**STANDARD: the record before the approval.** Unless one already exists, record a defect as a finding (K090), and new or changed behaviour as a requirement with its source (K093, REQ-ENG-005). For a refactor or removal, record a finding that states the reason. Then write the task (K091) with its acceptance criteria (K021), `depends_on` and, where the `ui` facet applies, `interface_change` (NONE for static text; when SMALL, `proposed_solution` holds the text mock-up of UX-UI-010), linked as GOV-TRC-003 requires, and ask for the approval of both. The approval is recorded under GOV-AUTH-014. For a defect, `tests` names the regression test and says that it is run first, against the unfixed code, to see it fail (QA-STRAT-007; K082 Red step).

### ASSESS: which playbook

Limit the playbook to the subject the user asked about (GOV-PRIN-014). Where it says to cover every category or area, cover those that concern the subject. List the others as not assessed, never as NOT_APPLICABLE: OUT_OF_SCOPE, or NOT_ASSESSED in a coverage table (K013), and state the scope beside any coverage figure. This satisfies a completion criterion that asks for every category. Report a serious problem noticed outside the subject, without pursuing it. Cover everything only when the user asks for the whole.

| Request | Playbook |
|---|---|
| An audit or review of a codebase that names no single subject, whatever words the user uses and even when an installed skill offers one | K071, which runs the specialist audits itself |
| Security posture, or whether controls exist and work | K072 |
| Security tested case by case, with coverage | K073 |
| Code that looks dead or unwired | K074 |
| A review or audit someone else wrote | K075 |
| A test plan from existing requirements | K076 |
| Architecture, provider or cost overview | K078 |
| A confusing, inconsistent or unattractive interface | K079. If the user wants it changed and not only reviewed, state both routes: ASSESS now, then DESIGN_FIRST or STANDARD for the proposals they pick |
| Which external standards apply; or compliance with an ISO or NIST standard, or with several standards, with or without laws. OWASP alone stays with K072 | K085 |
| Legal, privacy or compliance review | K071, limited with `focus_areas` to area K; for a privacy review, also area B, limited to personal data |
| Slow or heavy behaviour | K071 area E only, with the `performance` facet. Measure before proposing a change |
| An audit of one subject with no row here (code quality, data, functionality or business logic, tests, delivery, frontend, documentation) | K071, limited with `focus_areas` |
| A change to review, such as a diff or pull request | K024, in a session that did not write it (CQ-REVIEW-007). K070 is not needed |
| Technical research or a choice between options | K070 (`targeted`), then an ADR with status Proposed (K023, K098) |
| Whether built work is ready to release, or a request to release or deploy it | K119 with `start_at` 8. The deployment itself needs its own authorization (GOV-AUTH-006) |
| Any other investigation | K070 (`targeted`); record what it shows as findings (K090) |

### Facets

Load only the rows that apply. Several usually do. A facet applies when the change affects its subject, not because of where the file sits: correcting a word on the sign-in page is `ui`, not `auth`.

| Facet | It applies when the work touches | Documents |
|---|---|---|
| `ui` | Screens, components, styles or interface text | K043, K044, K059; also K112 when a layout or component is chosen |
| `api` | Endpoints, contracts or untrusted input | K040, K035; also K059 for dates and times |
| `data` | Tables, migrations, queries or access policies | K041, K034; also K059 for dates and times |
| `auth` | Sign-in, sessions, roles or permissions | K032, K033, K034 |
| `personal-data` | Personal or sensitive data, including uploaded files | K050, K036, K056; also K115 for Colombia |
| `legal` | Published legal texts, consent, sales or subscriptions, promotional messages, trackers, ownership of code or assets, or a new country | K056, K050; also K115 for Colombia |
| `integration` | A third-party service or webhook | K038, K049, K052 |
| `backend` | Jobs, queues, server functions or money | K055, K038; also K059 for dates, times and text sent to people |
| `performance` | Speed, load or capacity as a goal | K046 |
| `ai` | A model or agent feature; or agent instructions, skills or tool permissions | K054 |
| `delivery` | CI, hosting, deployment or monitoring | K048, K049, K026, K047 |
| `dependency` | A new, upgraded or removed package | K037, K087 |
| `stack` | A technology that has a profile | The matching one: K060 Supabase/PostgreSQL, K062 GitHub Actions, K063 PHP/Composer, K064 Vercel, K065 Next.js, K066 browser JavaScript without a framework or build step, K113 Claude Code |

### Technologies without a profile

Used by step 4 of the procedure. A technology counts when the work adds it, or writes code or configuration for it, **and** it is one of these:

- a language that the application's own code is written in;
- a framework or platform that the application is built on or runs on, including mobile and desktop platforms;
- a database, or a service for files, queues or caching;
- a sign-in provider;
- a hosting, cloud, container or CI platform.

These do not count:

- a library, package or command-line tool used inside a technology. The `dependency` facet covers it;
- an outside service that the application only calls. The `integration` facet covers it;
- a file format or markup language, such as JSON, Markdown or CSS;
- a language that an existing profile already covers, such as TypeScript in a Next.js project.

When it is unclear whether something counts, it counts.

**The answer.** Record it in the project's decision index (see Outputs), with the technology, the choice and the date. It holds for that technology in that project until the owner changes it. Do not ask again for each task. Until the profile exists, every report names the technology and says "partly enforced".

**Tracks.** DESIGN_FIRST and STANDARD stop as step 4 says. LIGHT puts the question in its one approval request. INCIDENT, ASSESS and ANSWER do not stop, because they build nothing: name the technology in the report or the answer (GOV-PRIN-020).

### LIGHT

**Conditions.** All must hold:

- the task type is DOCS or CHORE, and behaviour does not change;
- the exact edit can be stated before it is made;
- reverting the commit undoes it completely;
- no facet applies, except `ui` for static text and the `stack` the file is written in;
- no action that needs a named approval is involved (GOV-AUTH-005 to GOV-AUTH-008).

**Procedure.** It replaces K070 and K082 for this track:

1. **Find** every place the edit applies to.
2. **Ask once.** Show the exact edit and the files, and ask the approver to confirm it with an expiry or as "single use" (GOV-AUTH-014).
3. **Record** the approval (K088) and one task (K091), linked as GOV-TRC-003 requires, with `author`, `acceptance_criteria`, `affected_files`, `depends_on` (empty if none), `tests` (the checks that cover the change) and, where the `ui` facet applies, `interface_change` NONE.
4. **Edit**, run the project's checks that cover the changed files, store their output as `evidence`, list the results of the marked rules (GOV-DOD-007), attach the report of applicable rules when the edit changes an application (GOV-DOD-009), fill the `dod` checklist as far as the author can (GOV-DOD-002), and set IN_REVIEW.
5. **Show the diff** and the check results, and stop. The approver is both reviewer and verifier (GOV-AUTH-011, AI-VERIFY-001): they compare the diff and the results with the edit they approved, and answer. The agent never decides this itself. After a clear yes, record what the approver decided: `reviewer`, `review_outcome`, `verification_outcome`, `evidence_level`, `accepted_by` and the `dod` items for review and verification (U3, U4), moving the task through the GOV-VOC-005 states to DONE. Otherwise it returns to IN_PROGRESS with the reason.

**Marked rules in LIGHT.** They apply when the edit changes an application. Automatic proofs run as usual. The approver's answer to the diff also answers the marked rules that need a review, and confirms the list of rules left out. In a connected project, the same answer also covers the other decided parts that need a review, the deviations and the findings of checks that only report. Each is shown by its ID before the approver answers. Listed parts that were not shown stay NOT_RUN. A marked rule that only a test can show is NOT_APPLICABLE, because behaviour does not change.

**Report of applicable rules in LIGHT.** The approver, or a read-only session that is not the author's, runs it again and compares the two before the approver answers. The approver's answer also confirms the answers to the open points (GOV-DOD-009).

If a condition stops holding, or an edit can affect what such a test would show, route again as STANDARD.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Route line | One line | the agent's first reply |
| Owner's answer about a technology without a profile | Technology, choice and date | the project's decision index, by default in `docs/registers/` |
| Approval (LIGHT, STANDARD) | K088 | the project's approval register |
| Task (LIGHT, STANDARD) | K091 | `docs/registers/tasks` |
| Requirement (STANDARD) | K093 | `docs/qa/requirements-traceability.md` |
| Finding (STANDARD, ASSESS) | K090 | `docs/registers/findings` |
| Review record (ASSESS, change review) | CQ-REVIEW-006 outcome and comments | where the project keeps its reviews; otherwise `docs/reviews/` |
| Proposed ADR (ASSESS research) | K098 | `docs/architecture/decisions/` |

## Completion criteria

- [ ] One track is chosen, and every facet named has evidence
- [ ] Before design or building, each technology without a profile has the owner's recorded answer
- [ ] The route line is stated, except for ANSWER
- [ ] Every stage of the track ran, or its skip is recorded with the reason
- [ ] The result was checked against the user's request, not only against the task

## Final report

The last playbook of the track produces the report. For LIGHT it is a K099 T3 report kept short: the diff, the checks run and their results, the approval ID and anything not verified, with "none" for the sections that have nothing (AI-CONDUCT-003).

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-work-routing",
  "name": "Work Routing",
  "purpose": "Turn a request into the right work: how much process it needs (one track) and which knowledge it needs (its facets). It chooses and orders the other playbooks.",
  "when_to_use": "First, for every request, before any other playbook. Again whenever the work reveals something the route did not cover. It also holds the short procedure for small changes (LIGHT).",
  "modes": [
    "greenfield",
    "brownfield-feature",
    "brownfield-audit"
  ],
  "required_context": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K014"
  ],
  "inspection_procedure": [
    "The request and the project's own instructions",
    "Open tasks and approvals",
    "The files the request would touch"
  ],
  "required_evidence": [
    "The file or fact behind each facet"
  ],
  "applicable_standards": [
    "AI-ORCH-011",
    "GOV-PRIN-001",
    "GOV-PRIN-008",
    "GOV-PRIN-014",
    "QA-STRAT-007",
    "GOV-PRIN-015",
    "GOV-AUTH-001",
    "GOV-AUTH-004",
    "GOV-AUTH-010",
    "GOV-AUTH-011",
    "GOV-AUTH-012",
    "UX-UI-010",
    "AI-VERIFY-001",
    "GOV-DOD-002",
    "GOV-DOD-008",
    "GOV-PRIN-020",
    "AI-CONDUCT-003",
    "GOV-AUTH-014",
    "GOV-TRC-003",
    "GOV-DOD-007",
    "GOV-DOD-009",
    "GOV-VOC-005",
    "OBS-IR-003"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, to choose the route",
    "Writing the records in the Outputs table, before the approval where the track needs them (GOV-AUTH-001)",
    "LIGHT only: the edit the approval names"
  ],
  "prohibited_actions": [
    "Changing files before the track's approval exists (GOV-AUTH-004)",
    "Choosing a lighter track to avoid an approval, a design or a review",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"
  ],
  "execution_steps": [
    "Restate the outcome",
    "Choose the track",
    "Name the facets",
    "Check the profiles",
    "State the route",
    "Follow the stages in order",
    "Route again on change"
  ],
  "validation_requirements": [
    "One track is chosen, and every facet named has evidence",
    "Before design or building, each technology without a profile has the owner's recorded answer",
    "The route line is stated, except for ANSWER",
    "Every stage of the track ran, or its skip is recorded with the reason",
    "The result was checked against the user's request, not only against the task"
  ],
  "expected_report_format": "The report of the track's last playbook; for LIGHT, a short K099 T3",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "request",
      "description": "What the user asked for, in their words",
      "required": true
    }
  ],
  "outputs": [
    "approval.schema.json",
    "task.schema.json",
    "requirement.schema.json",
    "finding.schema.json"
  ],
  "depends_on": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K014",
    "K088",
    "K090",
    "K091",
    "K093"
  ]
}
```
