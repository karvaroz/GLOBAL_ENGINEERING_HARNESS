---
id: K099
title: Report Templates
layer: schema
domains: [GOV, DOC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.8.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K012, K013]
related: [K095, K070, K071]
sources: [C056, C075, D06 §3, D06 §14, D12 §6, D03 §10, D03 §11, D04 §8, decision-log D-64, decision-log D-80, decision-log D-89, decision-log D-105, decision-log D-107, decision-log D-114, decision-log D-117, decision-log D-118, decision-log D-122, decision-log D-124, decision-log D-130, decision-log D-NEXT]
supersedes: []
---

# Report Templates

## Purpose

These are the canonical section structures for reports produced by playbooks. They consolidate `discovery/duplicate-analysis.md` SC-07. Every report:
- uses the vocabularies in K013;
- separates facts, assumptions and recommendations (GOV-EVID-002);
- includes a Limitations section (GOV-PRIN-020).

## T1 — Discovery report (from D06 §3, 15 sections, plus 4 added in D-47)

1. Project overview
2. Actual technology stack
3. Architecture and component inventory
4. Database architecture
5. API inventory
6. Authentication and authorization model
7. Security controls already implemented
8. Existing testing infrastructure
9. Deployment and hosting architecture
10. Code-quality baseline
11. Performance considerations
12. Technical debt
13. Missing engineering capabilities
14. Infrastructure limitations
15. Risks and recommendations
16. Other core inventory items (K070 items not covered above: file storage, background jobs, caching, configuration names, logging and monitoring, personal data, state of the legal obligations register)
17. Extension blocks requested (K070)
18. Candidates for other playbooks (K070 step 3: listed, not classified)
19. Limitations and missing access

Every item has evidence or is marked UNKNOWN, with its provenance (K013). Discovery does not classify: severity and confidence belong to the playbooks that assess the candidates (D-47).

## T2 — Audit report (union of D12 §6 and D03 §10)

1. Executive summary
2. Project architecture and technology stack
3. Scope, methodology and exclusions
4. Detailed results: control assessment table (K095)
5. Findings, by domain (K090)
6. Outstanding risks
7. Recommended improvements
8. Prioritized remediation plan (tasks, K091)
9. Testing and verification results, with environment per D-02
10. Automation recommendations: local, IDE, pre-commit and CI; free vs paid (D03 §7, GOV-PRIN-021)
11. Limitations, missing access and dependencies
12. Files reviewed (D12 §8)
13. Candidate log (T11)
14. Coverage table (K071): one row per audit area, with the columns Area, Assessed by (playbook), `coverage_status` (K013), Examined, Not examined and why, Findings (number and IDs), What would complete it. Other audits mark this item NOT_APPLICABLE

## T3 — Implementation report (from D06 §14)

1. Executive summary
2. Files created
3. Files modified
4. Configuration changes
5. Commands executed
6. Tests performed
7. Results and evidence (evidence references), including a control-assessment table (K095) for verified controls (D06 §14), and for an application change a link to the report of applicable rules with the answers to its open points (GOV-DOD-009)
8. Outstanding risks; for an application change, the results file, the ID of every rule that is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE, PROOF_NOT_AVAILABLE or due later, and the number that are NOT_APPLICABLE (GOV-DOD-008); or "none"; in a connected project also DEVIATION_RECORDED, and the outcome of `rule_verdict.py`
9. Remaining tasks
10. Recommended next steps

For a UI task, section 7 also links the captures per size and state, and section 8 lists the deviations from the approved design (UX-UI-016), or "none".

**Verification variant (D-55).** A verifier's report (K082) uses these sections instead of sections 2–7; sections 1 and 8–10 above still apply:

1. Verdict and resulting status (VERIFIED, BLOCKED or IN_PROGRESS), with `review_outcome` and `verification_outcome` (K091)
2. Independence: the verifier's and the authors' identities, and what the verifier worked from (GOV-AUTH-011, AI-VERIFY-001)
3. Implementer claims checked: each claim, held or not held, with its evidence
4. Runs performed (K016 run IDs), including "fails before, passes after"
5. Defects and concerns, each with its severity
6. Records changed, and what would unblock a BLOCKED task
7. For a UI task, the design round (UX-UI-013): the captures first, before and after, per size and state, beside the approved design; then the table with the columns Criterion, Score or NOT_RUN, Threshold, Evidence and Finding; then the round outcome and the advisory points

