# K082 Output Checks to Blocking — Approval Pack

**Prepared:** 2026-11-18 · **Input:** D-49 (conditions), D-61, D-62, `pilot-4-report.md` §7 (B6) · **Decision ID if approved:** D-63 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-63) and applied

D-49 set the condition for the implementation-stage checks: "Blocking after one more K082 run without detours" (four checks), and "Blocking after a run whose identities `run_session.py` recorded" (CHK-VERIFIER-INDEPENDENT). Pilot 4's B6 run (D-62) met both. Nothing is changed in `kb/` yet.

**What "blocking" means:** `check_outputs.py --strict` exits 1 when a blocking check fails (K100, D-40). Report-only checks still print FAIL but do not change the exit code. A project that runs `--strict` in its gate can now fail where it passed before.

## Evidence

| Run | TEST-CLAIM-BACKED | RTM-COMPLETE | APPROVAL-REF | OWNER-REF | VERIFIER-INDEPENDENT |
|---|---|---|---|---|---|
| Pilot 3, records as kept | PASS | PASS | PASS | PASS (90 sidecars) | PASS |
| Pilot 4 stage B, first approval | N/A | **FAIL, true positive** (test-case records missing) | PASS | PASS | PASS |
| Pilot 4 sessions 6, 7, DONE | PASS | PASS | PASS | PASS | PASS |
| Pilot 4 B6, VERIFIED and DONE | PASS | PASS | PASS | PASS | PASS |
| **False positives across all runs** | 0 | 0 | 0 | 0 | 0 |

**Trial (scratch copy, not committed):** with the five checks added to `BLOCKING`, the `check_outputs.py` self-test passes, and `--strict` on the pilot 4 records exits 0. The pilot 4 stage-B state would have exited 1, which is correct: the task really lacked its test-case records.

**Limits of the evidence:** two repositories, two K082 tasks that reached DONE, both small (effort S). The checks read records the sessions wrote themselves.

## M1 — Four checks to blocking

CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-OWNER-REF: Report-only → **Blocking**.

- `check_outputs.py`: add the four to `BLOCKING`; the self-test's bad fixture already makes them fail.
- K100: Mode column and the condition text ("Blocking since D-63; pilots 3 and 4: 0 false positives").

**Version effect:** K100 1.1.2 → **2.0.0**. No new rule, but a project's `--strict` gate can now fail where it passed, which is the kind of change D-53 treats as major. The alternative is 1.2.0 if you count mode changes as catalog content only.

**Decision:** ☑ Approve, K100 2.0.0 (recommended) ☐ Approve, K100 1.2.0 ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-63, "approve all recommended").

## M2 — CHK-VERIFIER-INDEPENDENT to blocking

Its D-49 condition is met: `run_session.py` recorded the identities of 9 of 9 pilot 4 sessions, and every record's labels matched the runner's identities.

**Limit:** the check compares the labels in the records (authors versus reviewers). It does not compare them with the runner's session records, so a session that wrote a wrong label would not be caught. Blocking still catches the common case: an author who is also listed as the reviewer.

**Decision:** ☑ Approve (recommended) ☐ Approve later, after a check against runner records ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-63, "approve all recommended").

## M3 — K082: what the verifier may edit

In B6 the verifier changed one control row in the project's audit (PARTIAL → PASS) before you accepted the task. APR-PILOT4-003 named only the task's and finding's entries in that audit, not control rows. CHK-DIFF-IN-SCOPE compares files, not rows, so it could not see this.

Proposed K082 text (verifier "Record" step): *update only the records the approval names. A change that other records need after acceptance (for example an audit control row) goes into the verification report as a proposal; the session that records DONE, or the approver, applies it.*

**Version effect:** K082 1.1.0 → 1.2.0 (text in an existing section; K082 stays frozen in `gen_w3_playbooks.py`).

**Decision:** ☑ Approve (recommended) ☐ Approve, but let the verifier apply it and record it in its report ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-63, "approve all recommended").

**For this pilot:** the row change stays. You accepted TASK-011, so PASS is now correct.

## Not proposed

- **CHK-ASVS-LEVEL-RECORDED and CHK-SECREQ-ASVS-REF:** no pilot repository has recorded an ASVS level yet, so there is no data for them.
- **KB release numbering after `v1.0.0`:** a separate decision.

## Made when approved

| Change | Where |
|---|---|
| `BLOCKING` set (M1, M2) | `kb/tools/check_outputs.py` |
| Mode, condition and version | `kb/07-checks/check-catalog.md` (K100) |
| Verifier record scope (M3) | `kb/05-playbooks/implementation-and-verification.md` (K082) |
| D-63 | `discovery/decision-log.md` |
| Full rebuild reproduces `kb/`; all KB checks and self-tests pass | — |
