---
id: K099
title: Report Templates
layer: schema
domains: [GOV, DOC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K012, K013]
related: [K095, K070, K071]
sources: [C056, C075, D06 §3, D06 §14, D12 §6, D03 §10, D03 §11, D04 §8]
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
16. Other core inventory items (K070 items not covered above: file storage, background jobs, caching, configuration names, logging and monitoring, personal data)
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

## T3 — Implementation report (from D06 §14)

1. Executive summary
2. Files created
3. Files modified
4. Configuration changes
5. Commands executed
6. Tests performed
7. Results and evidence (evidence references), including a control-assessment table (K095) for verified controls (D06 §14)
8. Outstanding risks
9. Remaining tasks
10. Recommended next steps

**Verification variant (D-55).** A verifier's report (K082) uses these sections instead of sections 2–7; sections 1 and 8–10 above still apply:

1. Verdict and resulting status (VERIFIED, BLOCKED or IN_PROGRESS), with `review_outcome` and `verification_outcome` (K091)
2. Independence: the verifier's and the authors' identities, and what the verifier worked from (GOV-AUTH-011, AI-VERIFY-001)
3. Implementer claims checked: each claim, held or not held, with its evidence
4. Runs performed (K016 run IDs), including "fails before, passes after"
5. Defects and concerns, each with its severity
6. Records changed, and what would unblock a BLOCKED task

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
