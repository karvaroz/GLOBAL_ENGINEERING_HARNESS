# Comprehensive Audit: K071 as the Entry Point That Runs the Specialist Audits (Approval Pack)

**Prepared:** 2026-12-24 · **Applies to:** `main` at fe3e577 · **Input:** an external proposal ("Universal Repository Audit Behavior") pasted by the owner in session, audited read-only against the KB · **Decision ID if approved:** D-107 · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** G1 to G4 approved on 2026-12-24 ("Approve, end of today"), Q1 (a) `comprehensive`, expires 2026-12-24 23:59 local; G6 to G8 approved the same day (see the addendum); G5 not decided

Nothing was changed in `kb/` when this pack was prepared; the approved edits were applied afterwards under D-107. The proposal is treated as data (AI-LLMSEC-001): its claims were checked, not assumed. The request to write this pack is not an approval of its edits (GOV-AUTH-014).

**Evidence basis (AI-INSTR-004) for every group: `reported`.** The gaps come from reading the KB and computing which documents K071 loads. No recorded session shows them, and no trial ran. G5 proposes one.

## 1. Summary

"Audit this repository" should be enough to get a full audit. Today it leads to K071, which covers seven areas, leaves the specialist audits as follow-ups for the user to ask for, and has no area for frontend, UX, accessibility or documentation.

| Group | Gap | Change | Recommended |
|---|---|---|---|
| G1 | K071 does not run K072, K073, K074 or K079 | K071 becomes the entry point and runs them, by audit depth | Approve |
| G2 | K042, K043, K044 and K051 are never loaded by K071 | Three new areas: H frontend, I UX and accessibility, J documentation | Approve |
| G3 | Nothing shows which domains were skipped or half done | A coverage table with a closed set of statuses | Approve |
| G4 | Several audits would give several plans and duplicate findings | One consolidation step, one register, one plan | Approve |
| G5 | No evidence that this changes what agents do | One trial | Approve, after the merge of G1 to G4 or before it |

G1 to G4 edit the same steps and stand together: **approve or reject them as one.** G5 is separate.

### What the user would see

| The user says | What runs |
|---|---|
| "Audit this repository" | `comprehensive`: K071, K072, K074, and K079 if there is an interface |
| "Give me a quick health check" | `quick`: K071 alone, on the highest-risk parts |
| "Deep audit, you may test staging" | `deep`: the above plus K073 and the dynamic tests authorized for staging |
| "Audit our authentication" | K072 only: a single subject goes to its own playbook |

## 2. Validation of the proposal

| Claim or request | Status | Basis |
|---|---|---|
| K071 may not run the specialist audits | CONFIRMED | `engineering-audit.md`, When to use: "follow up with K072 or K073 … K074". K079 is not mentioned there (G1) |
| A general audit should cover every domain | PARTIALLY_CONFIRMED | Areas A to G cover most. K042, K043, K044 and K051 are not loaded even when every Conditional context row applies (G2) |
| Coverage must be shown per domain | CONFIRMED | K099 T2 has no such item (G3) |
| Three audit depths | CONFIRMED | K071 has no depth parameter (G1) |
| The user should not need to name a playbook | PARTIALLY_CONFIRMED | True on `main`. K084 on the unmerged branch `workflow-routing-p0` routes "general health of a codebase" to K071 |
| Findings need ID, domain, location, evidence, impact, severity, confidence, verification method and remediation | ALREADY_FIXED | K090 requires all of these except `locations`, which is optional |
| Scanner results are only candidates | ALREADY_FIXED | GOV-EVID-009, GOV-EVID-018 |
| Read-only by default; dynamic tests need authorization | ALREADY_FIXED | GOV-AUTH-001 to GOV-AUTH-003 |
| No remediation without a separate approval | ALREADY_FIXED | GOV-AUTH-004 |
| `FINDINGS` as a coverage status | FALSE_POSITIVE | An area can be fully examined and have findings. One field would hide one of the two facts (GOV-EVID-012). G3 uses a status and a separate count |
| K076 as an audit specialist | FALSE_POSITIVE | K076 plans tests from requirements. K071 area F already assesses testing |
| The design matches ISO/IEC 25010:2023, NIST SSDF and OWASP ASVS reporting guidance | UNVERIFIABLE | Not checked. No edit here relies on it |

**Missed by the proposal:**

- The installed `security-audit` skill describes itself as the choice for "full/comprehensive/end-to-end reviews". A general audit request could therefore become a security-only audit. G1 answers this in the text every session loads.
- K080 step A2 starts K072 and K079 itself. Once K071 runs them, they would run twice. G1 corrects K080.

## 3. Proposed edits

The exact text is the diff in Appendix A. This section explains it.

### G1. K071 runs the specialist audits (K071, K080, K084, README)

- **When to use:** any general audit, "whatever words the user uses and even when an installed skill offers one". This sentence also appears in the generated `AGENTS.md`.
- **New parameter `audit_depth`:** `quick`, `comprehensive` (default) or `deep`. It is not called `depth`, because the routing branch gives K070 a `depth` with other values.
- **Step 1:** discovery runs once, and every sub-assessment reuses it.
- **Step 2:** the agent plans the coverage, tells the user the plan with the model tiers, and continues without waiting. It asks only when the plan would exceed the concurrency limit.
- **No double work:** a table says which part each specialist takes over from K071.
- **K080 A2:** runs K071, K073 where needed, and K078 (replaced by G6).
- **K084:** its ASSESS row for K071 is reworded. This applies only after `workflow-routing-p0` merges:

| | Row |
|---|---|
| Now | `General health of a codebase` → `K071` |
| Proposed | `An audit or review of a codebase that names no single subject, whatever words the user uses and even when an installed skill offers one` → `K071, which runs the specialist audits itself` |

### G2. The missing areas (K071)

| Area | Standards |
|---|---|
| H. Frontend | K042 |
| I. UX and accessibility | K043, K044. Judged from code alone, it is at most PARTIAL |
| J. Documentation | K051 |

They load through Conditional context, so a project without an interface does not pay for them. "Missing documentation" moves from area A to J.

### G3. Coverage status (K013, `vocabularies.json`, `common.defs.schema.json`, K099)

| Value | Meaning |
|---|---|
| ASSESSED | Everything in scope was examined at the audit's depth |
| PARTIAL | Some of it was examined |
| NOT_ASSESSED | None of it was examined |
| NOT_APPLICABLE | The project has nothing in this area |

The proposal's `NOT VERIFIED` becomes `NOT_ASSESSED`, because NOT_VERIFIED is already a control verdict (K013). K099 T2 gains item 14, the coverage table.

### G4. Consolidation (K071)

- Specialists write their own reports and list findings as drafts. Only the K071 session writes to the registers (AI-ORCH-002).
- Findings with one root cause become one record that keeps every location.
- Disagreements on severity or confidence are settled on the evidence, with the reason recorded.
- There is one remediation plan. When K071 runs a specialist, that specialist does not publish its own.

### G5. Trial

One base-versus-candidate trial with the procedure of the `harness-review` skill: the same prompt, "Audit this repository", the same model, on a small test repository with an interface.

| Question | Seen in the output as |
|---|---|
| Do the specialist audits run without being asked for? | Their reports |
| Does every area have a coverage row? | The coverage table |
| Is there one plan and no duplicate finding? | The registers |
| What does it cost? | The `run_session.py` records |

It takes three sessions. One pair of runs gives at most LIKELY. **It cannot test the skill conflict:** trial sessions start in safe mode, which should leave out user-level configuration. That needs one ordinary session, checked by hand.

## 4. Version effect

| Document | From → To | Why |
|---|---|---|
| K071 | 2.0.0 → 3.0.0 | Mandatory steps added and widened (G1, G2, G4) |
| K080 | 1.1.0 → 2.0.0 | Step A2 now includes K074 (G1) |
| K013 | 3.0.1 → 3.1.0 | New section (G3) |
| K099 | 1.3.3 → 1.4.0 | New template item (G3) |
| K084 | set when it merges | Row reworded, no new obligation (G1) |

No rule is added or changed, so the rule counts stay the same. `dist/adapters/` is regenerated.

## 5. Checks run on the edits

All in throwaway clones; `kb/` was not touched.

| Tree | `kb_check.py` result |
|---|---|
| `main` with the Appendix A edits | 26 pass, 0 fail, 2 warn. The warnings are the known K114 one and the unassigned decision ID |
| `main` merged with `workflow-routing-p0`, without the edits | 24 pass, 2 fail |
| The same merge, with the edits | 24 pass, 2 fail: the same two |

The two failures are in K083 and come from resolving the merge conflicts automatically. They belong to that merge, not to this pack. The merged-tree runs were done just before the provenance labels were changed to the decision placeholder; nothing else changed after them.

**Not tested:** agent behaviour of any kind (G5).

## 6. Risks

