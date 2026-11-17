# W1–W3 Independent Review

**Date:** 2026-11-12

**Method:**
- Three independent read-only reviewers. Each received the sources, the KB and the decision log, but **not** my conclusions:
  - governance (G-),
  - security and testing (S-),
  - playbooks versus sources (P-).
- No files were changed by the reviewers.
- I re-checked a sample against the files: P-17, P-01, P-12, G-03, G-01, G-02, G-04, G-06, S-01, S-03, S-04 and the truncated skill `purpose`. **All confirmed.**
- The remaining findings are the reviewers' reports and have **not** been re-verified one by one.

**Result:** 92 findings, plus 7 notes on the K110 mapping.

> **Status 2026-11-12: all 92 findings and all 7 K110 notes are RESOLVED.**
> - You accepted R1–R12, recorded as D-20 … D-31 in `decision-log.md`.
> - The fixes were applied by patching the generators and regenerating `kb/`.
> - Verification evidence is in §5.

| Severity | Count |
|---|---|
| High | 9 (counting G-03, rated Medium-High) |
| Medium | 49 |
| Low | 34 |

---

## 1. Systemic problems (fix these first)

| # | Problem | Findings |
|---|---|---|
| A | **Authority model is inconsistent.** K080 stages D–H implement, which contradicts D-11 and the skeleton. Read-only phases forbid writing tracked files, but every playbook writes its own `docs/` outputs, and no exemption exists. A REMOVAL task cannot be written during an audit without inventing an approval ID. | P-01, P-29, P-17, G-13 |
| B | **The schemas do not enforce what the evidence rules say.** The VERIFIED_* evidence requirement is missing. `environment` is optional. Requirement records have no evidence field. Production evidence kinds are unconstrained. PASS is accepted on code-only evidence. | G-01, G-03, G-10, G-16, G-17 |
| C | **Priority on findings.** UX findings use P0–P3, which GOV-VOC-002 forbids, and the schema has no field for it. K013 files D04's priority wording as *severity* examples. | P-12, G-07, P-48, G-08 |
| D | **Silent normativity changes.** These break consolidation rule 4. SHOULD was raised to MUST in QA-STRAT-008, GOV-EXC-001, SEC-LOG-001 and CICD-GHA-005. MUST was weakened in GOV-PRIN-006 (the cost-disclosure duty). "Assess/consider" checklists were turned into requirements. | S-01, G-02, S-04, S-06, G-05, S-02 |
| E | **Content routed only to unwritten documents.** Playbooks hand content to 19 planned documents (K020, K022, K031, K048, K111, …), so that content is effectively lost until W4. | P-26, P-36, P-41, P-11 |
| F | **Generator bug.** The skill `purpose` is cut at 300 characters, mid-word (K074, K080, possibly others). | P-11 note |

---

## 2. Decisions needed from you (12)

| # | Finding | Question | My recommendation |
|---|---|---|---|
| R1 | P-01 | Should K080 stop at Stage C (tasks + approval request), with stages D–H moved to the implementation stage? | Yes. This matches D-11. |
| R2 | P-29 | May a read-only playbook write its own declared outputs under `docs/` and `docs/registers/`? | Yes. Add an "output-artifact exemption" to GOV-AUTH-001/002 that covers only the files a playbook declares. |
| R3 | G-13 | Do AUDIT tasks need an approval ID to start? | No. Exempt `task_type: AUDIT`, since D-10 makes audits read-only. |
| R4 | G-03 | What is the minimum evidence for PASS? | IMPLEMENTED_IN_CODE plus at least one *verification* evidence kind (test_run, command_output, runtime, telemetry or human_attestation). Never code-only. This matches D08 §7 and D09 §1.5. |
| R5 | G-02 | Does the waiver process apply to SHOULD rules? | No. Waivers are for MUST rules only; deviating from a SHOULD needs a recorded justification, not a waiver. Mark the extra waiver fields (risk accepted, review date, scope) as origin new. |
| R6 | S-02 | Should D06 "Consider:" items (brute force, CSRF, upload validation) and D03 checklist items (webhook signatures) be requirements or assessments? | Assessments ("Assess …"), unless you want to raise them by decision. Raising brute force, CSRF and webhook signatures is defensible, but it must be recorded. |
| R7 | S-03 | May coverage ever be a pass criterion? | Remove "never use it as a pass criterion". Keep "never proof of correctness" (D06). Leave coverage expectations as an open gap (D10 §9). |
| R8 | S-04 | Logging of sensitive data: "avoid" (D10) or "never"? | MUST never, recorded as a decision (security-critical). Keep one home in SEC-LOG-001 and have the other rules cite it. |
| R9 | S-06 | Is the free toolchain in K062 mandatory or a default? | SHOULD, satisfied by any existing equivalent tooling. CodeQL is optional, and available only on public repositories. |
| R10 | S-07 | The OWASP Developer Guide has no version number. How should it be pinned? | Pin it by date accessed (2026-11-12) and record an explicit exception to D-17. |
| R11 | G-19 | Do plain imperatives in the sources ("Ask only…", "Recommend one before…") count as MUST? | Yes, unless the source qualifies them. Record this in K001 §4 and re-grade GOV-PRIN-015 and GOV-SSOT-004. |
| R12 | P-47 | Should DoS testing be banned outright, even with authorization? (D09 says "without explicit authorization".) | Keep D09's conditional ban: allowed only with explicit, specific authorization for that environment. |

