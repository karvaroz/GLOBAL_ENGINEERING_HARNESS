# Two Unclear Points in the New Texts (Approval Pack)

**Prepared:** 2026-12-31 · **Request:** "Draft them", in answer to "Shall I draft texts for the two unclear points the reviewer found?" · **Applies to:** `main` at `dd6308c` · **Input:** the review of TASK-ENF-042 (D-148) · **Approver:** the KB maintainer · **Outcome:** all texts approved on 2026-12-31, until 2027-01-31 (APR-ENF-045); applied by TASK-ENF-043 (D-149)

This document itself changes no rule, program or task; TASK-ENF-043 applies the texts. Quoted texts are the wording; everything else explains it.

## 1. In short

D-148 changed two rules. The reviewer found nothing that blocks them, but two points that someone could use or misread:

1. **"No breach" instead of "does not apply".** For a sign-in or legal rule, a reviewer needs the owner to say that the rule does not apply, but not to say that there is no breach. A reviewer could choose the second answer and leave the owner out.
2. **"No run of the check can count here".** The owner may then accept a reviewer's answer instead. The text does not say who claims this, that the reason is recorded, or that a run which is only missing is no reason.

No project is connected, and the command does not follow these texts yet (TASK-ENF-028). It is easier to settle this before it is built.

## 2. Decisions

| # | Decision | Effect | Recommended |
|---|---|---|---|
| W1 | GOV-DOD-010: "no breach" needs evidence, and "the rule does not apply" is never given as "no breach". A check that serves several rules gets an answer for each | Stricter | Approve |
| W2 | GOV-EXC-008: the reviewer says why no run can count, the owner's record names the reason, and a missing run is no reason | Stricter | Approve |
| W3 | TASK-ENF-028: one acceptance criterion corrected, one added | Does not approve building that task | Approve with W1 and W2 |

W1 and W2 can be decided one by one. W3 then covers only what was approved.

**Another way for W1:** the owner also confirms every "no breach" on a sign-in or legal rule. That closes the gap completely, but the owner would then be asked about every false alarm of the seven checks behind the five rules concerned (GOV-AUTH-012, SEC-TM-009, 010 and 011, LEGAL-OBL-001). Not recommended: many small questions make each answer less careful. The price of the recommended way: a reviewer can still give the wrong answer, and only its evidence shows that.

## 3. The texts

### W1. GOV-DOD-010, "Findings of a check that only reports"

**Today:**

> The answer is one of three, with its reason: it is a breach (FAILED); it is none (PASSED); or the rule does not apply (NOT_APPLICABLE, given for each rule that the rule map links to the check and that applies to the change or project; "Confirmed" as described above; for a rule that applies through `auth` or `legal`, the owner confirms it too). When the remaining answers to a finding differ, the worst counts.

**New:**

> The answer is one of three, with its reason: it is a breach (FAILED); it is none (PASSED: what the check reports does not breach the rule, and the answer cites the file and line or the captured result that shows it); or the rule does not apply (NOT_APPLICABLE, "Confirmed" as described above; for a rule that applies through `auth` or `legal`, the owner confirms it too). A rule that does not apply is never answered with PASSED. When the rule map links several rules to the check, each of them that the report of applicable rules (GOV-DOD-009) raises gets its own answer. When the report raises none of them, the rule closest to what the check reports gets the answer. The answers may differ from rule to rule. The finding has an answer when all of these rules have one. When the remaining answers for the same rule differ, the worst counts.

The sentences before and after it stay as they are.

**Why an answer for each rule.** One check can serve several rules; CHK-SUPPRESSION-WAIVER serves seven. One of them can be met while another does not apply. Today's text has no answer for that.

### W2. GOV-EXC-008, "Proof"

**Today:**

> or no run of the check can count here, and the owner has accepted, in a record that names the entry, the rule and the check, that the reviewer's answer stands in for it.

**New:**

> or no run of the check can count here, because of how the check works or because of what GOV-DOD-011 lets it prove. In that case the reviewer says why, and the owner has accepted, in a record that names the entry, the rule, the check and this reason, that the reviewer's answer stands in for it. That a run is missing, did not finish or was never set up is no such reason.

### W3. TASK-ENF-028, `acceptance_criteria`

**Today**, in the last criterion:

> neither does one given for only some of the rules linked to the check; when the remaining answers differ, the worst counts

**New:**

> neither does a set of answers that leaves out one of the linked rules that the report of applicable rules raises, or that is empty because the report raises none; PASSED for some of these rules and a confirmed NOT_APPLICABLE for the others together answer the finding; when the remaining answers for the same rule differ, the worst counts

**Added** as a criterion of its own:

> A PASSED answer to a finding that cites no file and line or captured result does not count; neither does an owner's acceptance for a baseline entry that names no reason why no run of the check can count

## 4. What this means for the starter

| Case | With the new texts |
|---|---|
| Security level (SEC-TM-009) | No change: "does not apply", from the reviewer and the owner. "No breach" would be wrong, because the level is not recorded |
| BSL-14 (CHK-LINT-FORMAT-TYPES) | The reason holds: the check runs the project's own code, and a job that does so may prove only an executed test |
| BSL-4 (CHK-A11Y-AUTO) | The same reason holds: the check needs the running application, which is the project's own code |
| BSL-7 (CHK-SUPPRESSION-WAIVER) | No acceptance possible. The check can run on the whole project, so it has to |

BSL-4, 7 and 14 also still need the reviewer's reason why the check cannot show the problem.

## 5. Limits

- **The command cannot judge a reason or a citation.** It sees that there is one. A reviewer who calls "does not apply" a "no breach" still gives a wrong answer, but now against a clear text and with evidence that can be checked.
- **A check that is left out by choice.** K080, "Connect", lets the owner accept that a check is not run. That is no reason under W2. A known problem of such a rule then needs one run of the check on the main branch or a valid waiver, or it is fixed before the connection.
- **Nothing was tried.** The texts were compared with the rules around them and with the starter's cases by reading only.

**Evidence basis (AI-INSTR-004):** `observed`: a reviewer found both points in the merged texts.