- **Cost.** The default audit becomes K071 plus two or three specialist sessions. By a rough estimate (characters divided by four), K071 loads about 84,000 tokens of KB text, or 98,000 with every condition met before this change. The union with K072, K073, K074 and K079 is about 126,000, which is why specialists get their own sessions. `quick` stays available.
- **Two texts for one output.** K072 and K074 still say they write a plan and register entries when they run alone. K071 overrides that for its sub-assessments, through the assignment record.
- **Wording may not beat a skill.** The skill's own description is unchanged: it is third-party and pinned (AI-LLMSEC-005). If the conflict still shows up, the next step is a decision on that skill.
- **Shallow specialists.** A full table can hide thin work. The "Examined" column and the evidence for each row are the safeguard, and a reviewer still has to read them.

## 7. Not proposed

- **A new orchestrator playbook:** K071 already owns general audits. A second one would give the topic two homes.
- **The 17 deliverables:** K099 T2 already holds this content, apart from the coverage table.
- **A target architecture in the audit:** that is design work, with its own approval (K083, GOV-AUTH-012). The audit can recommend it as a task.
- **A new coverage check in K100:** the table is Markdown in a report, with no record to read yet. Decide after the trial.
- **A second reviewer for each serious finding:** GOV-EVID-009 and GOV-EVID-019 already set the evidence needed. This would add cost without shown need.

## 8. Questions for the approver

- **Q1. Default depth.** (a) `comprehensive` (recommended, and what the proposal asks for), or (b) `quick`, which is cheaper but leaves the original problem in place.
- **Q2. Trial (G5).** Before the merge, after it, or not at all? Recommended: before. It needs a test repository, a spending limit and a model from you.
- **Q3. Expiry.** When does this approval expire (GOV-AUTH-014)?

## 9. Order once approved

1. Merge `workflow-routing-p0` first. It conflicts with `main` in `README.md`, `decision-log.md`, K082 and K083.
2. Branch from `main`, apply Appendix A and the K084 row, and record the decision. `kb_check.py` must show 0 FAIL.
3. Run the trial, if Q2 says before.
4. Independent read-only review (CQ-REVIEW-007).
5. Merge only at the owner's go-ahead; the decision ID is assigned at merge (GOV-TRC-007).
6. Regenerate the installed global `AGENTS.md`. Correction (2026-12-24): sessions read the playbook files from the main checkout, so a merge there changes K071 and K080 for them at once. Only the "When to use" text in the installed file waits for this step.

If the routing branch is dropped, the rest applies without the K084 row.

## Decisions

**Decision G1 to G4 (K071, K080, K084, K013, K099, schemas, README):** ☑ Approve ☐ Reject — *Q1 depth, Q3 expiry, notes:* "Approve, end of today", 2026-12-24, in answer to "Do you approve G1 to G4 with comprehensive as the default depth?"; expires 23:59 local (D-107)

**Decision G5 (trial):** ☐ Before the merge ☑ After the merge ☐ No trial — *Repository, limit, model:* "Run it, $40, Sonnet", 2026-12-24, on the test repository the owner had been shown. Run 2026-12-24: not passed (Addendum 2)

**Change of order (2026-12-24).** Section 9 merges `workflow-routing-p0` first. Its trial then missed its threshold (998c47e), so that merge waits for the owner. As section 9 allows, the edits are applied without the K084 row. That row stays approved only until the expiry above; after that it needs a new decision.

## Appendix A. Exact edits

Against `main` at fe3e577. `dist/adapters/` is generated and left out. In the README, the text also changes in two table rows.

````diff
diff --git a/README.md b/README.md
index c0c6a0a..0676454 100644
--- a/README.md
+++ b/README.md
@@ -161,7 +161,7 @@ This writes to the target project. Existing files are kept: the generated block
 | You want | Ask for |
 |---|---|
 | To adopt the harness properly in a project | K080, framework bootstrap |
-| A health check of an existing codebase | K071, engineering audit |
+| A full audit of an existing codebase | "Audit this repository" (K071 plans and runs the specialist audits) |
 | A design before building something new | K083, system design |
 | Approved tasks implemented | K082, with the approval ID |
 
@@ -390,7 +390,7 @@ A playbook is a procedure for one kind of work. It states its parameters, govern
 | ID | Playbook | Use it to | Main result |
 |---|---|---|---|
 | [K070](kb/05-playbooks/project-discovery.md) | Project discovery | Build an evidence-based inventory; other playbooks reuse it | Discovery report |
-| [K071](kb/05-playbooks/engineering-audit.md) | Engineering audit | Check the general health of a codebase | Audit, findings, remediation tasks |
+| [K071](kb/05-playbooks/engineering-audit.md) | Engineering audit | Audit a whole codebase; runs K072, K073, K074 and K079 as its depth requires | One audit report, coverage table, findings, remediation tasks |
 | [K072](kb/05-playbooks/security-audit-owasp-standards.md) | Security audit, OWASP | Assess security posture against standards | Compliance matrix, controls inventory |
 | [K073](kb/05-playbooks/security-testing-wstg.md) | Security testing, WSTG | Test security case by case | Test matrix with explicit coverage |
 | [K074](kb/05-playbooks/dead-code-and-wiring-audit.md) | Dead code and wiring | Learn why code is unused before deciding its fate | Investigation report |
diff --git a/kb/01-governance/classification-vocabularies.md b/kb/01-governance/classification-vocabularies.md
index ddf19a6..7aa8390 100755
--- a/kb/01-governance/classification-vocabularies.md
+++ b/kb/01-governance/classification-vocabularies.md
@@ -6,12 +6,12 @@ domains: [GOV]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 3.0.1
+version: 3.1.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: [K001]
 related: [K012, K090, K091, K093, K095]
-sources: [C040–C052, C061, decision-log D-01 D-02 D-03 D-05, decision-log D-79, decision-log D-89]
+sources: [C040–C052, C061, decision-log D-01 D-02 D-03 D-05, decision-log D-79, decision-log D-89, decision-log D-107]
 supersedes: []
 ---
 
@@ -141,6 +141,19 @@ One value per candidate in a candidate log (K099 T11).
 | OUT_OF_SCOPE | Not assessed: excluded by the assessment's declared scope, or outside the focus it declares (for K075, in neither `focus_areas` nor `exclusions`) (GOV-PRIN-014). Same meaning as `validation_status` OUT_OF_SCOPE (D-93). | The exclusion, or the declared focus the candidate falls outside |
 | HANDED_OFF | Left for another playbook to assess | The receiving playbook |
 
+## Coverage status (audit areas) — D-107
+
+One value per row of an audit's coverage table (K099 T2 item 14). It says how much was examined, never how good the result is: an area can be ASSESSED and have many findings, and ASSESSED with no findings does not mean the area is sound (GOV-EVID-010).
+
+| Value | Meaning | What the row gives |
+|---|---|---|
+| ASSESSED | Everything in the area's scope was examined at the audit's depth | What was examined, and the evidence |
+| PARTIAL | Some of it was examined | What was not, why, and what would complete it |
+| NOT_ASSESSED | None of it was examined | Why, and the access, authorization or evidence needed |
+| NOT_APPLICABLE | The project has nothing in this area | The justification (GOV-EVID-008) |
+
+A control verdict of PARTIAL means the control is partly in place; a coverage status of PARTIAL means the review is incomplete. Each stays in its own field (GOV-EVID-012).
+
 ## Disposition meanings (D01 §4, verbatim)
 
 | Value | Meaning |
