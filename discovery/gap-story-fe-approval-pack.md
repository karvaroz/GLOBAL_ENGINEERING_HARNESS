# GAP-STORY and GAP-FE — Approval Pack

**Prepared:** 2026-11-18 · **Input:** D-56 (Part B of `licence-policy-and-gaps-pack.md` §B.2: GAP-STORY option a, GAP-FE option b now) · **Decision ID if approved:** next free ID (D-57 and D-58 are proposed in other packs) · **Approver:** the KB owner named in the decision log · **Outcome:** pending

Two small changes. GAP-STORY adds optional use-case fields to the requirement record (K093) and one SHOULD rule in K020. GAP-FE adds one rule to K042: frontend architecture decisions are recorded as ADRs. Neither invents a value. The project still sets its own flows, roles and budgets.

Nothing below is applied yet. No file in `kb/` has changed.

## What the sources say

| Source | Section | Wording | Used for |
|---|---|---|---|
| D07 `# MASTER PROMPT — REQUIREMENTS TO C.txt` | §2 Requirements traceability matrix | "User type or role", "Expected behavior", "Preconditions" | Already K093 fields (`roles`, `expected_behavior`, `preconditions`); reused, not duplicated |
| D07 | §4 User journey and end-to-end testing | "Identify every user type and create realistic end-to-end scenarios." "Error and recovery scenarios." "Test complete workflows from beginning to end, not just isolated screens or API calls." "Include expected outcomes at every important step." | `main_flow` with `expected_outcome` per step; `alternate_flows` for error and recovery; `journey_refs` |
| D07 | §13 Required deliverables, item 4 | "`user-journeys.md` — End-to-end user workflows." | Where the journeys that `journey_refs` names live |
| D08 `# ROLE Senior Application Security.txt` | §3 Security audit scope, A06 Insecure Design | "Business logic vulnerabilities." "Abuse cases." "Sensitive workflows." | `abuse_cases` |
| D13 `# UNIVERSAL UXUI & USER EXPERIENCE.txt` | §3 Discovery first | "Identify application modules, screens, user roles, and workflows." "Do not invent application functionality, business rules, user roles, or technical architecture." | REQ-ENG-009 scope and its "do not invent" clause; FE-ENG-002 brownfield clause |
| D10 `# UNIVERSAL ENGINEERING EXCELLENCE.txt` | §2 Software architecture and system design | Review list: "Frontend architecture.", "State management." Then: "Create architecture diagrams and Architecture Decision Records (ADRs) for important decisions." | FE-ENG-002 topics and the ADR requirement |
| D10 | §7 Performance engineering | "Frontend loading times.", "Asset sizes.", "Rendering performance." | Performance budgets as an FE-ENG-002 topic |
| D10 | §16 Engineering rules, items 3 and 10 | "Do not invent requirements or architecture." "Document important architectural decisions." | FE-ENG-002 |
| D07 | §9 Non-functional testing | "Do not invent performance targets. Extract documented thresholds where available and mark missing targets as requiring clarification." | Budgets: sourced target or "requiring clarification" |
| D03 `UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT.txt` | §5 | "Large frontend bundles." | Budget topic (already in K042 sources) |

**What the sources do not give.** No source has a user-story sentence, a use-case template, INVEST criteria, story splitting or sizing. No source names a rendering model, state library, routing scheme or budget number. So both rules are `origin: new`. The field names are new; their descriptions reuse D07 and D08 wording.

---

## Part 1 — GAP-STORY

### S1 — Optional use-case fields on K093

K093 already has `roles`, `preconditions`, `expected_behavior` and `business_objective`. The new fields reuse them instead of adding `actor` or a second `preconditions`. Every new field is optional, so every existing record and fixture stays valid.

| Field | Type | Says |
|---|---|---|
| `goal` | string, non-empty | What the user role wants to achieve |
| `main_flow` | array of flow steps, at least 1 | The normal steps from start to end |
| `alternate_flows` | array of `{condition, steps}` | Other paths, including error and recovery; needs `main_flow` |
| `abuse_cases` | array of strings | How the flow could be misused |
| `journey_refs` | array of strings | Journeys in the project's journey catalogue that cover this flow |