---

## 3. Mechanical fixes (no decision needed; they follow from sources or existing decisions)

### Schemas and vocabularies
- **G-01:** Make `environment` required in `evidence_ref`. Add the condition "evidence_level ≥ VERIFIED_LOCAL → evidence minItems 1" to control-assessment rows and to requirement. Add an `evidence` field to requirement.
- **G-09:** Add `approval.schema.json` and `waiver.schema.json`, and catalog them.
- **G-10:** For VERIFIED_PRODUCTION, allow only the evidence kinds `telemetry` and `human_attestation`. Add `attested_by` and `attested_at` to `evidence_ref`. Add `evidence_level` to task and tie it to VERIFIED.
- **G-11, G-12:** Fix the synonym map ("Tested locally", "Implemented", the verdict INCONCLUSIVE row). Add the D12 terms PARTIALLY CONFIRMED → PARTIAL and FAILED → FAIL, and decide the D12 CONFIRMED mapping.
- **G-13 (part):** Add the task linkage `anyOf` (requirement_ids or finding_ids), as GOV-TRC-003 requires.
- **G-15, G-16, G-17:**
  - Add the requirement fields `evidence_required` and `testing_requirements`.
  - Make BLOCKED test results require evidence.
  - Require a justification for NOT_APPLICABLE work status.
  - Add `accepted_by` for DONE.
  - Make severity and remediation status required on security control rows.
- **G-21:** Allow `INFO` as a rule level, or remove it from the vocabulary. Record that `task_type` is pending approval.
- **P-17:** Make `approval_id` required for REMOVAL tasks only once work_status is past NOT_STARTED.
- **G-08 / P-12:** UX findings get a severity. P0–P3 and complexity move to the linked K091 task, and every UX finding gets a task.

### Governance text
- **G-04:** Add D-10 tier 2 to GOV-AUTH-001, and add "local or staging only" to GOV-AUTH-003.
- **G-05:** Split the cost-disclosure duty out of GOV-PRIN-006 as a separate MUST rule.
- **G-06:** UNVERIFIED gets the D-02b definition ("no test has run yet").
- **G-07 / P-48:** Move the D04 / D05 / D09 P-level wording to the priority table. Build the severity examples only from the D08 §5 / D12 §5 factors.
- **G-14 / P-38:** Add D12 §6 "preserve historical findings; do not delete valid information".
- **G-18, G-20:** Correct origin labels, deduplicate rules (GOV-PRIN-010 vs GOV-EXC-002; GOV-PRIN-019 vs GOV-SSOT-001), remove dangling references and double citations.

### Security and testing
- **S-01:** QA-STRAT-008 becomes SHOULD.
- **S-05:** Add to K062:
  - branch protection and required checks;
  - local/CI parity;
  - the D-15 baseline-diff gate;
  - the D06 §8 gates (no exposed secrets, critical tests pass, no new blocking static-analysis errors, build passes).
- **S-08:** Add an information-gathering assessment rule. Map WSTG-INFO-01…10 and CONF-06.
- **S-09, P-42:** Add a rule for D08 A06 (missing controls, abuse cases, sensitive workflows, insecure architectural decisions), or defer it explicitly to K039.
- **S-10:** Add a K032 → K050 privacy pointer.
- **S-11 … S-18:** Narrow AI-VERIFY-001 to what D-03c covers. Fix the QA-STRAT-009 vocabulary. Remove the restatement in QA-STRAT-006. Add WSTG (K110) as a source for the items taken from WSTG. Give each duplicated item one home. Fix the citations. Add the D12 §3F "code never tested or executed" item. Add exploitability and business impact to findings.
- **K110 mapping notes:** SEC-BASE-004 → "—"; APIT-01 marked GraphQL-only; add ATHZ-01 for path traversal; licences have no Top 10 / ASVS mapping. Review the three uncertain category mappings (secrets, file upload, client-side).

### Playbooks