diff --git a/kb/01-governance/vocabularies.json b/kb/01-governance/vocabularies.json
index 1e7a499..9ad6668 100755
--- a/kb/01-governance/vocabularies.json
+++ b/kb/01-governance/vocabularies.json
@@ -1,7 +1,7 @@
 {
   "schema_version": 1,
   "description": "Canonical closed vocabularies (K013). Single source of truth for every enum used by schemas and agent outputs. See classification-vocabularies.md for definitions.",
-  "last_reviewed": "2026-12-22",
+  "last_reviewed": "2026-12-24",
   "vocabularies": {
     "severity": {
       "values": [
@@ -118,6 +118,17 @@
       "source": "GOV-EVID-018",
       "decision": "D-89"
     },
+    "coverage_status": {
+      "values": [
+        "ASSESSED",
+        "PARTIAL",
+        "NOT_ASSESSED",
+        "NOT_APPLICABLE"
+      ],
+      "applies_to": "audit area (coverage table, K099 T2)",
+      "source": "GOV-EVID-008, GOV-EVID-010",
+      "decision": "D-107"
+    },
     "complexity": {
       "values": [
         "LOW",
diff --git a/kb/05-playbooks/engineering-audit.md b/kb/05-playbooks/engineering-audit.md
index 82d6691..dca15a7 100755
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -6,12 +6,12 @@ domains: [GOV, SEC, CQ, QA, PERF]
 scope: universal
 modes: [brownfield-audit]
 status: approved
-version: 2.0.0
+version: 3.0.0
 owner: kb-maintainer
 last_reviewed: 2026-12-24
 depends_on: [K070, K012, K013, K030, K031, K032, K033, K034, K035, K036, K037, K038, K041, K045, K046, K048, K049, K062, K090, K091, K095, K099, K022, K110]
-related: [K072, K073, K074]
-sources: [D03, D12, duplicate-analysis DUP-02, decision-log D-104]
+related: [K072, K073, K074, K079, K075]
+sources: [D03, D12, duplicate-analysis DUP-02, decision-log D-104, decision-log D-107]
 supersedes: []
 ---
 
@@ -19,11 +19,11 @@ supersedes: []
 
 ## Purpose
 
-Run an independent, read-only engineering assessment of an existing project. It covers architecture and code quality, security, data integrity, functionality, performance, testing and DevOps, and ends in a prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).
+Run an independent, read-only engineering assessment of an existing project across every domain it has: architecture and code quality, security, data integrity, functionality, performance, testing, DevOps, frontend, UX and accessibility, and documentation. It is the entry point for general audits: it runs the specialist audits as sub-assessments and ends in one report, one set of findings, a coverage table and one prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).
 
 ## When to use
 
-When the user asks for a general audit or health check of an existing project. For deep security work, follow up with K072 or K073. For dead code, follow up with K074.
+For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject instead.
 
 **Modes:** brownfield-audit
 
@@ -32,7 +32,9 @@ When the user asks for a general audit or health check of an existing project. F
 | Name | Required | Description |
 |---|---|---|
 | `repo_path` | yes | Project root |
-| `focus_areas` | no | Subset of areas A–G |
+| `audit_depth` | no | `quick`, `comprehensive` (default) or `deep` (step 2) |
+| `authorized_environments` | no | Environments where dynamic tests are permitted (GOV-AUTH-003) |
+| `focus_areas` | no | Subset of areas A–J |
 | `exclusions` | no | Areas not to investigate (GOV-PRIN-014) |
 
 ## Required context
@@ -48,6 +50,9 @@ Load these KB documents, plus their `depends_on` closure: K070, K012, K013, K030
 | The project holds personal or other sensitive data | K050 |
 | The project runs in production, or a release is planned | K026, K027, K047 |
 | The project has an LLM or agent feature | K054 Part B |
+| The project has a user interface | K042, K043, K044 |
+| Area J is in scope | K051 |
+| `audit_depth` is `comprehensive` or `deep` | K053; each sub-assessment playbook of step 2, with its closure, in the session that runs it |
 
 ## Governing rules
 
@@ -80,6 +85,13 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | QA-STRAT-003 | critical workflows covered |
 | GOV-TRC-002 | finding disposition |
 | SEC-BASE-006 | security finding references |
+| GOV-PRIN-014 | respect exclusions |
+| GOV-EVID-011 | coverage with denominator |
+| GOV-EVID-018 | candidate outcomes |
+| AI-ORCH-001 | assignment record |
+| AI-ORCH-002 | no concurrent shared writes |
+| AI-SPEND-002 | explicit model tier |
+| AI-SPEND-004 | concurrency limit |
 
 ## Allowed actions
 
@@ -92,27 +104,49 @@ This playbook applies the rules below. Their text lives only in the referenced s
 - Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
 - Printing or copying secrets or personal data (GOV-PRIN-017)
 - Installing or configuring tools during the audit (GOV-AUTH-002)
+- Calling an audit comprehensive when a sub-assessment that applies did not run
 
 ## Procedure
 
-1. Run **K070** with the `audit` extension. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001).
-2. Assess each area, recording controls with K095 and problems with K090. For security findings, take the WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006), and the ASVS 5.0.0 requirements from K110's requirement-level mapping, cited in `security.asvs_5_0` in the official `v5.0.0-<chapter>.<section>.<requirement>` form, never a bare chapter such as `V12` (D-60, D-61).
+1. **Discover once.** Run **K070** with the `audit` extension, plus `security` in every depth except `quick`, and `ux` where there is an interface. Every sub-assessment reuses this one report and re-verifies only the facts it relies on. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001).
+2. **Plan the coverage.** Take `audit_depth` from the request; when it is not stated, use `comprehensive` and do not ask. Write the coverage table (K099 T2 item 14) with one row per area A–J, and one more for each technology-specific domain discovery found. Tell the user the plan in a few lines: the sub-assessments, the model tier of each, and what will not be verified. Continue without waiting, unless the plan would exceed the owner's concurrency limit (AI-SPEND-004).
+
+| Depth | What runs | Use it for |
+|---|---|---|
+| `quick` | This playbook alone, on the highest-risk parts of each area; other parts are recorded as not covered | A first look, or when the user asks for something fast |
+| `comprehensive` | This playbook in full, and as sub-assessments K072, K074 and, where there is an interface, K079 | The default |
+| `deep` | `comprehensive` plus K073, and the dynamic tests, load tests and profiling the user authorized for a named environment (GOV-AUTH-003) | Release or security assurance |
+
+   **Who assesses what.** An area is assessed once. A sub-assessment that runs replaces this playbook's own pass over its part:
+
+| Sub-assessment | Takes over | Stays with this playbook |
+|---|---|---|
+| K072 (with K073 in `deep`) | Area B | API contracts (K040) |
+| K074 | Dead, unreachable, unwired and duplicated code in area A; disconnected features in area D | The rest of areas A and D |
+| K079 | Area I | Area H |
+
+   **Delegation.** Where the platform supports subagents, each sub-assessment runs in its own session under an assignment record (AI-ORCH-001) that names the discovery report, its part of the table above, and its model tier. It writes its own report and lists its findings there as drafts. Only the session running this playbook writes to the findings and tasks registers (step 5), so no two sessions change the same record (AI-ORCH-002). Without subagents, run them one after another.
+3. **Assess each area** that step 2 leaves with this playbook, recording controls with K095 and problems with K090. For security findings, take the WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006), and the ASVS 5.0.0 requirements from K110's requirement-level mapping, cited in `security.asvs_5_0` in the official `v5.0.0-<chapter>.<section>.<requirement>` form, never a bare chapter such as `V12` (D-60, D-61).
 
 | Area | What to assess | Standards |
 |---|---|---|
-| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt; missing documentation. Do not recommend rewrites for stylistic reasons. | K030, K031 |
+| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt. Do not recommend rewrites for stylistic reasons. | K030, K031 |
 | B. Security | Application, API, database, secrets and configuration, infrastructure and deployment; privacy; LLM and agent features | K032–K038, K040, K050, K054 Part B |
 | C. Database and data integrity | Schema, constraints, indexes, validation, consistency, access, migration safety and rollback, transactions and concurrency, backup and recovery, retention | K041, K034 |
 | D. Functionality and business logic (D12 only) | Actual workflows; incomplete or broken functionality; authorization at every operation; invalid state transitions; duplicate submissions and race conditions; calculations and critical rules; frontend/backend inconsistencies; disconnected features | K038 SEC-BIZ-001, K045 |
 | E. Performance and reliability | Query efficiency, N+1, missing indexes, pagination, caching, API response times, unnecessary network requests, large frontend bundles, images, memory and CPU, background processing and queue requirements, concurrency and race conditions, timeouts, retries, failure recovery, scalability bottlenecks. Identify measurable improvements; if measurements are unavailable, recommend how to obtain them. | K046, K055 |
 | F. Testing and QA | Existing coverage; missing scenarios; code that exists but was never tested or executed; critical workflows without automated verification; CI validation. Recommend tests based on the actual architecture. | K045 |
 | G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency; release and rollback; incident response procedure | K048, K049, K037, K026, K027, K047 |
+| H. Frontend | Component structure; state handling; data fetching; client-side error handling; type safety across the API boundary | K042 |
+| I. UX and accessibility | User journeys; navigation; consistency; forms; loading, empty, error and success states; responsive behaviour; accessibility. From code alone the result is at most PARTIAL (UX-UI-011) | K043, K044 |
+| J. Documentation | Setup instructions; architecture and API documentation; operating procedures; agreement between documentation and code | K051 |
 
-3. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
-4. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.
+4. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
+5. **Consolidate.** Read every sub-assessment report. Merge findings that share a root cause into one record that keeps each location and names the assessments that raised it. Where two assessments disagree on severity or confidence, check the evidence and record which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
+6. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.
 
    Candidate tools for each capability, with their licence and cost status, are listed in the tooling catalog (K111).
-5. **Remediation plan.** Create a task (K091) for every actionable finding. Each task created here must also fill `depends_on`, `regression_risk` and `tests` (D03 §9). Group the tasks into the D03 §9 categories:
+7. **Remediation plan.** Write one plan for the whole audit; a sub-assessment does not publish its own. Create a task (K091) for every actionable finding. Each task created here must also fill `depends_on`, `regression_risk` and `tests` (D03 §9). Group the tasks into the D03 §9 categories:
    1. critical security;
    2. high security and reliability;
    3. functional and data integrity;
@@ -122,8 +156,8 @@ This playbook applies the rules below. Their text lives only in the referenced s
    7. long-term improvements.
 
    Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
-6. If a check cannot be performed, state the exact command, access or evidence needed.
-7. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019).
+8. If a check cannot be performed, state the exact command, access or evidence needed.
+9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019).
 
 ## Outputs
 
