---
id: K075
title: Review Validation
layer: playbook
domains: [GOV, AI-VERIFY]
scope: universal
modes: [brownfield-audit]
status: approved
version: 2.0.1
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K070, K025, K012, K013, K016, K090, K091, K094]
related: [K071, K072, K073]
sources: [D04, decision-log D-81, decision-log D-102 D-NEXT]
supersedes: []
---

# Review Validation

## Purpose

Independently validate an external code review, audit, security assessment or recommendation list against the actual codebase. Find what it missed, determine root causes, and produce an implementation plan. This is analysis and planning only.

## When to use

When a review document arrives from outside the harness or from another agent.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `review_path` | yes | Path to the review document |
| `focus_areas` | no | Areas to investigate; defaults to all relevant code |
| `exclusions` | no | Areas that must not be investigated or modified |
| `constraints` | no | Additional project-specific requirements |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K025, K012, K013, K016.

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
| GOV-PRIN-005 | justified dependencies |
| GOV-PRIN-016 | no stylistic rewrites |
| GOV-PRIN-018 | no exaggerated severity |
| GOV-EVID-009 | trace, not keywords |
| GOV-EVID-018 | candidate outcomes and false-positive evidence |
| AI-VERIFY-002 | eight validation questions |
| AI-VERIFY-003 | status for every finding |
| AI-VERIFY-004 | find missing issues |
| GOV-EVID-015 | never trust reports |
| GOV-PRIN-014 | respect exclusions |
| GOV-TRC-002 | finding disposition |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)
- Add the `review` extension items inline to an existing discovery report that is being reused (step 1)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Any artifact other than the validation report, its registers and the inline discovery additions (in-place updates of the reviewed findings and tasks are part of the registers)

## Procedure

1. **Discovery.** If a discovery report for the same revision already exists, reuse it and re-verify the facts you rely on, even if it was made with another extension: add the `review` extension items inline. Otherwise run K070 with the `review` extension. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001). Assess only the `focus_areas`; list anything that is in neither `focus_areas` nor `exclusions` as not assessed (OUT_OF_SCOPE, with that reason).
2. **Analyse the review document.** Extract every finding with its ID, description, affected components, reported severity, evidence and proposed solution. Group the findings into categories. None of them is a fact yet.
3. **Validate.** Apply AI-VERIFY-002 and AI-VERIFY-003 to each in-scope finding. Inspect execution paths, dependencies, callers, integrations and tests. Where the reviewed finding is already a register record, record the validation in that record's `review_validation` block (status, the eight answers, corrections and `validator`) and update its tasks in place (GOV-PRIN-019); create a new record only for a finding that has none. Where an owner register holds the finding (DOC-ENG-007), leave its text authoritative and add a pointer to the corrections in the sidecar. Re-check control-assessment rows that relate to a finding; list the other rows as not re-validated in the report's limitations. A finding is FALSE_POSITIVE only with the evidence K013 requires for it: the control, its location and its path evidence (GOV-EVID-018), whoever raised the finding (D-102).
4. **Find what is missing.** Apply AI-VERIFY-004. Look for bugs, missing functionality, security and authentication/authorization weaknesses, integration problems, performance, error handling, validation, duplication, dead code, missing tests, and maintainability. Record these as NEW findings.
5. **Root cause and solution.** For each confirmed, partially confirmed or new finding, record: problem, root cause, files, evidence, impact, solution, alternatives, dependencies, risks, tests, and complexity. Prefer solutions consistent with the existing architecture.
6. **Prioritize** P0–P3 (K013). Explain each priority in `priority_rationale` and record the dependencies between tasks.
7. **Roadmap.** Group tasks (K091) into phases by priority, dependencies, implementation order, regression risk, parallelization and testing. Each task must be implementable by another agent without rediscovery.


**Verdicts of the code-level hunt skill (K111, D-81).** Its verdicts are claims, not validation statuses; step 3 assigns the status. Each mode uses its own names; read them as follows (no new K013 values):