A **flow step** is `{step, expected_outcome?}`. `step` is required. `expected_outcome` follows D07 §4 ("expected outcomes at every important step").

One structural check is added: `alternate_flows` requires `main_flow` (`dependentRequired`). An alternate path has nothing to branch from otherwise.

**Draft change to `kb/tools/build/gen_w1_schemas.py`** (K093 block, after line 179):

```python
# K093 requirement
flow_step = {"type": "object", "additionalProperties": False, "required": ["step"],
             "description": "One step of a use-case flow; D07 §4: expected outcomes at every important step",
             "properties": {"step": str_, "expected_outcome": {"type": "string", "minLength": 1}}}
S("requirement.schema.json", "K093", "Requirement",
  "Requirement record (union of D02 §2 and D07 §2), with optional use-case fields (D07 §4, D08 §3 A06; REQ-ENG-009). Priority per D-01c.",
  ["D02 §2", "D07 §2", "D07 §4", "D08 §3 A06"],
  {  # ... all existing properties unchanged ...
   "goal": {"type": "string", "minLength": 1,
            "description": "Use case (REQ-ENG-009): what the user role wants to achieve. The roles are in `roles`; the business reason is in `business_objective`"},
   "main_flow": {**arr(flow_step, 1),
                 "description": "Use case (REQ-ENG-009): the normal steps from start to end (D07 §4)"},
   "alternate_flows": {**arr({"type": "object", "additionalProperties": False, "required": ["condition", "steps"],
                              "properties": {"condition": str_, "steps": arr(flow_step, 1)}}),
                       "description": "Use case (REQ-ENG-009): other paths, including error and recovery (D07 §4); each starts from a condition"},
   "abuse_cases": {**arr(str_),
                   "description": "Use case (REQ-ENG-009): how the flow could be misused (D08 §3 A06); feeds SEC-TM-003, SEC-BIZ-001 and REQ-AC-006"},
   "journey_refs": {**arr(str_),
                    "description": "Use case (REQ-ENG-009): IDs of journeys in the project's journey catalogue that cover this flow (QA-JRN-001)"}},
  ["id", "name", "description", "priority", "work_status"],
  {"dependentRequired": {"alternate_flows": ["main_flow"]},
   "allOf": [  # ... existing allOf entries unchanged ...
            ]})
```

The `required` list does not change. No new `$def` is added to `common.defs`.

**Expected output in `requirement.schema.json`** (excerpt):

```json
"main_flow": {
  "type": "array",
  "items": {
    "type": "object",
    "additionalProperties": false,
    "required": ["step"],
    "description": "One step of a use-case flow; D07 §4: expected outcomes at every important step",
    "properties": {
      "step": {"type": "string", "minLength": 1},
      "expected_outcome": {"type": "string", "minLength": 1}
    }
  },
  "minItems": 1,
  "description": "Use case (REQ-ENG-009): the normal steps from start to end (D07 §4)"
},
"dependentRequired": {"alternate_flows": ["main_flow"]}
```

**Choices made for you:**
- **Flat fields, not a nested `use_case` object.** They sit next to `roles` and `preconditions`, which they use.
- **No `actor` field.** `roles` already holds "User type or role" (D07 §2).
- **No `postconditions` field.** The last step's `expected_outcome` states the end state. No source names postconditions.
- **`journey_refs` is free text, not a `JRN-` pattern.** The KB defines no journey ID format, and the project's journey catalogue owns its IDs (GOV-SSOT-002). This matches `source_ref`.

**Decision:** ☑ Approve ☐ Approve with a nested `use_case` object ☐ Approve with a `JRN-` ID pattern ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### S2 — Fixtures

**Draft addition to `kb/tools/build/gen_fixtures.py`** (after the existing requirement fixtures, line 89):