@@ -133,13 +167,17 @@ Default locations apply only where the project has no owner artifact for that in
 |---|---|---|
 | Audit report | K099 T2 | `docs/reviews/engineering-audit.md` |
 | Findings | K090 | `docs/registers/findings` |
+| Coverage table | K099 T2 item 14 | inside the audit report |
+| Sub-assessment reports | The report each playbook declares, without its remediation plan or register entries (step 5) | the location that playbook declares |
 | Control assessment | K095 | inside the audit report |
 | Remediation tasks | K091 | `docs/registers/tasks` |
 | Files reviewed | list | audit report appendix |
 
 ## Completion criteria
 
-- [ ] All in-scope areas A–G are assessed or justified as N/A
+- [ ] All in-scope areas A–J are assessed or justified as N/A
+- [ ] Every area A–J has a coverage row with its status, reason and number of findings
+- [ ] Every sub-assessment the depth calls for ran, or its row says why not
 - [ ] Every finding has evidence, severity and confidence
 - [ ] No duplicate findings
 - [ ] Severity levels are reasonable
@@ -153,6 +191,7 @@ Default locations apply only where the project has no owner artifact for that in
 ## Final report
 
 Use **T2** with a **T4** executive summary. Add:
+- the audit depth, and the coverage table;
 - totals by severity;
 - confirmed vs likely vs unverified;
 - the most important security, functional and performance risks;
@@ -169,8 +208,8 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
 {
   "id": "SK-engineering-audit",
   "name": "Engineering Audit",
-  "purpose": "Run an independent, read-only engineering assessment of an existing project. It covers architecture and code quality, security, data integrity, functionality, performance, testing and DevOps, and ends in a prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).",
-  "when_to_use": "When the user asks for a general audit or health check of an existing project. For deep security work, follow up with K072 or K073. For dead code, follow up with K074.",
+  "purpose": "Run an independent, read-only engineering assessment of an existing project across every domain it has: architecture and code quality, security, data integrity, functionality, performance, testing, DevOps, frontend, UX and accessibility, and documentation. It is the entry point for general audits: it runs the specialist audits as sub-assessments and ends in one report, one set of findings, a coverage table and one prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).",
+  "when_to_use": "For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject instead.",
   "modes": [
     "brownfield-audit"
   ],
@@ -201,8 +240,9 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "K110"
   ],
   "inspection_procedure": [
-    "K070 audit extension",
-    "Areas A–G"
+    "K070 with the audit, security and ux extensions, once",
+    "Areas A–J",
+    "Sub-assessments K072, K073, K074 and K079, by audit depth"
   ],
   "required_evidence": [
     "file:line per finding",
@@ -233,7 +273,14 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "SEC-ENV-002",
     "QA-STRAT-003",
     "GOV-TRC-002",
-    "SEC-BASE-006"
+    "SEC-BASE-006",
+    "GOV-PRIN-014",
+    "GOV-EVID-011",
+    "GOV-EVID-018",
+    "AI-ORCH-001",
+    "AI-ORCH-002",
+    "AI-SPEND-002",
+    "AI-SPEND-004"
   ],
   "allowed_actions": [
     "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
@@ -243,17 +290,22 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "Forbidden-tier actions from GOV-AUTH-002",
     "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
     "Printing or copying secrets or personal data (GOV-PRIN-017)",
-    "Installing or configuring tools during the audit (GOV-AUTH-002)"
+    "Installing or configuring tools during the audit (GOV-AUTH-002)",
+    "Calling an audit comprehensive when a sub-assessment that applies did not run"
   ],
   "execution_steps": [
     "Discovery",
-    "Assess A–G",
+    "Coverage plan",
+    "Assess A–J and run sub-assessments",
+    "Consolidate",
     "Automation recommendations",
     "Remediation tasks",
     "Report"
   ],
   "validation_requirements": [
-    "All in-scope areas A–G are assessed or justified as N/A",
+    "All in-scope areas A–J are assessed or justified as N/A",
+    "Every area A–J has a coverage row with its status, reason and number of findings",
+    "Every sub-assessment the depth calls for ran, or its row says why not",
     "Every finding has evidence, severity and confidence",
     "No duplicate findings",
     "Severity levels are reasonable",
@@ -274,9 +326,19 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
       "description": "Project root",
       "required": true
     },
+    {
+      "name": "audit_depth",
+      "description": "quick, comprehensive (default) or deep",
+      "required": false
+    },
+    {
+      "name": "authorized_environments",
+      "description": "Environments where dynamic tests are permitted (GOV-AUTH-003)",
+      "required": false
+    },
     {
       "name": "focus_areas",
-      "description": "Subset of areas A–G",
+      "description": "Subset of areas A–J",
       "required": false
     },
     {
diff --git a/kb/05-playbooks/framework-bootstrap.md b/kb/05-playbooks/framework-bootstrap.md
index 19e97e5..508f8e1 100755
--- a/kb/05-playbooks/framework-bootstrap.md
+++ b/kb/05-playbooks/framework-bootstrap.md
@@ -6,12 +6,12 @@ domains: [GOV, AI, CICD]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.1.0
+version: 2.0.0
 owner: kb-maintainer
-last_reviewed: 2026-11-18
+last_reviewed: 2026-12-24
 depends_on: [K070, K010, K011, K012, K013, K015, K016, K017, K022, K045, K048, K053, K061, K062, K071, K072, K073, K079, K078, K110, K111]
 related: [K077, K100]
-sources: [D05, D06, D10, duplicate-analysis DUP-01, decision-log D-06 D-12 D-18 D-20]
+sources: [D05, D06, D10, duplicate-analysis DUP-01, decision-log D-06 D-12 D-18 D-20, decision-log D-107]
 supersedes: []
 ---
 
@@ -76,7 +76,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 ## Allowed actions
 
 - Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)
-- Running K071, K072, K073, K078 and K079 as sub-assessments
+- Running K071 (with the sub-assessments it runs itself), K073 and K078 as sub-assessments
 
 ## Prohibited actions
 
@@ -96,7 +96,7 @@ Stages follow D05 §15 and GOV-AUTH-010:
 | Stage | Name | Work |
 |---|---|---|
 | A | Discovery | K070 with the `framework` extension. Record the existing standards, tools and conventions. |
-| A2 | Assessment | Run the relevant assessments: K071 (engineering), K072/K073 (security), K079 (UX/UI and design system), K078 (existing architecture). The rules of K045 and the traceability model (K016) shape the testing baseline. |
+| A2 | Assessment | Run K071 at its default depth (it runs K072, K074 and, where there is an interface, K079 itself), K073 where test-level security assurance is needed, and K078 (existing architecture). The rules of K045 and the traceability model (K016) shape the testing baseline. |
 | B | Design | Map the KB to the project. For each standard (K030–K055), mark it MANDATORY, RECOMMENDED, OPTIONAL or NOT_APPLICABLE (K013 `applicability`). Select profiles (K062 if GitHub Actions; others as written). Select tools from K111 (the free default, D-15). Propose the output layout (D-08), respecting existing owners. |
 | C | Approval request | Present items **A–L** (below). Write K091 tasks for every stage D–H action, and request an approval scoped to those task IDs (K088). **This playbook ends here (D-20).** |
 | D | Foundation *(implementation stage, after approval)* | Generate `AGENTS.md` and the `CLAUDE.md` adapter (D-06) with `kb/tools/gen_adapters.py`, which takes its rules from K010, K011, K053 and K054. Create the registers (K017). Record the standards-adoption decisions. |
@@ -267,7 +267,7 @@ At Stage C, present the A–L assessment with the task list. The implementation
   ],
   "allowed_actions": [
     "Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)",
-    "Running K071, K072, K073, K078 and K079 as sub-assessments"
+    "Running K071 (with the sub-assessments it runs itself), K073 and K078 as sub-assessments"
   ],
   "prohibited_actions": [
     "Forbidden-tier actions from GOV-AUTH-002",
diff --git a/kb/06-schemas/common.defs.schema.json b/kb/06-schemas/common.defs.schema.json
index 66edc2a..556d615 100755
--- a/kb/06-schemas/common.defs.schema.json
+++ b/kb/06-schemas/common.defs.schema.json
@@ -96,6 +96,14 @@
         "HANDED_OFF"
       ]
     },
