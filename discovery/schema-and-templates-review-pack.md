# Schemas and Report Templates — Review Pack (D-53 step 4)

**Prepared:** 2026-11-18 · **Applies to:** `main` at `573771a` · **Decision ID if approved:** D-55 (D-54 is reserved for the pending licence-policy pack) · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-55) and applied

Step 4 of the version 1.0 plan (D-53). The 11 record schemas (K087–K097) and the report templates (K099) were never reviewed as a whole: D-32 excluded them, and later decisions changed single fields only (D-37, D-47, D-49, D-51). The 12 playbooks still in `draft` depend on them directly or through K070, so approving this pack unblocks the playbooks and then the KB release 1.0.0 (step 5).

**How this was checked (2026-11-18):** each schema read with its `x-sources` and description; its fixtures counted; `kb_check.py` CHK-KB-SCHEMA-SAMPLES (12 schemas valid against draft 2020-12, 25 valid fixtures accepted, 45 invalid rejected) and CHK-KB-SCHEMA-REFS pass; K099 compared with the playbooks that cite it and with the pilot friction logs.

## R1 — The 11 schemas, as they stand

| ID | Schema | Required / properties | Fixtures valid / invalid | Shaped by |
|---|---|---|---|---|
| K087 | dependency-record | 9 / 17 | 1 / 3 | D-51 (approved today) |
| K088 | approval | 5 / 7 | 2 / 3 | D-11; `amends` D-49 |
| K089 | waiver | 9 / 9 | 1 / 1 | D-24, D05 §13 |
| K090 | finding | 10 / 24 | 2 / 4 | D-01a, D-02, D-13; `owner_ref` D-47; `review_validation` D-49 |
| K091 | task | 11 / 41 | 7 / 14 | D-01b, D-03, D-05, D-11, D-16, D-22, D-23; `dod` D-47, D-49; author / reviewer lists D-49 |
| K092 | test-case | 8 / 20 | 4 / 5 | D07 §3; `run_id`, `finding_ids` D-47 |
| K093 | requirement | 5 / 28 | 4 / 6 | D02 §2 + D07 §2; priority D-01c; D-37 fields |
| K094 | trace-link | 3 / 4 | 1 / 1 | K016 |
| K095 | control-assessment | 3 / 4 | 2 / 7 | D-04, D-23 |
| K096 | skill | 18 / 18 | 1 / 1 | D05 §10 + D10 §10, D-07 |
| K097 | KB document and rule | 2 / 2 | 0 / 0 | knowledge-architecture §3 |

Plus `common.defs.schema.json` (shared enums and definitions, no K-ID; CHK-KB-VOCAB-SYNC keeps its enums equal to `vocabularies.json`).

**Known oddities, kept on purpose (choice made for you):**
- **Dates:** approvals use `date-time` (`granted_at`, `expires_at`); waivers use `date`. An approval can expire within a day; a waiver is reviewed on dates. Changing either would invalidate existing records.
- **`dod[].met`:** the boolean is deprecated since D-49 and still accepted, so records from before D-49 stay valid. It is removed only in a later MAJOR version of the KB, never silently.
- **Thin fixture sets** for K089, K094 and K096 (one valid, one invalid each): their checks pass, but each covers one rule. Adding fixtures is optional work, not a blocker.

**Proposed:** approve K087–K097 and `common.defs` as they stand, covered by the KB release version (D-53: schemas have no per-file status).

**Decision:** ☑ Approve ☐ Approve with changes (list) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-55).

## R2 — K097 is not checked against itself

K097's description says "`kb_check.py` parses Markdown into this shape". It does parse it, but CHK-KB-FRONTMATTER checks a hand-written list of keys (`FM_REQUIRED`) and never validates the parsed front matter or rules against K097, and K097 has no fixtures (CHK-KB-SCHEMA-SAMPLES skips it). So K097 and the checker can drift apart unnoticed.

**Options:**
- **a (recommended):** where `jsonschema` is installed, CHK-KB-FRONTMATTER also validates each document's parsed front matter and rules against K097; add one valid and one invalid K097 fixture. The hand-written checks stay for environments without `jsonschema`.
- **b:** keep the checker as is and reword K097's description to "documents the shape that `kb_check.py` checks".

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-55).

## R3 — K099 report templates

T1 (discovery, 19 sections), T2 (audit, 12), T3 (implementation, 10), T4 (executive-summary block), T5 (traceability appendix). Cited by 9 playbook files (including the skeleton); 10 playbooks depend on schemas, 3 on K099 directly, and the other 2 (K078, K080) through K070. So all 12 draft playbooks wait on this pack. Every report uses K013 vocabularies, separates facts, assumptions and recommendations, and has a Limitations section.

**One gap, from pilot 3 (session 4):** K082 tells the verifier to report with T3 and lists what the verifier's report contains (each claim checked and its result, each concern with its severity, the resulting status). T3's sections are all implementer sections, so the verifier appended an ad hoc "section V".

**Proposed (choice made for you):** add to T3 a short **verification variant**, used when the report is a verifier's:
1. Verdict and resulting status (VERIFIED, BLOCKED or IN_PROGRESS) with `review_outcome` and `verification_outcome` (K091)
2. Independence: verifier and author identities, and what the verifier worked from (GOV-AUTH-011, AI-VERIFY-001)
3. Implementer claims checked: each claim, held or not held, with its evidence
4. Runs performed (K016 run IDs), including "fails before, passes after"
5. Defects and concerns, each with its severity
6. Records changed, and what would unblock a BLOCKED task

This restates nothing new: each item is already required by K082 or the rules it cites.

**Decision:** ☑ Approve T1–T5 with the T3 verification variant ☐ Approve T1–T5 as they are ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-55).

## R4 — A check for the D-53 criteria

Nothing checks that a document marked `approved` still meets the D-53 criteria. A later change could add a draft rule to an approved document, or approve a document whose dependency is still `draft`.

**Proposed:** a new blocking KB check, **CHK-KB-DOC-STATUS**: for every document with `status: approved`, all its rules are `approved`, everything in its `depends_on` is `approved`, `version` is at least `1.0.0` and `owner` is not `unassigned`. It passes on today's 53 approved documents.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-55).

## After this pack

If R1 and R3 are approved:
- K099 and the 12 playbooks (K070–K080, K082) meet the criteria and move to `approved`, `1.0.0` (K070, K072–K076, K080 and K082 in `gen_w3_playbooks.py` without changing its line count; K071, K077–K079 in `kb/`).
- Step 5: the KB release 1.0.0 is recorded in K000 and the decision log. A Git tag `v1.0.0` is optional and yours to create.

## Not in this pack

- The licence policy (D-54 pending) and the pilot 4 plan: separate packs.
- New schemas or fields: none are proposed.