```python
uc = {"roles": ["customer"], "preconditions": ["The customer is signed in", "The customer has at least one order"],
      "goal": "See the status of my own orders",
      "main_flow": [{"step": "Open the orders page", "expected_outcome": "Only the customer's own orders are listed"},
                    {"step": "Open one order", "expected_outcome": "The order details and status are shown"}],
      "alternate_flows": [{"condition": "The customer has no orders",
                           "steps": [{"step": "Open the orders page", "expected_outcome": "An empty state says there are no orders"}]}],
      "abuse_cases": ["Change the order ID in the URL to read another customer's order"],
      "journey_refs": ["JRN-ORDERS-01"]}
W('requirement', 'valid-use-case', {**req, **uc})
W('requirement', 'invalid-alternate-flow-without-main-flow', {**req, **{k: v for k, v in uc.items() if k != 'main_flow'}})
```

| Fixture | Expected | Tests |
|---|---|---|
| `valid-use-case.json` | valid | All five new fields together with the existing ones |
| `invalid-alternate-flow-without-main-flow.json` | invalid | `dependentRequired`: an alternate flow needs a main flow |

The ten existing requirement fixtures are unchanged. `valid.json` has none of the new fields and must stay valid; that is the check that old records still pass.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### S3 — K020 text change

**Replace** the paragraph in K020 §Purpose (line 40):

> **Open gap — user stories and use cases (GAP-STORY).** No story or use-case format is defined yet. Until one is, record requirements with K093 and describe user flows as journeys (QA-JRN-001).

**with:**

> **Use cases (GAP-STORY).** A requirement can carry a use case in its K093 record: the roles involved (`roles`), `preconditions`, `goal`, `main_flow`, `alternate_flows`, `abuse_cases` and `journey_refs`. REQ-ENG-009 says when to fill them. The KB has no separate user-story format. A story sentence ("as a role, I want a goal, so that a business objective") can be read from `roles`, `goal` and `business_objective`. Splitting follows REQ-ENG-006 (one requirement per statement).

**Add** one row to the "Rules that apply here" table:

| Rule | Topic |
|---|---|
| QA-JRN-001 | End-to-end journeys per user type; use cases link to them in `journey_refs` |

**Front matter:** `sources` adds `D07 §4`, `D08 §3 A06`, `D13 §3`, `discovery/missing-coverage.md GAP-STORY`; `related` adds `K039` (threat modeling, for abuse cases); `last_reviewed` set to the approval date.

### S4 — Rule: REQ-ENG-009 · SHOULD (K020, after REQ-ENG-008)

A rule is needed. Without one the fields are optional with nothing saying when to use them. REQ-ENG-002 is not extended: adding fields to its MUST list would change an obligation (MAJOR) and make the fields mandatory "where the information exists".

> ### REQ-ENG-009 · SHOULD
>
> When a requirement describes how a user role interacts with the system, record it as a use case in its K093 record: the goal, the main flow from start to end with the expected outcome at each important step, the alternate flows (including error and recovery), the abuse cases, and the journeys that cover it. Take the content from the requirement's sources. Do not invent roles, steps or business rules (GOV-PRIN-002). Record a missing part as an outstanding question.
>
> - **Concepts:** C271, C200, C129
> - **Sources:** D07§4; D07§2; D08§3 A06; D13§3; missing-coverage.md GAP-STORY; decision-log D-56
> - **Origin:** new
> - **Status:** draft
> - **Verification:** Requirements review: each requirement that describes a user interaction has the use-case fields, or an outstanding question for each missing part. Schema validation of the fields (K093).
> - **Enforceability:** E-JUDG
> - **Checks:** CHK-SCHEMA-VALID
> - **Note:** Use-case shape (GAP-STORY). The fields are optional in K093, so existing records stay valid. Abuse cases feed threat modeling (SEC-TM-003) and edge-case design (REQ-AC-006); journeys are tested under QA-JRN-001. Approval line added on approval.

**Choice made for you:** SHOULD, not MUST. Not every requirement is a user interaction, and no source asks for use cases. CHK-SCHEMA-VALID checks the shape only; whether a requirement needs a use case is judgement.

**Decision:** ☑ Approve as SHOULD (K020 1.1.0) ☐ Approve as MUST (K020 2.0.0) ☐ No rule; fields and text only (K020 1.0.1) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### S5 — Gap register status