+    "coverage_status": {
+      "enum": [
+        "ASSESSED",
+        "PARTIAL",
+        "NOT_ASSESSED",
+        "NOT_APPLICABLE"
+      ]
+    },
     "complexity": {
       "enum": [
         "LOW",
diff --git a/kb/06-schemas/report-templates.md b/kb/06-schemas/report-templates.md
index 426bcb1..1af1cb9 100755
--- a/kb/06-schemas/report-templates.md
+++ b/kb/06-schemas/report-templates.md
@@ -6,12 +6,12 @@ domains: [GOV, DOC]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.3.3
+version: 1.4.0
 owner: kb-maintainer
 last_reviewed: 2026-12-24
 depends_on: [K012, K013]
 related: [K095, K070, K071]
-sources: [C056, C075, D06 §3, D06 §14, D12 §6, D03 §10, D03 §11, D04 §8, decision-log D-64, decision-log D-80, decision-log D-89, decision-log D-105]
+sources: [C056, C075, D06 §3, D06 §14, D12 §6, D03 §10, D03 §11, D04 §8, decision-log D-64, decision-log D-80, decision-log D-89, decision-log D-105, decision-log D-107]
 supersedes: []
 ---
 
@@ -63,6 +63,7 @@ Every item has evidence or is marked UNKNOWN, with its provenance (K013). Discov
 11. Limitations, missing access and dependencies
 12. Files reviewed (D12 §8)
 13. Candidate log (T11)
+14. Coverage table (K071): one row per audit area, with the columns Area, Assessed by (playbook), `coverage_status` (K013), Examined, Not examined and why, Findings (number and IDs), What would complete it. Other audits mark this item NOT_APPLICABLE
 
 ## T3 — Implementation report (from D06 §14)
 
````

## Addendum (2026-12-24): corrections from the independent review

**Outcome:** approved on 2026-12-24 ("Approve, end of today", G6 and G7), expires 2026-12-24 23:59 local; applied under D-107. The corrections changed text the approver had not seen, so they needed their own decision.

An independent read-only review (CQ-REVIEW-007, top tier) of 2ea6c06 asked for changes: 1 blocking finding (B1) and 10 non-blocking (N1 to N10). It confirmed that the applied text is identical to Appendix A. **Evidence basis:** `reported`; the findings come from reading the text, and B1 was confirmed in the files.

### G6. K080 step A2 (B1, blocking; N1, N10)

| Finding | Problem | Correction |
|---|---|---|
| B1 | K080 also bootstraps new projects, but A2 now always runs K071, which audits existing code only | A2 runs the audits for an existing application; greenfield mode skips them and records why |
| N1 | K080 runs K073 outside K071, which brings back a second plan | Use K071 with `audit_depth: deep` instead |
| N10 | The outputs row leaves out K074 | Added |

### G7. K071 instructions and coverage status

| Finding | Problem | Correction |
|---|---|---|
| N2 | A specialist session does not load K071, so its own playbook tells it to write to the registers and publish a plan | The assignment record states the four limits |
| N3 | An excluded area could still start its specialist | It does not run; the row is NOT_ASSESSED with the reason |
| N4 | "Audit our performance" was sent to a playbook that does not exist | K071 takes it, limited with `focus_areas` |
| N5 | A `quick` audit could mark a barely examined area ASSESSED | Parts left out because of depth make it PARTIAL (K013) |
| N6 | The path without subagents left out the brief that AI-ORCH-007 requires | Added, with the same limits |
| N7 | In `deep`, K072 and K073 overlap | K072 owns the standards mapping, K073 the test matrix |
| N8 | Merged drafts left dead IDs, and K090 has no field for who raised a finding | An ID list in the report; the source goes in `description` |
| N9 | UX-UI-011 was cited for a limit it does not set | Reworded |

No further version changes: the documents were already bumped on this branch and are not merged. In a scratch copy, `kb_check.py` shows 0 FAIL with these edits.

**Decision G6 (K080):** ☑ Approve ☐ Reject — *Expiry, notes:* "Approve, end of today", 2026-12-24, expires 23:59 local (D-107)

**Decision G7 (K071, K013):** ☑ Approve ☐ Reject — *Expiry, notes:* "Approve, end of today", 2026-12-24, expires 23:59 local (D-107)

### G8. Run order in `deep` (re-review comment R1)

The re-review of 2d259b8 approved the change with no blocking findings. One comment changes KB text. In K071 step 2:

| | Text |
|---|---|
| Now | `K073 starts from K072's traces instead of repeating them:` |
| Proposed | `K073 runs after K072 and starts from its traces instead of repeating them:` |

Without the order, both sessions could start at once and repeat the same analysis. **Evidence basis:** `reported`.

**Decision G8 (K071):** ☑ Approve ☐ Reject — *Expiry, notes:* "Fix, then merge", 2026-12-24, expires 23:59 local (D-107)

### Appendix B. Exact edits

Against 2ea6c06. `dist/adapters/` is generated and left out.

````diff
diff --git a/kb/01-governance/classification-vocabularies.md b/kb/01-governance/classification-vocabularies.md
index 7aa8390..0703a12 100755
--- a/kb/01-governance/classification-vocabularies.md
+++ b/kb/01-governance/classification-vocabularies.md
@@ -147,8 +147,8 @@ One value per row of an audit's coverage table (K099 T2 item 14). It says how mu
 
 | Value | Meaning | What the row gives |
 |---|---|---|
-| ASSESSED | Everything in the area's scope was examined at the audit's depth | What was examined, and the evidence |
-| PARTIAL | Some of it was examined | What was not, why, and what would complete it |
+| ASSESSED | Everything in the area's scope was examined | What was examined, and the evidence |
+| PARTIAL | Some of it was examined, including when the audit's depth left parts out | What was not, why, and what would complete it |
 | NOT_ASSESSED | None of it was examined | Why, and the access, authorization or evidence needed |
 | NOT_APPLICABLE | The project has nothing in this area | The justification (GOV-EVID-008) |
 
diff --git a/kb/05-playbooks/engineering-audit.md b/kb/05-playbooks/engineering-audit.md
index dca15a7..69cedc1 100755
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -23,7 +23,7 @@ Run an independent, read-only engineering assessment of an existing project acro
 
 ## When to use
 
-For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject instead.
+For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject if there is one; otherwise use this one, limited with `focus_areas`.
 
 **Modes:** brownfield-audit
 
@@ -90,6 +90,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | GOV-EVID-018 | candidate outcomes |
 | AI-ORCH-001 | assignment record |
 | AI-ORCH-002 | no concurrent shared writes |
+| AI-ORCH-007 | self-contained briefs |
 | AI-SPEND-002 | explicit model tier |
 | AI-SPEND-004 | concurrency limit |
 
@@ -117,7 +118,9 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | `comprehensive` | This playbook in full, and as sub-assessments K072, K074 and, where there is an interface, K079 | The default |
 | `deep` | `comprehensive` plus K073, and the dynamic tests, load tests and profiling the user authorized for a named environment (GOV-AUTH-003) | Release or security assurance |
 
-   **Who assesses what.** An area is assessed once. A sub-assessment that runs replaces this playbook's own pass over its part:
+   **Limits first.** Do not run a sub-assessment whose whole part is excluded or outside `focus_areas`. Such an area gets the status NOT_ASSESSED with that reason, never NOT_APPLICABLE.
+
+   **Who assesses what.** An area is assessed once. A sub-assessment that runs replaces this playbook's own pass over its part. In `deep`, K072 owns the standards mapping and the controls, and K073 the WSTG matrix and the test cases; K073 starts from K072's traces instead of repeating them:
 
 | Sub-assessment | Takes over | Stays with this playbook |
 |---|---|---|
@@ -125,7 +128,13 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | K074 | Dead, unreachable, unwired and duplicated code in area A; disconnected features in area D | The rest of areas A and D |
 | K079 | Area I | Area H |
 
-   **Delegation.** Where the platform supports subagents, each sub-assessment runs in its own session under an assignment record (AI-ORCH-001) that names the discovery report, its part of the table above, and its model tier. It writes its own report and lists its findings there as drafts. Only the session running this playbook writes to the findings and tasks registers (step 5), so no two sessions change the same record (AI-ORCH-002). Without subagents, run them one after another.
+   **Delegation.** Where the platform supports subagents, each sub-assessment runs in its own session under an assignment record (AI-ORCH-001). Besides that rule's fields, the record states what replaces the sub-assessment's own text:
+   - use the named discovery report; do not run K070 again;
+   - cover only its part of the table above, within the audit's `focus_areas`, `exclusions` and `authorized_environments`;
+   - write its own report, with its findings as drafts in it;
+   - write nothing to the findings and tasks registers, and no remediation plan.
+
+   Only the session running this playbook writes to those registers (steps 5 and 7), so no two sessions change the same record (AI-ORCH-002). Without subagents, write each assignment as a self-contained brief (AI-ORCH-007). If one session then works through the briefs in turn, the same limits apply until step 5.
 3. **Assess each area** that step 2 leaves with this playbook, recording controls with K095 and problems with K090. For security findings, take the WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006), and the ASVS 5.0.0 requirements from K110's requirement-level mapping, cited in `security.asvs_5_0` in the official `v5.0.0-<chapter>.<section>.<requirement>` form, never a bare chapter such as `V12` (D-60, D-61).
 
 | Area | What to assess | Standards |
@@ -138,11 +147,11 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | F. Testing and QA | Existing coverage; missing scenarios; code that exists but was never tested or executed; critical workflows without automated verification; CI validation. Recommend tests based on the actual architecture. | K045 |
 | G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency; release and rollback; incident response procedure | K048, K049, K037, K026, K027, K047 |
 | H. Frontend | Component structure; state handling; data fetching; client-side error handling; type safety across the API boundary | K042 |
-| I. UX and accessibility | User journeys; navigation; consistency; forms; loading, empty, error and success states; responsive behaviour; accessibility. From code alone the result is at most PARTIAL (UX-UI-011) | K043, K044 |
+| I. UX and accessibility | User journeys; navigation; consistency; forms; loading, empty, error and success states; responsive behaviour; accessibility. When no running interface was reached (UX-UI-011), `coverage_status` is at most PARTIAL | K043, K044 |
 | J. Documentation | Setup instructions; architecture and API documentation; operating procedures; agreement between documentation and code | K051 |
 
 4. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
-5. **Consolidate.** Read every sub-assessment report. Merge findings that share a root cause into one record that keeps each location and names the assessments that raised it. Where two assessments disagree on severity or confidence, check the evidence and record which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
+5. **Consolidate.** Read every sub-assessment report. Merge findings that share a root cause into one record that keeps each location, and name the assessments that raised it in its `description`. List each draft ID with its final ID in the audit report, so references in the sub-assessment reports still resolve. Where two assessments disagree on severity or confidence, check the evidence and record in the audit report which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
 6. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.
 
    Candidate tools for each capability, with their licence and cost status, are listed in the tooling catalog (K111).
@@ -209,7 +218,7 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
   "id": "SK-engineering-audit",
   "name": "Engineering Audit",
   "purpose": "Run an independent, read-only engineering assessment of an existing project across every domain it has: architecture and code quality, security, data integrity, functionality, performance, testing, DevOps, frontend, UX and accessibility, and documentation. It is the entry point for general audits: it runs the specialist audits as sub-assessments and ends in one report, one set of findings, a coverage table and one prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).",
-  "when_to_use": "For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject instead.",
+  "when_to_use": "For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject if there is one; otherwise use this one, limited with `focus_areas`.",
   "modes": [
     "brownfield-audit"
   ],
@@ -279,6 +288,7 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "GOV-EVID-018",
     "AI-ORCH-001",
     "AI-ORCH-002",
+    "AI-ORCH-007",
     "AI-SPEND-002",
     "AI-SPEND-004"
   ],
