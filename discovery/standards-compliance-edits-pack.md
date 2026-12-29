# Standards and Compliance Assessment (Edit Pack, phases 1 and 2)

**Prepared:** 2026-12-29 · **Applies to:** `main` at 6d6e48b (D-116) · **Design:** `DESIGN-COMP-001`, approved for phases 1 to 3 in [standards-compliance-pack.md](standards-compliance-pack.md), with the scope reduced as section 3 says · **Decision ID if approved:** `D-NEXT` · **Approver:** the KB maintainer · **Outcome:** approved on 2026-12-29 ("Approve and apply. Apply and commit on this branch; no merge or push. Valid until 31 Dec 2026"), expires 2026-12-31 23:59 local; no merge or push. G2 and the merge to local `main` approved later the same day

**Exact edits:** [phases-1-2.patch](standards-compliance-edits/phases-1-2.patch), 44 files, SHA-256 `577da1ebeffb040f03f29662e71d95a70a9e8f60400d46849d42cddfb328463b`. They were made and tested in a throwaway clone. Nothing in `kb/` had changed when the owner was asked; the approved patch was applied afterwards.

**Evidence basis (AI-INSTR-004): `reported`.** No trial has run, so the benefit is unproven until phase 3.

## 1. What you will be able to do

Ask "which standards apply to this project, what passes and what is missing?" The agent then:

1. finds the technical facts and asks you, in one message, for the facts only you have;
2. records a decision for each of 33 standards and frameworks;
3. checks the harness rules behind those that apply, reusing earlier audits;
4. for laws, legal texts and personal data, runs or reuses the audit that D-116 added;
5. writes one report, with tasks for the gaps and a list of questions for a person or a lawyer.

## 2. What changes

| Group | Files | Change |
|---|---|---|
| Catalog | K110 1.2.0 → 1.3.0 | 37 entries: 19 checked when they apply, 14 only on request, 4 reference only. SP 800-218 and SAMM are added; D-44 still holds that no external framework replaces the KB's rules |
| New standard | K057 1.0.0 | 8 rules: GOV-COMP-001 to -005 and AI-GOV-001, -002 MUST; AI-GOV-003 SHOULD |
| New playbook | K085 1.0.0 | Eight steps; levels `baseline`, `technology` (default) and `full` |
| Records | K086 (new schema), K095, vocabularies (K013 3.2.0 → 3.3.0) | One decision per entry. Each result says how it was checked and who must still review it |
| Report | K099 1.6.0 → 1.7.0 | Template T12 |
| Wiring | K084 → 4.1.0, K051 → 2.3.0, K017 → 1.2.0, K000 → 3.2.0, `catalog.json`, `README.md`, `dist/adapters/` | Routing row, folder, ownership row, counts. The adapters are regenerated |
| Checks (phase 2) | `check_outputs.py`, `kb_check.py`, `project_common.py`, K100 → 2.17.0, fixtures | CHK-COMP-COVERAGE and CHK-COMP-EDITION, report-only. CHK-KB-VERSIONS-PINNED, which is blocking, also covers the catalog |

The KB goes from 493 to 501 rules (439 MUST, 62 SHOULD) and from 86 to 89 artifacts.

**All 8 rules are "origin new"**, so they need your approval by name (K001). Their full text is in the patch.

**Effect on your other projects:** none until someone asks for K085. K050 and the other rules your projects already follow do not change.

## 3. The scope is smaller than the approved design

D-116 was merged into local `main` while this was being drafted. It covers laws, legal texts and personal data more fully, and used some of the same IDs. This version leaves that part to D-116:

| In the approved design | Now |
|---|---|
| GOV-LEGAL-001 and -002 | Dropped. LEGAL-DOC-001 and -002 and LEGAL-OBL-003 cover them |
| Changes to PRIV-DATA-002; new PRIV-DATA-007 and -008 | Dropped. D-116's PRIV-DATA-007 to -009 cover them |
| Colombian laws in the catalog | Dropped. The obligations register and K115 hold laws |
| Laws marked stale after 6 months | Dropped. K115 has its own 6-month review |
| K056 | Renamed K057, because D-116 uses K056 |

**Not covered by either piece of work** (possible follow-ups to K115 and K056, not part of this approval):

- Ley 527 de 1999, electronic contracts and signatures;
- SIC Circular Externa 002 de 2024, personal data in AI systems;
- Ley 1266 de 2008, credit data: K115 lists it as not read;
- a check that users can actually reach a required legal text.