| Option | Register row |
|---|---|
| **a (recommended)** | Closed: K093 use-case fields and REQ-ENG-009. No story sentence format by design (none in the sources; it can be read from the fields). Splitting is covered by REQ-ENG-006; sizing by K093 `effort` |
| b | Partly open: story splitting and sizing |

**Decision:** ☑ a ☐ b — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

---

## Part 2 — GAP-FE

### F1 — Rule: FE-ENG-002 · MUST (K042, after FE-ENG-001)

**ID:** the FE family has one rule, FE-ENG-001. No FE-ENG-002 appears anywhere in `kb/` or `discovery/`, so FE-ENG-002 is the next free ID. (The taxonomy lists FE-ARCH and FE-STATE as subdomains, but no rule uses them; this rule stays in FE-ENG with FE-ENG-001.)

> ### FE-ENG-002 · MUST
>
> Record the project's frontend architecture decisions as ADRs (K023, template K098). Cover each of these:
>
> - the rendering model: client-side, server-side, static or mixed, and where the server/client boundary lies;
> - state management: which state lives where, and what owns it;
> - routing;
> - data fetching and client-side caching;
> - performance budgets.
>
> A budget states its target and where the target comes from (REQ-ENG-007). A missing target is recorded as requiring clarification, never invented (QA-NFR-001). In an existing codebase, record the decisions as found in the code, with evidence; a decision that is unclear or inconsistent is an open question (ARC-ADR-005). A topic that does not apply is marked NOT_APPLICABLE in the decisions index with a reason (GOV-PRIN-007). A project with no user-facing frontend marks this rule NOT_APPLICABLE.
>
> - **Concepts:** C023
> - **Sources:** D10§2; D10§16; D10§7; D07§9; D03§5; D13§3; missing-coverage.md GAP-BE / GAP-FE; decision-log D-56
> - **Origin:** new
> - **Status:** draft
> - **Verification:** The decisions index has an ADR, an open question or a NOT_APPLICABLE entry for each of the five topics. Each budget ADR names its target's source or says it requires clarification.
> - **Enforceability:** E-STRUCT
> - **Checks:** —
> - **Note:** Frontend architecture (GAP-FE). Applies ARC-ADR-001 to frontend topics; when an ADR is needed, its fields and lifecycle stay in K023 (ARC-ADR-001…004). The sources name the topics (D10 §2, §7) and ask for ADRs (D10 §2, §16), but prescribe no choice. Framework specifics come from technology profiles (the Next.js profile in the backlog). Approval line added on approval.

**Choices made for you:**
- **MUST, not SHOULD.** It applies ARC-ADR-001 (a MUST) to topics that already meet its threshold: these decisions "set a pattern the rest of the codebase must follow" and "would be costly to reverse". It is the same reasoning as QA-STRAT-010 in the GAP-DB / GAP-TEST pack.
- **One rule, one home.** It does not restate ADR fields or statuses. It lists the topics and the budget-sourcing condition only.
- **No count of ADRs.** One ADR can cover several topics. The project decides.
- **Brownfield records what is there.** D10 §16 item 3 and D13 §3 forbid inventing architecture, so an audit records existing decisions with evidence. They stay Proposed until a human accepts them (ARC-ADR-003).

**Decision:** ☑ Approve ☐ Approve as SHOULD (K042 1.1.0) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### F2 — Where it goes, and the K042 text change

| Change | Where in K042 |
|---|---|
| FE-ENG-002 added after FE-ENG-001 | `## Rules` |
| New row: "Frontend architecture decisions: rendering model, state, routing, data fetching, budgets \| FE-ENG-002, recorded as ADRs (K023)" | "Where frontend concerns live" table |
| Purpose: "plus the one assessment the sources state for frontend code itself" becomes "plus the assessment the sources state for frontend code (FE-ENG-001) and the rule for recording frontend architecture decisions (FE-ENG-002)" | `## Purpose` |
| "Gaps (not yet covered)" replaced by the text below | `## Gaps` |
| `depends_on` adds `K023` (lifecycle before standard, so layer order holds; K030 already does this); `related` adds `K098`; `sources` adds `D10 §2`, `D10 §16`; `last_reviewed` set | Front matter |