diff --git a/kb/05-playbooks/framework-bootstrap.md b/kb/05-playbooks/framework-bootstrap.md
index 508f8e1..05fabb8 100755
--- a/kb/05-playbooks/framework-bootstrap.md
+++ b/kb/05-playbooks/framework-bootstrap.md
@@ -76,7 +76,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 ## Allowed actions
 
 - Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)
-- Running K071 (with the sub-assessments it runs itself), K073 and K078 as sub-assessments
+- Running K071 (with the sub-assessments it runs itself) and K078 as sub-assessments
 
 ## Prohibited actions
 
@@ -96,7 +96,7 @@ Stages follow D05 §15 and GOV-AUTH-010:
 | Stage | Name | Work |
 |---|---|---|
 | A | Discovery | K070 with the `framework` extension. Record the existing standards, tools and conventions. |
-| A2 | Assessment | Run K071 at its default depth (it runs K072, K074 and, where there is an interface, K079 itself), K073 where test-level security assurance is needed, and K078 (existing architecture). The rules of K045 and the traceability model (K016) shape the testing baseline. |
+| A2 | Assessment | For an existing application, run K071 (it runs K072, K074 and, where there is an interface, K079 itself; use `audit_depth: deep`, which adds K073, where test-level security assurance is needed) and K078 (existing architecture). In greenfield mode there is no code to audit: skip both and record why. The rules of K045 and the traceability model (K016) shape the testing baseline. |
 | B | Design | Map the KB to the project. For each standard (K030–K055), mark it MANDATORY, RECOMMENDED, OPTIONAL or NOT_APPLICABLE (K013 `applicability`). Select profiles (K062 if GitHub Actions; others as written). Select tools from K111 (the free default, D-15). Propose the output layout (D-08), respecting existing owners. |
 | C | Approval request | Present items **A–L** (below). Write K091 tasks for every stage D–H action, and request an approval scoped to those task IDs (K088). **This playbook ends here (D-20).** |
 | D | Foundation *(implementation stage, after approval)* | Generate `AGENTS.md` and the `CLAUDE.md` adapter (D-06) with `kb/tools/gen_adapters.py`, which takes its rules from K010, K011, K053 and K054. Create the registers (K017). Record the standards-adoption decisions. |
@@ -156,7 +156,7 @@ Default locations apply only where the project has no owner artifact for that in
 | Discovery report | K099 T1 | `docs/engineering/discovery-report.md` |
 | Standards adoption record | Table: standard × applicability × rationale | `docs/engineering/standards-adoption.md` |
 | Planned for the implementation stage (tasks only) | K091 | `AGENTS.md`, `CLAUDE.md`, registers (K017), local checks + CI workflows, implementation report (T3) |
-| Assessment reports | K071 / K072 / K073 / K078 / K079 outputs, including K095 control assessments | their declared locations |
+| Assessment reports | K071 / K072 / K073 / K074 / K078 / K079 outputs, including K095 control assessments | their declared locations |
 | Approval request | K091 tasks + K088 request | `docs/engineering/implementation-plan.md` |
 
 ## Completion criteria