Other differences from the design:

| Difference | Why |
|---|---|
| GOV-COMP-005 also reports the catalog status, and its 12-month limit covers frameworks as well as standards | Otherwise frameworks had no limit |
| K017 gets an ownership row for these decisions | GOV-SSOT-001: one owner per information type |
| K086 also records the entry's status, date and the reason for partial coverage | The checks and the report need them |
| The schema enforces that code reading alone never gives PASS, and that a result awaiting review is never PASS | The first is in the design; the second follows from it and was added in review |

## 4. Tests and review

| Check, on the final version | Result |
|---|---|
| `kb_check.py` | 27 pass, 0 fail, 2 warnings: one existed before (K114 entries), one is the `D-NEXT` placeholder |
| Self-tests of `check_outputs.py`, `check_project.py` and `check_supabase.py` | PASS, inside `kb_check.py` |
| Three faults planted in `check_outputs.py` on purpose, before the rebuild | All reported by its self-test |

**Independent review** (separate agent, top tier, read-only):

| Version | Outcome |
|---|---|
| First draft, before D-116 | Changes requested (4 blocking, 9 non-blocking); approved after the fixes |
| Rebuilt on D-116 | Changes requested: 2 blocking (R1, R2) and 4 non-blocking, all about K085. D-116's content found intact |
| After those fixes | Approved, with one more non-blocking point (the legal run could overwrite an existing security audit). Fixed with one sentence in K085 step 6, reviewed in the next row |
| Applied commit cba492e | Approved, general and security passes: 0 blocking, 4 non-blocking. Three correct the records and are done. The fourth is G2 below |

## 5. Limits

- **Not tried on a real project.** That is phase 3.
- **30 of the 37 entries are `unconfirmed`.** They get a decision and appear in the report with that label, but no result is presented as a result against them until someone confirms the edition.
- Office files (ISO/IEC 29500-1) and fonts (ISO/IEC 14496-22) have no harness rule. The report says "not covered by the harness".
- A check cannot tell whether an owner confirmation is genuine. It only sees that a name and date are recorded.

## 6. Confirming editions (optional, not needed to approve)

The ISO site refuses automated access, so a person must open these pages. Most useful first:

| Confirm | Page |
|---|---|
| ISO/IEC 27001:2022 and Amd 1:2024 | https://www.iso.org/standard/27001 |
| ISO/IEC 27002, edition 2022? | https://www.iso.org/standard/75652.html |
| ISO/IEC 27701:2025 | https://www.iso.org/standard/27701 |
| ISO/IEC 27090:2026 | https://www.iso.org/standard/27090 |
| ISO/IEC 42001, edition 2023? | https://www.iso.org/standard/42001 |
| ISO/IEC 29500-1: is 2026 published? | https://www.iso.org/standard/85626.html |
| NIST SP 800-218 version 1.1 (an agent read this page; a person has not) | https://csrc.nist.gov/pubs/sp/800/218/final |

## 7. G2: one more edit, proposed after the review

K085 step 6 lets the legal run write sub-assessment reports to `docs/compliance/`, but the Outputs table does not declare them, and GOV-AUTH-001 allows only declared outputs. In `kb/05-playbooks/standards-compliance-assessment.md`, replace the Outputs row:

> \| Legal scope report, when K071 runs from here \| K099 T2 \| `docs/compliance/legal-scope.md` \|

with:

> \| Legal scope report, when K071 runs from here, and any sub-assessment report of that run \| K099 T2; the sub-assessment's own format \| `docs/compliance/legal-scope.md`; beside it in `docs/compliance/` \|

No version change, because K085 is not merged yet. **Approved and applied on 2026-12-29** (see the decision log).

## 8. What approval would authorise

1. Bring local `main` (6d6e48b) into the branch `claude/musing-wilson-15e8f0`, then apply the patch above, unchanged.
2. Replace `APPROVER-PENDING` and `DATE-PENDING` with the approver and date.
3. Record the decision as `D-NEXT` in `discovery/decision-log.md`, transcribing the approval (GOV-AUTH-014).
4. Run every check again and commit on that branch, with both packs and the patch.

If `main` moves again and the patch no longer applies cleanly, the work stops and comes back to you.

**Not included:** merging to `main`, pushing, the phase 3 trial and phase 4. The global adapter in `~/.claude/engineering-harness/` is not regenerated either; that would follow the merge.