| Verdict (mode) | Treated as |
|---|---|
| `confirmed` (unit review, diff review, six-phase) | An external claim; step 3 assigns `validation_status` |
| `confirmed` with `holds_if` (unit review, diff review) | Candidate `PARTIALLY_CONFIRMED`, with the outside fact as `unverifiable_part` |
| `primitive` (unit review) | A finding; step 3 assigns the status, and the record keeps what it would need and would give |
| `unclear` (unit review, diff review), `needs_validation` (six-phase) | Candidate `UNVERIFIABLE`, with the step or fact the tool named |
| `refuted` (unit review, diff review), `not-security` (unit review), `rejected` (six-phase) | Still validated under step 3, never closed on the tool's verdict alone: candidate `FALSE_POSITIVE` or `OUT_OF_SCOPE` after reading the reason the tool cites |

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Validation report and plan | D04 §8 sections (Final report below) + K099 T5 | `docs/reviews/code-review-validation-and-implementation-plan.md`; a second run on the same branch writes `docs/reviews/code-review-validation-<YYYY-MM-DD>-<subject>.md` |
| Findings | K090 with `review_validation` extension | `docs/registers/findings` |
| Trace links | K094 | rows of the T5 matrix in the validation report |
| Tasks | K091 | `docs/registers/tasks` |

## Completion criteria

- [ ] Every in-scope original finding assessed
- [ ] Every classification has evidence
- [ ] False positives and existing fixes documented
- [ ] Additional issues investigated
- [ ] Root causes and solutions clearly explained
- [ ] Dependencies and priorities established
- [ ] Every actionable finding has a task with tests and acceptance criteria
- [ ] Traceability matrix complete
- [ ] Report complete and internally consistent
- [ ] No source code or configuration modified

## Final report

Report sections, following D04 §8:
1. Executive summary
2. Architecture and relevant components
3. Scope and exclusions
4. Original review analysis
5. Finding-by-finding validation
6. False positives and already-fixed issues
7. New findings
8. Root-cause analysis
9. Recommended solutions
10. Prioritized roadmap
11. Dependencies and order
12. Testing strategy and acceptance criteria
13. Risks and regression
14. Unverifiable findings and open questions
15. Final recommendations

Add the **T5** traceability matrix.

**The report must answer:**
- What is actually wrong?
- What did the review miss?
- Which recommendations are incorrect or unnecessary?
- What should be improved?
- How is each issue fixed?
- In what order?
- How is each fix verified?

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-review-validation",
  "name": "Review Validation",
  "purpose": "Independently validate an external code review, audit, security assessment or recommendation list against the actual codebase. Find what it missed, determine root causes, and produce an implementation plan. This is analysis and planning only.",
  "when_to_use": "When a review document arrives from outside the harness or from another agent.",
  "modes": [
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K025",
    "K012",
    "K013",
    "K016"
  ],
  "inspection_procedure": [
    "Review document",
    "Code paths per finding",
    "Independent review of focus areas"
  ],
  "required_evidence": [
    "file:line per validation",
    "reproduction or test reference"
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
    "GOV-PRIN-005",
    "GOV-PRIN-016",
    "GOV-PRIN-018",
    "GOV-EVID-009",
    "GOV-EVID-018",
    "AI-VERIFY-002",
    "AI-VERIFY-003",
    "AI-VERIFY-004",
    "GOV-EVID-015",
    "GOV-PRIN-014",
    "GOV-TRC-002"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)",
    "Add the `review` extension items inline to an existing discovery report that is being reused (step 1)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Any artifact other than the validation report, its registers and the inline discovery additions (in-place updates of the reviewed findings and tasks are part of the registers)"
  ],
  "execution_steps": [
    "Discovery",
    "Review analysis",
    "Validation",
    "Missing issues",
    "Root cause",
    "Prioritization",
    "Roadmap"
  ],
  "validation_requirements": [
    "Every in-scope original finding assessed",
    "Every classification has evidence",
    "False positives and existing fixes documented",
    "Additional issues investigated",
    "Root causes and solutions clearly explained",
    "Dependencies and priorities established",
    "Every actionable finding has a task with tests and acceptance criteria",
    "Traceability matrix complete",
    "Report complete and internally consistent",
    "No source code or configuration modified"
  ],
  "expected_report_format": "D04 §8 15 sections + T5",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "review_path",
      "description": "Path to the review document",
      "required": true
    },
    {
      "name": "focus_areas",
      "description": "Areas to investigate; defaults to all relevant code",
      "required": false
    },
    {
      "name": "exclusions",
      "description": "Areas that must not be investigated or modified",
      "required": false
    },
    {
      "name": "constraints",
      "description": "Additional project-specific requirements",
      "required": false
    }
  ],
  "outputs": [
    "finding.schema.json",
    "task.schema.json"
  ],
  "depends_on": [
    "K070",
    "K025",
    "K012",
    "K013",
    "K016",
    "K090",
    "K091",
    "K094"
  ]
}
```