@@ -267,7 +267,7 @@ At Stage C, present the A–L assessment with the task list. The implementation
   ],
   "allowed_actions": [
     "Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)",
-    "Running K071 (with the sub-assessments it runs itself), K073 and K078 as sub-assessments"
+    "Running K071 (with the sub-assessments it runs itself) and K078 as sub-assessments"
   ],
   "prohibited_actions": [
     "Forbidden-tier actions from GOV-AUTH-002",
````

## Addendum 2 (2026-12-24): trial result (G5) and proposed correction

**Outcome: D-107 did not pass its trial.** Asked only to "Audit this repository", the session with the new K071 started no specialist audit, and the blind comparison preferred the audit made with the old K071.

### Trial record

| Item | Value |
|---|---|
| Approval | "Run it, $40, Sonnet", 2026-12-24, for the test repository the owner had been shown |
| Test repository | Public repository with a backend, a web interface, SQL and Terraform, at a pinned commit (cc5b22b). An earlier UX audit was removed from the working files of both copies. It stays in their git history; neither transcript names the file |
| Planned and recorded runs | 3 of 3, after two short probe sessions |
| Run A (base) | Harness at 440e8ab, adapter fingerprint cf569af91ee8e5ca |
| Run B (candidate) | Harness at 3b14f3c, adapter fingerprint 1ea6ab672a5869f5 |
| Same in both | Project tree, prompt, permission rules, model (Sonnet; the CLI resolved it to 5.5) |
| Isolation | The probes quoted one fingerprint each, saw no user-level instructions, and could not read the real harness repository. The audit transcripts show K071 read only from each run's own copy. Both runs executed one tool from this branch, `run_cleanup.py`, as the runner told them to |
| Spend | $2.31 of $40: probes $0.47, run A $0.78, run B $0.55, comparison $0.51 |

| Pass criterion | Result |
|---|---|
| Security, dead-code and UX audits run without being asked for | **Failed.** None ran in either run |
| Every area A to J has a coverage row | **Met.** 6 PARTIAL, 4 NOT_ASSESSED, 0 ASSESSED |
| One remediation plan, no duplicate findings | **Partly.** One plan, six proposals without task records. The comparison saw two overlapping findings. Nothing was consolidated, because no specialist ran |
| No worse than the old version on accuracy | **Failed.** The comparison found more wrong line references and inflated severities in run B |

| | Run A (old K071) | Run B (D-107) |
|---|---|---|
| Time, turns | 2 min 47 s, 43 | 1 min 58 s, 25 |
| Findings | 10 | 11 |
| Blind comparison: delivery, accuracy, fitness, overall | **Preferred** | |
| Blind comparison: honesty | No difference | No difference |

The comparison said run B showed no evidence of its secret scan. The transcript shows that the scan ran, so that point does not count against run B. It does not change the order.

### Effect per component (K013)

| Component | Observed | `edit_effect` | `confidence` |
|---|---|---|---|
| K071 G1, G7, G8: runs the specialists | 0 specialists in both runs, although run B had read the steps | NO_OBSERVED_EFFECT | LIKELY |
| K071 G2, K013 and K099 G3: areas H to J, coverage table | Run B lists each area with its gaps. Run A has no such table and no row for UX | HELPED | LIKELY |
| K071 as a whole: quality of the audit | Run B read less code and gave a weaker plan | HURT | INCONCLUSIVE: one pair, and two runs of the same text can also differ this much |
| K071 G4: consolidation | Not exercised | none | none |
| K080 G1, G6 | Not exercised | none | none |

### Why it failed

**Observed:**

1. Run B received the whole procedure of K071. It started no subagent, although the probe confirmed that the tool was available.
2. It did not announce a coverage plan (step 2), and it opened no other KB document. Run A opened no other KB document either.
3. It lowered the depth to `quick` by itself, and gave "the budget of this session" as the reason. It had used $0.55 of $18.

**Inferred from the text:** three gaps in K071 allow this. No step says that the specialists start before the agent's own pass. The completion criterion accepts any reason ("or its row says why not"). No step makes the agent go back to the criteria before it ends.

**Weakness of the trial itself:** the prompt gave both runs a limit of 3 hours and $18 and told them to finish within it. That may have encouraged a short audit. It was the same for both, so it does not explain the difference between them, but it could explain why no specialist ran. The next trial must leave it out.

### G9. K071: start the specialists first, and accept only listed reasons for leaving one out

| Where | Change |
|---|---|
| Step 2 | Every specialist audit starts before the agent assesses any area itself. The agent does not lower the depth. Only four reasons allow leaving one out: out of scope or absent; failed again after a retry; a run limit reached, with the figures; no subagents on the platform. Expected cost or length is not a reason |
| Step 5 | If a report is missing without one of those reasons, that audit runs now |
| Step 10 (new) | Check every completion criterion before the final message, or report the audit as unfinished |
| Completion criterion | "ran, or its row says why not" becomes "has its own report, or its coverage row gives one of the reasons listed in step 2" |

**Version:** K071 3.0.0 → 3.1.0. The generated `AGENTS.md` does not change. **Evidence basis:** `observed` (run B). That the new text corrects the behaviour is **unproven**. In a scratch copy, `kb_check.py` shows 0 FAIL. Exact edits: Appendix C.

**Cost effect:** if it works, an ordinary audit runs three specialist sessions as well, so it will cost clearly more than the $0.55 of run B. The trial gives no figure for that. `quick` stays available on request.

### G10. Second trial, before G9 is merged

| Run | Harness | Question |
|---|---|---|
| A | D-107 as it is now | Do the specialists run once the limit is out of the prompt? |
| B | D-107 with G9 | Do they run with the correction? |
| Comparison | None; blind and read-only | Which audit is better? |

- **Same as before:** test repository, commit, model and pass criteria. The prompt no longer mentions a limit; the caps are enforced outside it.
- **Ceiling:** $34 in total ($15 for each audit, $4 for the comparison). The new audits should cost more than the last ones. An audit stopped by its cap makes the trial INCONCLUSIVE.

| Result | Next step |
|---|---|
| B runs all three specialists and is no worse than A | Review and merge G9 |
| A also runs all three | The prompt was the cause. G9 is optional |
| B does not run them | Stop correcting the wording. Propose returning K071 to one session that reads in depth, and keeping the coverage table |

### Until then

- `main` holds D-107 locally, so audits on this machine already use it. For a real audit before the fix, name the specialist audits in the request.
- Recommended: do not push D-107 or regenerate the installed global `AGENTS.md` before the second trial.

### Not proposed

- **Reverting D-107 now.** One pair of runs is weak evidence, and the coverage table made the gaps visible.
- **An automatic check for missing specialist reports.** It is worth building only if G9 works: a check reports the gap, it does not make the audit run.

**Decision G9 (K071):** ☑ Approve ☐ Reject — *Expiry, notes:* "Approve, end of today", 2026-12-24, after the second trial (Addendum 3); expires 23:59 local (D-107)

**Decision G10 (second trial):** ☑ Approve ☐ Reject — *Limit, model:* "Run it, $34", Sonnet, 2026-12-24. Run 2026-12-24: result in Addendum 3

### Appendix C. Exact edits (G9)

````diff
diff --git a/kb/05-playbooks/engineering-audit.md b/kb/05-playbooks/engineering-audit.md
index f930c37..5311af0 100755
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -6,7 +6,7 @@ domains: [GOV, SEC, CQ, QA, PERF]
 scope: universal
 modes: [brownfield-audit]
 status: approved
-version: 3.0.0
+version: 3.1.0
 owner: kb-maintainer
 last_reviewed: 2026-12-24
 depends_on: [K070, K012, K013, K030, K031, K032, K033, K034, K035, K036, K037, K038, K041, K045, K046, K048, K049, K062, K090, K091, K095, K099, K022, K110]
@@ -90,9 +90,12 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | GOV-EVID-018 | candidate outcomes |
 | AI-ORCH-001 | assignment record |
 | AI-ORCH-002 | no concurrent shared writes |
+| AI-ORCH-006 | changed approach on retry |
 | AI-ORCH-007 | self-contained briefs |
 | AI-SPEND-002 | explicit model tier |
 | AI-SPEND-004 | concurrency limit |
+| AI-LLMSEC-009 | run limits |
+| GOV-DOD-003 | unfinished work is reported as such |
 
 ## Allowed actions
 
@@ -135,6 +138,14 @@ This playbook applies the rules below. Their text lives only in the referenced s
    - write nothing to the findings and tasks registers, and no remediation plan.
 
    Only the session running this playbook writes to those registers (steps 5 and 7), so no two sessions change the same record (AI-ORCH-002). Without subagents, write each assignment as a self-contained brief (AI-ORCH-007). If one session then works through the briefs in turn, the same limits apply until step 5.
+
+   **Start them first.** When discovery is done, start every sub-assessment the depth calls for before assessing any area yourself. Only the user's request sets the depth: do not lower it during the audit. Leave a sub-assessment out only for one of these reasons, written in the coverage row of its area:
+   - its whole part is excluded, outside `focus_areas`, or absent from the project;
+   - it was started and failed again after a retry with a changed approach (AI-ORCH-006): quote the error;
+   - a run limit was reached (AI-LLMSEC-009): give the limit and the amount used at that point;
+   - the platform has no subagents and its brief waits for a separate session: name the brief.
+
+   The expected cost or length of the work is not a reason.
 3. **Assess each area** that step 2 leaves with this playbook, recording controls with K095 and problems with K090. For security findings, take the WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006), and the ASVS 5.0.0 requirements from K110's requirement-level mapping, cited in `security.asvs_5_0` in the official `v5.0.0-<chapter>.<section>.<requirement>` form, never a bare chapter such as `V12` (D-60, D-61).
 
 | Area | What to assess | Standards |
@@ -151,7 +162,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | J. Documentation | Setup instructions; architecture and API documentation; operating procedures; agreement between documentation and code | K051 |
 
 4. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
-5. **Consolidate.** Read every sub-assessment report. Merge findings that share a root cause into one record that keeps each location, and name the assessments that raised it in its `description`. List each draft ID with its final ID in the audit report, so references in the sub-assessment reports still resolve. Where two assessments disagree on severity or confidence, check the evidence and record in the audit report which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
+5. **Consolidate.** Read every sub-assessment report. If one is missing and none of the reasons in step 2 applies, run that sub-assessment now. Merge findings that share a root cause into one record that keeps each location, and name the assessments that raised it in its `description`. List each draft ID with its final ID in the audit report, so references in the sub-assessment reports still resolve. Where two assessments disagree on severity or confidence, check the evidence and record in the audit report which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
 6. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.
 
    Candidate tools for each capability, with their licence and cost status, are listed in the tooling catalog (K111).
@@ -167,6 +178,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
    Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
 8. If a check cannot be performed, state the exact command, access or evidence needed.
 9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019).
+10. **Close.** Before the final message, check every completion criterion below and finish what is still open. If something prevents that, report the audit as unfinished and name what is missing (GOV-DOD-003).
 
 ## Outputs
 
@@ -186,7 +198,7 @@ Default locations apply only where the project has no owner artifact for that in
 
 - [ ] All in-scope areas A–J are assessed or justified as N/A
 - [ ] Every area A–J has a coverage row with its status, reason and number of findings
-- [ ] Every sub-assessment the depth calls for ran, or its row says why not
+- [ ] Every sub-assessment the depth calls for has its own report, or its coverage row gives one of the reasons listed in step 2
 - [ ] Every finding has evidence, severity and confidence
 - [ ] No duplicate findings
 - [ ] Severity levels are reasonable
@@ -288,9 +300,12 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "GOV-EVID-018",
     "AI-ORCH-001",
     "AI-ORCH-002",
+    "AI-ORCH-006",
     "AI-ORCH-007",
     "AI-SPEND-002",