## T4 — Executive summary block (union of D03 §11, D08 §9, D09 §9, D07 FINAL REPORT)

- Totals by severity
- Confirmed vs likely vs unverified
- Coverage, stated with numerator and denominator (GOV-EVID-011)
- Most important risks or attack paths
- Gaps and missing controls
- Items requiring access or decisions
- Recommended immediate actions

## T5 — Traceability appendix (from D04 §8)

A matrix that maps each original or source item to its validation result and to the corresponding task, or to its disposition (GOV-TRC-002).

## T10 — Cleanup report (AI-ORCH-010, D-80)

`kb/tools/run_cleanup.py reconcile --report` writes this from the run's manifest; a run without the tool writes the same sections by hand.

1. Header: run ID, playbook, task IDs, approval ID, outcome of the run, target branch and deliverable branch
2. Resource table, one row per type (git worktrees, git branches, Docker Compose projects, containers, networks, volumes, images, temporary files, background processes, temporary databases and fixtures), with the columns Created, Removed, Already gone, Kept and Reason (Already gone: no longer there when cleanup ran, so no command was used). A type the run never used is marked NOT_APPLICABLE with the reason (GOV-EVID-008)
3. Removed: each resource, the command used, and the AI-ORCH-009 checks it passed; then the resources already gone
4. Kept on purpose: each deliverable, persistent or evidence resource, and why
5. Could not identify or remove: each resource and the check that failed or could not run
6. Manual steps left for a human, with the exact command where one is safe to give
7. Limitations (GOV-PRIN-020)

## T11 — Candidate log (GOV-EVID-018, D-89)

One row per candidate an agent raised during the assessment, whether from a tool, a code read, a crawl or a request probe. Structural candidates without a shown cost are listed elsewhere (CQ-QUAL-007).

| Column | Content |
|---|---|
| ID | Candidate ID, unique in the report |
| Candidate | What was suspected, and where |
| Raised by | The tool and rule, or the method (code read, crawl, request probe) |
| Outcome | K013 `candidate_outcome` |
| Reference | What the outcome requires (K013): finding ID; control, location and path evidence; scope exclusion or declared focus; or receiving playbook |

