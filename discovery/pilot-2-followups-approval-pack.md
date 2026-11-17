# Pilot 2 Follow-ups — Approval Pack

**Prepared:** 2026-11-17 · **Source:** `pilot-2-report.md` · **Decision ID if approved:** D-47 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-17 (decision-log D-47); A1 approves writing a draft only

Pilot 2 proposes 11 changes. **Nothing is drafted in `kb/` yet**: they are decided here first, then made in the generators or documents, with a full rebuild, `kb_check.py` and adapter regeneration as usual. A1 is large (a new playbook) and would get its own draft for review before approval of its text.

## Summary

| # | Change | Fixes | Where | Proposed |
|---|---|---|---|---|
| A1 | New playbook: implementation and verification | 21 implementation-stage friction items | new K082 | Write a draft for review |
| A2 | Make harness records readable when the project keeps Markdown registers | U2; all four checks N/A | DOC-ENG-007, `check_outputs.py` | Option a or b |
| A3 | Schema fixes: test case → finding link; run IDs; Definition of Done field | Transcribed records rejected | K091, K092 schemas, K013 | Fix |
| A4 | `check_outputs.py` schema step works without `referencing` | CHK-SCHEMA-VALID N/A in every run | `check_outputs.py`, requirements-dev | Fix |
| A5 | Read-only boundary: integration suites and the project's test side effects | U1 | K011 GOV-AUTH-001/003 | Amend (rule text) |
| A6 | Lifecycle: send-back transition; review and verification steps | U3 | K013 GOV-VOC-005, K024, K025 | Amend (rule text) |
| A7 | K075 fixes | K075 friction items (sessions 2, 3) | K075 | Fix |
| A8 | K070 / K071 fixes, including loading a stack profile | K070/K071 friction items (session 1) | K070, K071, K099 T1 | Fix |
| A9 | Adapters include the review and verification rules | Verifier never saw K024/K025 rules via `AGENTS.md` | adapter manifest | Fix |
| A10 | K063 amendments | Q1 fit problems | K063 | Amend (rule text) |
| A11 | Check catalog (K100) updates | Pilot results | K100 | Record |

---

## A1 — Implementation and verification playbook (new K082)

Pilot 2 ran the implementation stage from the rules alone. It worked, but the implementer and verifier logged 21 friction items. The playbook would cover, citing existing rules rather than restating them:
- the inputs: approved tasks and the approval record (K088);
- batch statements and where they are kept (GOV-PRIN-004);
- a durable evidence location and a run-ID convention for test runs and command logs (GOV-EVID-006, QA-STRAT-007, AI-LLMSEC-008);
- who sets IN_REVIEW, and the hand-over to review;
- the T3 report and the Definition of Done checklist (K014) and where they live;
- how to commit a regression test with its fix and keep the "fails before" run as evidence;
- what to do with register edits other sessions left uncommitted;
- the verifier's procedure: reproduce "fails before" without changing code (old revision in a throwaway environment), review (K024) and verify (K025), record verdicts, send back or mark VERIFIED;
- the approver's acceptance (DONE).

**Decision:** ☑ Approve writing a draft ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A2 — Harness records when the project keeps Markdown registers

**Problem:** under GOV-SSOT-002 the harness writes to the project's own registers, but `check_outputs.py` reads only JSON records. All four implementation-stage checks were N/A, although the work was done properly.

**Options:**
- **a (recommended):** a small machine-readable sidecar. The project's register stays the owner. The harness also writes its K090/K091/K092 records as JSON under `docs/registers/` (DOC-ENG-007), each naming the owner-register entry it mirrors (`owner_ref`). The checks read the sidecar, and a new check confirms that every sidecar record's `owner_ref` exists. A note in GOV-SSOT-002 records that the sidecar is derived, not a second owner.
- **b:** teach `check_outputs.py` to parse each project's Markdown registers through a per-project mapping file. This avoids a second copy, but needs a parser per register format and breaks when the format changes.

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A3 — Schema fixes

1. `test-case.schema.json`: add an optional `finding_ids` (a regression test can verify a finding, not only a requirement).
2. Run IDs: define a `RUN-` convention in K013 and make `run_id` optional when a `test_run` evidence reference is present.
3. `task.schema.json`: add an optional `dod` field (checklist items with their result), as K014 already plans.
4. K013: add mappings for common project vocabularies (for example "Info", P1–P3 "now/next/later", "Fixed", "Tested locally") as synonyms, with a note that a project's mapping is recorded once in its owner artifact.

