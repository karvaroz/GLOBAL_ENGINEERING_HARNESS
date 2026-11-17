# W7 Batch 1 (K027, K098, K100, check modes, first waiver) Approval Pack

**Prepared:** 2026-11-17 · **Applies to:** working tree on top of commit `bab4e24` · **Approver:** Karina Vargas Rios · **Outcome:** approved on 2026-11-17 (decision-log D-40); gap selection (W5) still open

Rule text is copied verbatim from `kb/` by script. Same format as the earlier packs: new content first, then rules from your decisions, then rules from your source prompts.

## Summary

| Part | What | Count | Effort |
|---|---|---|---|
| A | **New content** — not in your source prompts | 6 | Read each |
| B | **Decision rules** | 0 | Check each matches your decision |
| C | **Source rules** | 0 | Skim; bulk approve |
| | **Total** | **6** | 5 MUST, 1 SHOULD, 0 MAY |

| K-ID | Document | Rules |
|---|---|---|
| K027 | [Incident Response](../kb/02-lifecycle/incident-response.md) | 6 |

## W7 scope of this batch

| Item | What | State |
|---|---|---|
| K027 | Incident response (6 rules, all new: Part A below) | Drafted |
| W1 | K098 ADR template and the `adr_status` vocabulary (PROPOSED, ACCEPTED, REJECTED, SUPERSEDED, DEPRECATED) | Drafted; adds a section to K013 |
| W2 | K100 check catalog: every check's current mode, and the proposed modes below | Drafted |
| W3 | Move 7 harness-output checks to blocking | Proposed in K100 |
| W4 | First waiver, WVR-001, plus a clarifying Note on GOV-EXC-005 (meets W7's exit criterion "exceptions process exercised at least once") | **Granted (D-40)** |
| W5 | Gap register: 15 closed, 9 partly open, 5 open | For your choice of what to fill next |

## W1 — K098 ADR template and `adr_status`

[adr.template.md](../kb/06-schemas/adr.template.md) gives the shape of an ADR. Its fields come from ARC-ADR-002 and its lifecycle from ARC-ADR-003; it adds no rules. The new `adr_status` vocabulary (deferred in D-37 until K098 existed) is generated into `vocabularies.json` and `common.defs`, and documented in K013.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## W2, W3 — K100 check catalog and blocking proposals

[check-catalog.md](../kb/07-checks/check-catalog.md) lists all 17 KB checks, 12 harness-output checks and 23 project checks. For each it gives the rule, the implementation, the current mode, a proposed mode, and the condition for blocking.

**Proposed changes of mode:**

| Check | From | To | Basis |
|---|---|---|---|
| CHK-SCHEMA-VALID, CHK-VOCAB-VALID, CHK-EVIDENCE-REQUIRED, CHK-NA-JUSTIFIED, CHK-TASK-COMPLETE, CHK-FINDING-DISPOSITION, CHK-NO-SECRETS-IN-OUTPUTS | Report-only | **Blocking** (`check_outputs.py --strict` in harness runs) | W6 pilot: 67 records, 0 failures, 0 false positives |
| CHK-KB-SCHEMA-SAMPLES | Report-only | **Blocking where jsonschema is installed** | Fixtures already pass on Windows (W1 log) |
| CHK-LINT-FORMAT-TYPES, CHK-BUILD, CHK-TESTS-CRITICAL | Report-only | **Follow the project's own CI mode** | These mirror the project's own checks |

**Everything else stays report-only.** That includes the four output checks the pilot couldn't exercise (test claims, traceability, approval references, verifier independence) and every project check graded on only one repository. Each has a stated condition for becoming blocking.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## W4 — First waiver (granted, D-40)

**Case:** Gitleaks flags `kb/tools/build/gen_w3_playbooks.py` line 634 as a "generic API key". It is a false positive: the match is a rule ID followed by its topic text in a playbook definition, not a credential. Suppressing it needs a waiver (GOV-EXC-002).

**Proposed record** `discovery/registers/waivers/WVR-001.json`:

```json
{
  "id": "WVR-001",
  "rule_ids": ["SEC-SECRETS-001"],
  "scope": ["kb/tools/build/gen_w3_playbooks.py:generic-api-key:634"],
  "justification": "Gitleaks generic-api-key false positive: the matched text is a rule ID and topic string, not a credential. Verified by reading the line on 2026-11-17.",
  "risk_accepted": "A real secret added at this exact fingerprint would not be reported. Mitigated by the fingerprint being line-specific: any change to the line produces a new fingerprint that is scanned.",
  "approver": "Karina Vargas Rios",
  "granted_at": "2026-11-17",
  "expires_at": "2027-05-17",
  "review_at": "2027-02-17"
}
```

**Suppression** in a new `.gitleaksignore`: `kb/tools/build/gen_w3_playbooks.py:generic-api-key:634  # WVR-001`

**Clarifying Note on GOV-EXC-005** (rule text unchanged): "A scanner finding verified as containing no secret is not an exposure. Suppressing it is allowed with a waiver under GOV-EXC-002 that records the verification; GOV-EXC-005 still forbids waiving a real secret." Without this Note, GOV-EXC-002 (a suppression needs a waiver) and GOV-EXC-005 (no waiver for secrets) seem to contradict each other for false positives.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## W5 — Gap register

[gap-register.md](gap-register.md) shows that 15 of the 29 gap IDs are closed, 9 are partly open (each with what remains), and 5 are open: user stories, frontend architecture, technical debt, internationalisation, and coding conventions (stack profiles).

**Choose what W7 fills next** (tick any):
- ☐ GAP-DEBT technical debt (classification, prioritization, review cadence)
- ☐ GAP-STORY user stories and use cases
- ☐ GAP-SECREQ ASVS level selection per project
- ☐ GAP-SUPPLY / GAP-DEPS SBOM, provenance, dependency update policy
- ☐ GAP-FE frontend architecture
- ☐ Accept the rest as open and move to W8


## How approvals are applied

Approved rules get `Status: approved` in `kb/`; origin-new rules also name the approver in their Note. The approval is logged as D-40. Or reply in chat, e.g. "approve everything".

---
## Part A — New content

### K027 — [Incident Response](../kb/02-lifecycle/incident-response.md)

#### OBS-IR-001 · MUST

> Keep an incident response procedure in the project's owner artifact (GOV-SSOT-002), or in `docs/engineering/incident-response.md` if none exists. It states: how an incident is declared and by whom; the incident lead role; how severity is assigned (K013 severity); communication channels and who must be informed at each severity; escalation contacts; and where the incident record is kept.

- **Based on:** D10§13; D11§8; missing-coverage.md GAP-IR

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-IR-002 · MUST

> Record each incident as it happens: when it was detected and how, its severity, a timeline of decisions and actions with who took them and when, and the evidence collected. Do not delete or alter logs, data or other evidence while the incident is open.

- **Based on:** missing-coverage.md GAP-IR

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-IR-003 · MUST

> An incident does not suspend the approval gates. An agent proposes containment and recovery actions, but takes an action on a production system only with the explicit human authorization that K011 requires (GOV-AUTH-006, GOV-AUTH-007). Rollback follows the release's rollback plan (REL-DEPLOY-004).

- **Based on:** missing-coverage.md GAP-IR; decision-log D-19

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-IR-004 · MUST

> When an incident exposes a secret, rotate it and record the rotation. When it may affect personal data, record which categories and records may be affected (PRIV-DATA-002) and inform the project's owners, who decide on any notification obligations (PRIV-DATA-006).

- **Based on:** missing-coverage.md GAP-IR; missing-coverage.md GAP-PRIV

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-IR-005 · MUST

> After every Critical or High incident, hold a blameless post-incident review. Record the impact, the timeline, the root cause, what worked, what did not, and follow-up actions. Each follow-up action becomes a task (K091) with an owner, and each defect found becomes a finding (K090).

- **Based on:** missing-coverage.md GAP-IR

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-IR-006 · SHOULD

> Exercise the procedure periodically, for example with a walk-through of a realistic scenario, and update it with what the exercise shows. Record the date of the last exercise in the procedure.

- **Based on:** missing-coverage.md GAP-IR

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---
## Part B — Rules derived from your decisions

---
## Part C — Rules restated from the source prompts

**Bulk decision:** ☐ Approve all Part C rules except: ______________________

---
## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| Parts A–C decided | ☑ |