Candidates with one root cause, such as repeated alerts of one rule on one code pattern, may share a row that lists their IDs and the shared cause. A candidate never leaves the log without an outcome. A playbook whose own register already lists every candidate with an outcome (K074's master table) uses that register as its candidate log. It states how its values map to `candidate_outcome` and does not write a second list (D-91).

## T12 — Standards and compliance report (K085, D-117)

The report opens with this statement: "This report shows evidence and gaps. It is not a certification or legal advice."

1. Executive summary: the level, who confirmed the owner facts and when, and two separate counts. Catalog entries by decision, with those that apply split into assessed, partly assessed, not assessed at this level and not covered by harness rules. KB rules by verdict, with the total. No overall score
2. Standards that apply, with obligation, edition, catalog status and `verified_on`; stale and unconfirmed entries marked (GOV-COMP-005)
3. Applicability matrix: every K086 record with its decision and reason
4. Results by domain: K095 rows, each with its method, evidence and related entries
5. Critical and high findings
6. Missing documents and evidence
7. Laws, legal texts and privacy: the obligations register, the results of the legal scope (K085 step 6) and the questions for counsel (LEGAL-OBL-002)
8. AI risks, or NOT_APPLICABLE with the search that found no AI feature
9. Remediation: links to the tasks (K091)
10. What a person or a lawyer must decide: the question, who answers it and the evidence they need; organisation-level parts
11. Sources, the candidate log (T11) and limitations, including reports reused and the evidence re-verified

## T13 — Source register (REQ-ENG-011, K119)

1. Documents, one row each: `SRC-` ID; title; class (business, requirements, technical, interface, existing code); location; date received; SHA-256; read how (program, by eye) or UNREAD with the reason; authoritative for which subject, if the owner said so
2. Statements, one row each: ID; place in the document (page, heading, cell or image area); the statement; outcome (K013 `statement_outcome`); reference that the outcome requires
3. Contradictions: the statements involved, the decision, who made it and when
4. Counts: documents read of documents supplied; statements by outcome, with the total (GOV-EVID-011)
5. Limitations

## T14 — Product definition and delivery record (K119)

Lives in the project overview that K077 also uses (PLAN-010); K077 adds to it and does not start another.

1. Product: problem; users and what they do today; outcome that shows success; workflows; business rules; outside systems; limits; what the product will not do. Each line cites its statements or is labelled as a proposal
2. First release: the workflows in it, and why it is the smallest useful set
3. Open questions, with a recommendation and who answers
4. Delivery record, one row per stage: state; outputs with their commit; gate, with the approval ID (for the scope decision, which is not an approval, the owner's words and date); what is open
5. Limitations

## T15 — Release readiness (QA-REL-001, K119)

1. Release: version, commit, environment, tasks included
2. Gates, one row each: gate; result (K013 `verdict`); evidence and where it was obtained; what is missing
3. Coverage chain, one row per statement in the release: statement; requirement; design element; tasks; test cases; runs; state. State how many of how many are complete (GOV-EVID-011). A broken chain is listed as broken, not left out
4. Known limitations and open risks, and waivers with their expiry
5. Rollback plan, or a link to the release record that holds it
6. Recommendation, and the exact authorization asked for
7. After the deployment: what was checked, by whom, when, and the result

## Design records (K083, D-64)

T6–T9 are the design-record templates of K083. They live in `docs/design/` (DOC-ENG-001). Each one:
- starts with the requirement IDs it covers and the design set ID (`DESIGN-<id>`);
- separates decided items from open decisions for the owner;
- marks a section NOT_APPLICABLE with a reason, rather than leaving it empty (GOV-EVID-008).

## T6 — Domain model

- Scope: requirement IDs, design set ID
- Entities: name, purpose, owner, key attributes
- Relationships, with cardinality
- Business rules (with the requirement each comes from)
- Workflows and state transitions: each state, what moves it, who may move it
- Edge cases and failure scenarios (REQ-AC-006)
- Capacity estimate (PERF-ENG-008): inputs, derived figures, arithmetic, component limits, and behaviour above capacity where BE-ENG-006 applies, or NOT_APPLICABLE with a reason
- Cross-check (ARC-DES-011): the five checks, each with its result and gaps
- Open decisions for the owner
- Limitations

## T7 — Data model

- Conventions applied (DB-ENG-005), or a link to them
- Per table (DB-ENG-006): purpose; columns and types; keys; constraints; indexes and what triggers each; audit fields; retention (PRIV-DATA-002); access rule (RLS policy where the stack has it)
- Relationships diagram (optional, Mermaid, ARC-DES-007)
- Migration and rollback approach (REL-DEPLOY-005)
- Source of truth for derived types (API-ENG-005)
- Open decisions for the owner
- Limitations

## T8 — API and integration contract

- Conventions applied (API-ENG-001, API-ENG-002), or a link to them
- Per endpoint or operation: method and path or name; caller and authorization; request schema and validation; response schema; status codes and error shape; rate limit; pagination; idempotency for retried calls
- Integrations and webhooks: direction, authentication, retries, failure handling
- Versioning and deprecation (API-ENG-003)
- Source of truth and how other layers derive their types (API-ENG-005); a link to the machine-readable contract if one exists (API-ENG-004)
- Open decisions for the owner
- Limitations

## T9 — Interface specification

- Users and their work (UX-UI-010): who, goal, frequency and experience, decisions and the information each needs, obstacles; assumptions labelled
- User journeys, by role: first use, later use, alternative and error paths
- References (UX-UI-012, UX-UI-015): per reference, the K112 entry ID, or the URL and the date accessed on one line; screen or component studied, what works and why, when it fits and does not, what is adapted; for a template or library also its licence and cost class
- Directions (UX-UI-015): each with its structure, trade-offs and mock-up; the recommended one, the reasons, and the one the approver chose
- Visual direction (UX-UI-010): what is seen first and second, the primary action, type scale, colour roles, spacing and grid, radii and elevation, icons, density, as tokens (UX-DS-003)
- Structural choices, each with its reason
- Navigation structure
- Per screen (UX-UI-010): purpose; the operations it uses (T8); loading, empty, error and success states; validation messages; role differences; responsive behaviour
- Components used from the design system (UX-DS-001), and new components needed
- Accessibility checks (K044)
- Mock-ups: links to the files and captures at each supported size, or text mock-ups with the statement that nothing was rendered
- Sections on references, directions and visual direction are NOT_APPLICABLE where the work is not substantial interface work
- Open decisions for the owner
- Limitations
