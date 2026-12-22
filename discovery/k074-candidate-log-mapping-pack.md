# K074 Master Table as Candidate Log (GOV-EVID-018) — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the K074 candidate list mapping"), following the D-89 independent review (comment 3) · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1 and G2, and applied

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The D-89 independent review (comment 3) found that K074 now has two candidate lists with different values, and no trial ran. The two lists are:
- its own master table, which records every candidate with a K013 `disposition` and requires 100% coverage;
- a K099 T11 log with `candidate_outcome` values, which K074 now inherits through T2 item 13 (D-89).

## 1. The problem

- K074's outputs are "K099 T2 + master table" (dead-code-and-wiring-audit.md:148). Since D-89, T2 includes item 13, the T11 candidate log, so a K074 report would list every candidate twice: once with `disposition` and once with `candidate_outcome`.
- Two lists of the same items break single ownership (GOV-SSOT-002) and can drift apart.
- K074's master table already does what GOV-EVID-018 asks: every candidate is investigated (completion criterion "100% disposition coverage") and classified. What it lacks is a stated mapping to `candidate_outcome`, and a place in each row for the reference the outcome needs.

## 2. Proposed edits

### G1 — K074: the master table is the candidate log

**New subsection, at the end of "D. Classify":**

> **Candidate log (GOV-EVID-018).** The master table is this playbook's candidate log (K099 T11). T2 item 13 points to it, and no separate T11 table is written. Each `disposition` maps to one `candidate_outcome` (K013):
>
> | `disposition` | `candidate_outcome` | Outcome reference in the row |
> |---|---|---|
> | CONNECTED | RULED_OUT | The verified connection: the caller, consumer or workflow step found in step B, with its location |
> | MANUAL | RULED_OUT | Where the intended manual or external use is documented (step E) |
> | MISSING_UI, MISSING_CALLER, MISSING_WORKER, INCOMPLETE, DUPLICATE, OBSOLETE, DEAD | FINDING | The finding ID (K090, `dead_code` extension) |
> | UNCLEAR | FINDING | The finding ID; its confidence is LIKELY, INCONCLUSIVE or UNVERIFIED, and it names the evidence that would settle it (GOV-EVID-018) |
>
> Every candidate is investigated (completion criteria), so K074 has no OUT_OF_SCOPE or HANDED_OFF rows unless the user's `candidates` input or scope excludes some. An excluded candidate gets a row with that outcome and no `disposition`.

**Master table:** add a column, `Outcome reference`, after `Confidence`. It holds the reference from the mapping above.

**Outputs table:** the format "K099 T2 + master table" becomes "K099 T2, with the master table as its candidate log (T11)".

### G2 — K099 T11: one sentence for playbooks with their own register

Append to T11, after "A candidate never leaves the log without an outcome.":

> A playbook whose own register already lists every candidate with an outcome (K074's master table) uses that register as its candidate log. It states how its values map to `candidate_outcome` and does not write a second list.

## 3. Version effect (K001 §2.1, as amended by D-88)

| Document | Change | Effect |
|---|---|---|
| K074 | A new subsection and a master-table column. No procedure step is added: the duty to give each candidate an outcome comes from GOV-EVID-018 (K012), and this replaces a second list with a mapping | 1.0.0 → **1.1.0** (MINOR) |
| K099 | One clarifying sentence in T11, no new obligation | 1.3.0 → **1.3.1** (PATCH) |

If the reviewer or the owner reads the new column as a widened mandatory step (D-88), K074 becomes 2.0.0 instead.

## 4. Not proposed

- **Changing K013 `disposition` or `candidate_outcome`.** The mapping needs no new values.
- **K079 (UX audit).** GOV-EVID-018 covers security and defect candidates, so whether UX observations count is a separate question.
- **The OUT_OF_SCOPE mismatch with K075** and **a check comparing `severity_if_proven` with `severity`.** These are the other two open D-89 items, each a separate change.

## Decision

**Decision (D-NEXT), G1 and G2 together:**
☑ Approve ☐ Approve with K074 as MAJOR (2.0.0) ☐ Reject — *Notes:* Approved by the owner on 2026-12-22 ("Approve, end of today").