**Replacement for the K042 "Gaps" section**, if F3 option a is chosen:

> ## Frontend architecture (GAP-FE)
>
> The sources name frontend architecture, state management and performance as things to review (D10 §2, §7) but prescribe no choice. The KB does not prescribe one either. The project records its decisions as ADRs (FE-ENG-002). Budgets come only from documented project thresholds (QA-NFR-001). Framework-specific guidance belongs in technology profiles (K061).

### F3 — Gap register status

| Option | Register row |
|---|---|
| **a (recommended)** | Closed: K042 FE-ENG-002 (decisions are project-set, recorded as ADRs). Framework specifics per profile, as for GAP-CODE |
| b | Partly open until the Next.js profile is written |

**Decision:** ☑ a ☐ b — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

---

## Version changes (K001 §2.1)

| Item | Now | After | Why |
|---|---|---|---|
| K020 Requirements Engineering | 1.0.0 | **1.1.0** | New SHOULD rule (REQ-ENG-009). As MUST: 2.0.0. With no rule (text only): 1.0.1 |
| K042 Frontend Engineering | 1.0.0 | **2.0.0** | New MUST rule (FE-ENG-002). As SHOULD: 1.1.0 |
| K093 requirement schema | — | — | Schemas carry no per-file version (K001 §2.1). The approving decision is the schema review for this change, as D-54 O3 was for K087. K093 is already in `SCHEMAS_REVIEWED`, so `kb_check.py` needs no change |
| KB release | 1.0.0 | 1.0.0 | No rule sets release numbers after 1.0.0. D-54 left the release at 1.0.0 when K037 went to 2.0.0; this pack does the same |

Both documents stay `approved`: the new rules are approved in the same change (D-53 criterion 1).

## Other changes, made when approved

| # | Change | Where |
|---|---|---|
| O1 | Regenerate the schema and fixtures (S1, S2) and run `kb_check.py`; the 10 existing requirement fixtures must give the same result | `kb/06-schemas/requirement.schema.json`, `kb/tools/fixtures/requirement/` |
| O2 | GAP-STORY and GAP-FE rows per S5 and F3; the Next.js backlog row keeps "framework specifics" but drops "frontend architecture (GAP-FE)" as a gap | `discovery/gap-register.md` |
| O3 | Concept dispositions: C200 and C129 also map to REQ-ENG-009; C023 also maps to FE-ENG-002, if the register tracks secondary mappings | `discovery/concept-register.csv` or its disposition file |
| O4 | Adapters regenerated if the rule index changes | `dist/adapters/` |
| O5 | No playbook change. K077 lists REQ-ENG-001…004 only; K079 (UX audit) cites K042 as a document, not by rule | — |

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

## Effort

| Item | Effort | Work |
|---|---|---|
| GAP-STORY | **S–M** | Generator edit, 2 fixtures, K020 text and rule, register row, checks run |
| GAP-FE | **S** | One rule and three text edits in K042, register row |

## Summary of decisions

| # | Decision | Recommended |
|---|---|---|
| S1 | Use-case fields on K093 | Approve: flat fields, reuse `roles` and `preconditions`, free-text `journey_refs` |
| S2 | Fixtures | Approve |
| S4 | REQ-ENG-009 grade | SHOULD (K020 1.1.0) |
| S5 | GAP-STORY register status | a: closed |
| F1 | FE-ENG-002 grade | MUST (K042 2.0.0) |
| F3 | GAP-FE register status | a: closed, framework specifics per profile |
| O | Other changes | Approve |

## Not in this pack

- **A user-story sentence template, INVEST criteria, story splitting and sizing.** None is in the sources.
- **Concrete frontend choices or budget numbers.** D07 §9 and D10 §16 forbid inventing them.
- **The Next.js profile.** It is counted in its own pack (effort L).
- **A K013 journey ID vocabulary.** Not needed while `journey_refs` is free text.