Each change updates the fixtures and the `check_outputs.py` self-test.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A4 — CHK-SCHEMA-VALID without `referencing`

The checker reported N/A in every run, so it passed records that the schema rejects. Fix: resolve the KB's local `$ref`s with the installed `jsonschema` alone. Report FAIL rather than N/A when `jsonschema` is present but the schema step cannot run, and add a self-test case for it.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A5 — Read-only boundary (rule text, applied after approval)

- **GOV-AUTH-001:** "existing test suites" in read-only phases means suites that start no services and send no network requests (unit and static). Suites that start services or send HTTP requests, even locally, are dynamic tests under GOV-AUTH-003 and need the explicit authorization it requires.
- **GOV-AUTH-001:** add an allowed action. Restore tracked files that the project's own tooling changed (for example file modes) to their committed state, and record it.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A6 — Lifecycle (rule text, applied after approval)

- **GOV-VOC-005:** add the backward transition IN_REVIEW or IMPLEMENTED_UNVERIFIED → IN_PROGRESS ("changes requested"), with the reason recorded.
- **GOV-VOC-005:** state that the author sets IN_REVIEW; a reviewer who is not the author moves it to IMPLEMENTED_UNVERIFIED; a verifier who is not the author sets VERIFIED. One non-author session may do both review and verification, and it records both.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A7 — K075 fixes

1. One report format: the D04 §8 15 sections plus T5 (Outputs and Final report agree).
2. A second run on the same branch writes a distinct, dated report file.
3. Items in neither `focus_areas` nor `exclusions` are listed as not assessed (OUT_OF_SCOPE with that reason).
4. K013: one-line definitions for each `validation_status`, and the mapping for an accepted risk (CONFIRMED plus the disposition).
5. Step 1: a discovery report made with another extension may be reused; the missing extension items are added inline.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A8 — K070 / K071 fixes

1. **K071 (and K072, K073, K075):** a step that loads the technology profiles (K061) matching the discovered stack, so a profile like K063 is applied without being named in the prompt.
2. K071 Required context: add K090, K091, K095 and K022.
3. K099 T1: sections for the core items it lacks, for candidates and for limitations; drop the "severity and confidence" line that contradicts K070 step 3.
4. GOV-SSOT-004 note: in an unattended harness run, the playbook's default location is used and the recommendation is recorded in the report.
5. K070: a provenance count rule for mixed rows (count each label once per row).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A9 — Adapters include review and verification rules

The adapter manifest takes rules from K010, K011, K053 and K054 only. Add the CQ-REVIEW rules (K024) and AI-VERIFY rules (K025), so a session that follows `AGENTS.md` sees them. `AGENTS.md` grows by about 15 rules.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A10 — K063 amendments (rule text, applied after approval)

- **SEC-PHP-001, INF-PHP-001:** apply them to the Composer manifest that defines what runs in production. If production has no Composer dependencies and only the tooling uses Composer, record that in the profile's applicability, apply SEC-PHP-001 to the tooling manifest, and declare the production PHP version where the deployment defines it.
- **SEC-PHP-008:** add a Note. A project that relies on an equivalent control instead of a listed setting needs a waiver (K015), because a profile cannot relax its rules (GOV-PROF-003).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## A11 — Check catalog (K100)

| Check | Proposed mode and condition |
|---|---|
| CHK-TEST-CLAIM-BACKED, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT | Report-only. Blocking after an implementation-stage run whose records are read as kept (after A2), not from a transcription |
| CHK-RTM-COMPLETE | Report-only. Extend it to finding-driven work (tasks ADDRESS findings, tests verify them), after A3 |
| CHK-SECRETS-TREE, CHK-SECRETS-HISTORY, CHK-DEPS-VULN, CHK-SAST-NEW | Report-only. Two pilots, 0 of 0 each; blocking after a pilot on a less mature repository |
| CHK-MIGRATION-REVERSIBLE | **Report-only, permanently; enforceability E-JUDG** (review item). Two script implementations failed on free-text rollback notes |
| CHK-NO-PROD-AUTODEPLOY | Report-only; re-check the W6 "0 findings" against pilot 2's audit, which found an automatic deployment accepted by a project ADR |
| CHK-CORS-POLICY | Report-only; not run in pilot 2 |

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

## Not proposed

- Real CLI sessions (Q4) and a less mature repository (Q2): these are pilot setup, not KB changes. They are the inputs for a third pilot.
- Triage of the 5 new findings: your TP / FP / UNCLEAR verdicts are still pending (T7). They affect the project, not the KB.