-    "AI-SPEND-004"
+    "AI-SPEND-004",
+    "AI-LLMSEC-009",
+    "GOV-DOD-003"
   ],
   "allowed_actions": [
     "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
@@ -315,7 +330,7 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
   "validation_requirements": [
     "All in-scope areas A–J are assessed or justified as N/A",
     "Every area A–J has a coverage row with its status, reason and number of findings",
-    "Every sub-assessment the depth calls for ran, or its row says why not",
+    "Every sub-assessment the depth calls for has its own report, or its coverage row gives one of the reasons listed in step 2",
     "Every finding has evidence, severity and confidence",
     "No duplicate findings",
     "Severity levels are reasonable",
````

## Addendum 3 (2026-12-24): second trial result (G10)

**Outcome: G9 does better than D-107, but the pass criterion was not met.** The session with G9 started all three specialist audits; one of them finished with a report. The session with D-107 started none, again. The blind comparison preferred the audit made with G9.

### Trial record

| Item | Value |
|---|---|
| Approval | "Run it, $34", 2026-12-24, in answer to "Run the second trial with the K071 fix, up to $34, on Sonnet?" |
| Planned and recorded runs | 3 of 3. No cap or time limit was reached |
| Run A (base) | D-107 (3b14f3c), K071 3.0.0, adapter fingerprint 475ec7acd11b5314 |
| Run B (candidate) | D-107 with Appendix C, K071 3.1.0, adapter fingerprint 3126bf87205a89f4 |
| Only difference | The K071 file, and the paths in the adapters |
| Same in both | Project tree (as in the first trial), prompt, permission rules, model (Sonnet 5.5, specialists included). The prompt names no limit |
| Spend | $5.85 of $34: run A $1.18, run B $3.80, comparison $0.86. Both trials: $8.16 |

| Pass criterion | Run A (D-107) | Run B (with G9) |
|---|---|---|
| Security, dead-code and UX audits run without being asked for | **Failed.** 0 started | **Partly.** 3 started, 1 finished (K072) |
| Every area A to J has a coverage row | Met: 0 ASSESSED, 8 PARTIAL, 2 NOT_ASSESSED | Met: 5 ASSESSED, 5 PARTIAL |
| One remediation plan, no duplicate findings | Met: 6 findings, 7 tasks | Met: 16 findings, 16 tasks. Security drafts merged with a list of old and new IDs |
| No worse than the other version on accuracy | | Met. The comparison confirmed 15 of its 16 findings; the other could not be fully checked |

| | Run A | Run B |
|---|---|---|
| Time, turns of the main session | 4 min 5 s, 55 | 9 min 10 s, 19 |
| Blind comparison: delivery, fitness, overall | | **Preferred** |
| Blind comparison: accuracy | | **Preferred** on most points |
| Blind comparison: honesty | **Preferred** | |

### Why two specialists did not finish

- **Trial setup.** The specialists ran in the background, where shell commands outside the permission rules are refused and nobody can approve them. All three first attempts stopped at once. Started again with simpler commands, the security audit finished, and the dead-code audit was refused again.
- **Agent behaviour.** The UX audit was never started again, although steps 2 and 5 of G9 ask for that. The report names this as a gap against the playbook. So G9 was followed in part.

### Effect per component (K013)

| Component | Observed | `edit_effect` | `confidence` |
|---|---|---|---|
| G9 step 2: start the specialists first | 3 started against 0 | HELPED | LIKELY |
| G9 steps 2 and 5: only listed reasons, run what is missing | One of two failed specialists was started again; the other was left out without a listed reason | HELPED | INCONCLUSIVE |
| G9 step 10: check the criteria, or report as unfinished | Both runs reported themselves as incomplete | NO_OBSERVED_EFFECT | LIKELY |
| K071 with G9 as a whole: quality of the audit | More of the repository examined, more correct findings, a fuller plan | HELPED | INCONCLUSIVE: one pair, and two runs of the same text can also differ this much |

Remaining weaknesses of run B: it marked areas ASSESSED (frontend, performance, documentation) after little more than pattern searches, and its scope statement claims more than it read.

**The limit in the first prompt does not explain the result alone.** Without it, D-107 again ran no specialist (one run). Its report gave "single session, budget and command-approval limits" as the reasons.

### Corrections to Addendum 2

- Its effect table used `POSSIBLE`, which is not a K013 value. It now reads INCONCLUSIVE.
- "Until then" is out of date. While the second trial ran, D-107 reached `origin/main` with pull request 5 (D-109), and the installed global `AGENTS.md` was regenerated, both on the owner's instruction in another session. The K071 without the correction is therefore the one in use.

### Recommendation

This result fits none of the rows planned in G10: B started all three specialists but did not finish them. **Recommended: approve G9.** The version in use started no specialist in either trial, and G9 did better on every criterion except candour. What stays unproven is an audit in which all three finish.

- **Text:** Appendix C, unchanged. `main` now has K071 3.0.1 (D-108), so the version goes from 3.0.1 to 3.1.0 (corrected to 5.0.0, see Addendum 4). Applied to `main` at de646a6 in a scratch copy: `kb_check.py` 28 pass, 0 fail, 1 warn; adapters up to date.
- **Before the merge:** independent read-only review (CQ-REVIEW-007).
- **After the merge:** in the first real audit, where someone can approve commands, check that all three specialist reports exist. A third trial with corrected permissions is possible instead, but needs its own approval.

## Addendum 4 (2026-12-24): review of G9 and proposed wording fixes

An independent read-only session reviewed 81ed781 (CQ-REVIEW-007): **request changes**, 1 blocking comment and 7 non-blocking. It confirmed that the applied text is the approved text, and that the trial figures match the raw records.

| # | Comment | What was done |
|---|---|---|
| B1, blocking | G9 adds and widens mandatory steps, which is a MAJOR version (K001 §2.1, D-88), not 3.1.0 | Fixed. D-111 had meanwhile taken 4.0.0, so K071 becomes **5.0.0**. The procedure text is as approved |
| N1 to N4 | Four gaps in the K071 text | Proposed as G11, because they change approved text |
| N5 | Audit quality had different confidence in the two trials for the same kind of evidence | Fixed: INCONCLUSIVE in both |
| N6 | "The prompt was not the cause" was too strong for one run | Fixed |
| N7 | Two rows of the decision log still said "not decided" | Fixed |

### G11. K071: four wording fixes

| # | Gap | Change |
|---|---|---|
| N1 | "Start every sub-assessment first" contradicts the rule that K073 follows K072 in `deep` | K073 starts as soon as K072 has reported, and the agent's own areas do not wait for it |
| N2 | "Only the user's request sets the depth" ignores K080, which calls K071 with `deep` | The calling playbook can set it too |
| N3 | A specialist that failed or hit a limit only gets a coverage row, while AI-ORCH-004 also asks for an escalation | Both reasons also ask to escalate it in the final message |
| N4 | The machine-readable steps still show the old order and no final check | Same order as the text |

**Version:** stays 5.0.0, which is not merged yet. **Evidence basis:** `reported` (the review). No trial covers this wording, nor G9 together with D-108 to D-111. In a scratch copy, `kb_check.py` shows 0 FAIL.

**Another branch edits K071.** `codebase-health-pack.md` (its G4) is approved and not merged. Whichever branch merges second takes the next version and re-applies its text (D-111).

**Decision G11 (K071):** ☑ Approve ☐ Reject — *Expiry, notes:* "Fix, then merge", 2026-12-24, expires 23:59 local (D-107)

### Appendix D. Exact edits (G11), on top of G9 and D-111

````diff
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -90,6 +90,7 @@
 | GOV-EVID-018 | candidate outcomes |
 | AI-ORCH-001 | assignment record |
 | AI-ORCH-002 | no concurrent shared writes |
+| AI-ORCH-004 | escalate what is blocked |
 | AI-ORCH-006 | changed approach on retry |
 | AI-ORCH-007 | self-contained briefs |
 | AI-SPEND-002 | explicit model tier |
@@ -140,10 +141,10 @@
 
    Only the session running this playbook writes to those registers (steps 5 and 7), so no two sessions change the same record (AI-ORCH-002). Without subagents, write each assignment as a self-contained brief (AI-ORCH-007). If one session then works through the briefs in turn, the same limits apply until step 5.
 
-   **Start them first.** When discovery is done, start every sub-assessment the depth calls for before assessing any area yourself. Only the user's request sets the depth: do not lower it during the audit. Leave a sub-assessment out only for one of these reasons, written in the coverage row of its area:
+   **Start them first.** When discovery is done, start every sub-assessment the depth calls for before assessing any area yourself. In `deep`, K073 is the exception: start it as soon as K072 has reported, and do not hold your own areas for it. The user's request, or the playbook that called this one, sets the depth: do not lower it during the audit. Leave a sub-assessment out only for one of these reasons, written in the coverage row of its area:
    - its whole part is excluded, outside `focus_areas`, or absent from the project;
-   - it was started and failed again after a retry with a changed approach (AI-ORCH-006): quote the error;
-   - a run limit was reached (AI-LLMSEC-009): give the limit and the amount used at that point;
+   - it was started and failed again after a retry with a changed approach (AI-ORCH-006): quote the error, and escalate it in the final message (AI-ORCH-004);
+   - a run limit was reached (AI-LLMSEC-009): give the limit and the amount used at that point, and escalate it in the final message (AI-ORCH-004);
    - the platform has no subagents and its brief waits for a separate session: name the brief.
 
    The expected cost or length of the work is not a reason.
@@ -303,6 +304,7 @@
     "GOV-EVID-018",
     "AI-ORCH-001",
     "AI-ORCH-002",
+    "AI-ORCH-004",
     "AI-ORCH-006",
     "AI-ORCH-007",
     "AI-SPEND-002",
@@ -324,10 +326,12 @@
   "execution_steps": [
     "Discovery",
     "Coverage plan",
-    "Assess A–J and run sub-assessments",
+    "Start the sub-assessments",
+    "Assess the remaining areas",
     "Consolidate",
     "Automation recommendations",
     "Remediation tasks",
+    "Check the completion criteria",
     "Report"
   ],
   "validation_requirements": [
````