| Playbook | Fixes |
|---|---|
| K080 | P-02…P-11: modes, A–J items (exact files, tool compatibility), missing deliverables (UX assessment, AI skills, diagrams), an assessment stage that runs K071/K072/K073, load K045/K016/K062, a K095 table in T3, "separate infrastructure setup from application refactoring", waiver-backed suppressions, cited rules |
| K079 | P-13…P-16: backward compatibility and automated tests as acceptance criteria, replacing libraries, inconsistent behaviours, prioritization factors, load K110 |
| K074 | P-18…P-20: meanings of the 10 dispositions in K013, report items, required task fields, GOV-EVID-003 |
| K078 | P-21…P-25: roadmap items become K091 tasks; implementation plan and risks follow D-08 / K017; "no replacement without justification"; diagram conventions; the §14 questions |
| K077 | P-26…P-31: inline delegation and subagent guidance until K022/K053 exist; D-18 tie-break; outputs marked "suggested"; a `planning` extension in K070; risk categories |
| K076 | P-32…P-35: fix the test-pass contradiction; K032–K038 range; defects register home in K017; labels |
| K071 | P-36…P-40: inline the content routed to unwritten documents; load K033–K038 and K099; required task fields; D12 §9 checks |
| K072 | P-41…P-44: tooling step (K062 until K111 exists); A06 items; API Top 10 and CWE Top 25 tables in K110, or narrow the Purpose |
| K073 | P-45…P-47: assess the rules mapped to each category in addition to the WSTG IDs; cite GOV-EVID-010 and the other missing rules; S/M/L → effort |
| K075 | P-49: §11 checks, priority rationale, "consistent with existing architecture" |
| K070 | P-50…P-53: `planning` extension (D02 §1), data protection and privacy, data flows, `outputs` in the skill block, inventory-vs-report note |
| All | Fix the generator's truncation of `purpose`. Extend `retention_check.py` with the P-11 deferred items. |

---

## 4. What the reviewers confirmed as correct

| Area | Confirmed |
|---|---|
| Vocabularies | `vocabularies.json` and `common.defs` match. The D-01a/c, D-02a/d, D-03b, D-05, D-07 and D-12 values match the decision log. |
| Domain enums | Verbatim from D01, D04, D11, D09, D05 and D07 |
| Faithful rules | GOV-PRIN-001/002/003/004/005/010/017; GOV-EVID-002/003/006–011/014/015; GOV-AUTH-005/006/008–011; GOV-TRC-001/004; GOV-VOC-002–005 |
| K110 | Top 10:2025 names and order, and ASVS 5.0.0 chapter names, are correct. SSRF → A01 is correct for 2025. |
| Coverage | D08 A01–A05 and A07–A10, D09 4.2–4.11, and D07 §3–§12 are fully covered |
| Report templates | T1 and T3 match D06 §3 and D06 §14 |
| Playbook rule labels | All cited rule labels match their rules, except two |
| Paths | WSTG IDs and paths in K073 are correct |

---

## 5. Resolution evidence (2026-11-12)

| Check | Result |
|---|---|
| `kb_check.py` (with `.venv`) | 13 pass / 0 fail / 2 warn / exit 0 |
| Schema fixtures | 11 schemas valid; **18 valid fixtures pass, 35 invalid fixtures rejected**. Each rejection was inspected and fails for its intended reason. New cases cover: PASS on code-only evidence, a VERIFIED_* level without evidence, a production level with non-production evidence, an attestation without an attester, evidence without an environment, an unlinked task, DONE without `accepted_by`, NOT_APPLICABLE without a justification, an AUDIT task started without approval (valid), a not-started REMOVAL without approval (valid), BLOCKED without a blocker, a security row without severity, and approval/waiver records. |
| Fix-presence sweep | 30 / 30 sampled fixes present in `kb/` (P-01, P-29, P-17, G-13, G-03, G-02, G-04, G-05, G-06, G-07, G-09, G-14, G-19, P-18, S-01 … S-09, P-43, P-12, P-21, P-26, P-50, P-32, truncation) |
| No-restate check | Caught one new restatement I introduced while fixing K073 (the DoS line copied GOV-AUTH-003). Replaced with a citation. |
| Retention check | 58 / 58 sampled unique items present; 13 items planned for W4 documents |
| Source files | Unchanged (SHA-256 re-verified) |

### Net changes

| Change | Detail |
|---|---|
| Rules | 145 → **154**. New: GOV-PRIN-021, GOV-EVID-016, GOV-EXC-006, GOV-EXC-007, SEC-BASE-015, SEC-BASE-016, CICD-GHA-006, CICD-GHA-007, CICD-GHA-008. |
| Schemas | New: `approval.schema.json` (K088) and `waiver.schema.json` (K089). Catalog now has **74 artifacts**. |
| Rules converted to assessments (D-25) | SEC-AUTHN-001/002, SEC-SESS-002, SEC-AUTHZ-001/002, SEC-INPUT-001/004, SEC-SECRETS-002, SEC-INTEG-001. They are listed in K032 as requirement candidates. |
| Re-graded | QA-STRAT-008 → SHOULD; CICD-GHA-005 → SHOULD; GOV-PRIN-015 and GOV-SSOT-004 → MUST (D-30); SEC-LOG-001 → MUST by decision (D-27) |

### Not re-verified individually

The Low findings were fixed through the generator patches. Only the sampled set above was checked one by one. A second independent review pass would confirm the rest.
