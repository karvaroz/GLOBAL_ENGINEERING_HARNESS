# Standards and Compliance Assessment (Design Pack)

**Prepared:** 2026-12-29 · **Applies to:** `main` at 09963d9 · **Input:** the owner's request in session ("Check my projects": which standards apply, what passes, what is missing) and a proposal the owner pasted ("Standards & Compliance Validation") · **Design ID:** `DESIGN-COMP-001` · **Decision ID if approved:** `D-NEXT` · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** design approved, see "Approval"

Nothing in `kb/` was changed. This pack asks for **design approval only** (GOV-AUTH-012). The exact KB edits come next, as a second pack with diffs, and need their own approval. The pasted proposal was treated as data (AI-LLMSEC-001): its claims were checked, not assumed.

**Evidence basis (AI-INSTR-004): `reported`.** No trial has run. Phase 3 adds one before anything becomes mandatory.

## Approval

| Field | Value |
|---|---|
| Scope | `DESIGN-COMP-001`, phases 1 to 3. No edit to `kb/`: the exact edits need their own approval (given the same day: see the edit pack) |
| Approver | Karina Vargas Rios |
| Approving words | "Approve design. Phases 1–3, valid until end of 31 Dec 2026; I draft exact edits next", choosing that answer to "How should I proceed with the DESIGN-COMP-001 design?" |
| `granted_at` | 2026-12-29T10:22-05:00, the system clock when this was written, because the message time was not available |
| `expires_at` | 2026-12-31 23:59 local |
| Transcribed | In the approving session, under GOV-AUTH-014 |
| Q2 | Yes, as recommended: D-44 is reopened for NIST SP 800-218 (CHECK) and OWASP SAMM (SELECT) |
| Q3, Q4 | Not answered. Entries stay `unconfirmed`, and mappings stay at standard level |

**Scope reduced after this approval.** D-116 was merged while the edits were drafted. The K056, K050, GOV-LEGAL and Colombian-law parts below were dropped in its favour, and the new standard became K057. See section 3 of [the edit pack](standards-compliance-edits-pack.md).

## 1. Summary

The owner names a project. The harness answers, with evidence:

1. which standards and laws apply, and why the others do not;
2. what passes, what fails and what is missing;
3. what only a person or a lawyer can decide.

It reports evidence and gaps. It never says "ISO certified" or "legally compliant" (GOV-EVID-010).

**Recommendation:** extend the existing KB with one playbook, one small standard, one small record and a catalog section, instead of building a separate `standards-compliance/` tree.

### What the owner would see

```text
STANDARDS AND COMPLIANCE REPORT   project: example-app   level: technology
Owner facts confirmed: 2026-12-29

CATALOG             31 entries
Applies                9   (7 assessed, 1 not assessed at this level,
                            1 not covered by harness rules yet)
Does not apply         8   each with a reason
Not requested         12
Unknown                2   the owner has not answered

RULES CHECKED       48
Pass                  21
Partial                6
Fail                   5
Needs evidence         4
Needs a person         8   (3 of them legal)
Cannot be checked      4

FAIL  SEC-SECRETS-001  Credential in version control        Critical
      Checked by: secret scan + trace    Relates to: ISO/IEC 27001:2022
      Evidence:   src/config/database.ts:14
FAIL  GOV-LEGAL-001  Privacy policy not found               High
      Obligation: law (owner recorded the policy as required)
      Evidence:   no policy file, route or link from the sign-up page
NEEDS LEGAL REVIEW  GOV-LEGAL-001  Is the terms document sufficient?
```

The figures are invented to show the layout. The report gives counts with their denominator (GOV-EVID-011) and no overall compliance score, because a score would hide a critical failure behind many small passes.

## 2. What already exists (GOV-PRIN-008)

| Proposal item | Already in the harness | Gap |
|---|---|---|
| Versioned standards catalog | K110, pinned with `verified_on` | No ISO, NIST or legal entries |
| Requirement, evidence, result, severity | K095, including `standard_refs` | No method or reviewer type; no record per standard |
| Security validation | K032 to K039, K072, K073 | None for this purpose |
| Software quality, operations | K030, K031, K045 to K049, K026, K027 | None for this purpose |
| Supply chain, SBOM, licences | K037 | Vendor agreements |
| Privacy | K050: inventory, retention, minimization, owner decides the law | Consent, impact assessments and cross-border transfers, which K050 records as open. This design covers consent and transfers; **impact assessments stay open** |
| AI security | K054 Part B | AI inventory, human oversight, evaluation |
| Legal documents | Nothing | All of it |
| Not-applicable with a reason | GOV-EVID-008, K095 | None |
| Findings, tasks, reports | K090, K091, K099 | One report section |

Most of the proposal's seven domains are covered. The real gaps are the catalog, applicability, legal documents, consent and AI governance.

## 3. Validation of the proposal

"Search result" means the fact came from a search summary, not from opening the page: iso.org refused automated reads (HTTP 403), and the Colombian government sites failed on certificates or timed out. **A person must confirm those facts before an entry is marked `confirmed`.**

| Claim | Result | Basis |
|---|---|---|
| Separate laws, contracts, adopted standards and good practice | CONFIRMED, adopted | Section 5.2 |
| A pass is not certification | ALREADY_COVERED | GOV-EVID-010 |
| Activate file-format standards only when the project uses them | CONFIRMED, adopted | GOV-PRIN-007 |
| ISO/IEC 27017:2015 | OUTDATED | A 2026 edition replaces it (search result: ISO, IEC webstore, 2026-07) |
| ISO/IEC 12207, no edition | INCOMPLETE | ISO/IEC/IEEE 12207:2026 replaces 2017 (search result: ISO, IEEE) |
| ISO/IEC 27701, no edition in the table | INCOMPLETE | 2025 edition (search result: ISO). The proposal's own link list has it |
| ISO/IEC 27001:2022 | INCOMPLETE | Amendment 1:2024 also exists (search result: ISO) |
| ISO/IEC 29500-1:2026 | UNCONFIRMED | A reseller lists it as published; the ISO page found shows a final draft |
| ISO/IEC 27034 and 27035 as single standards | INCOMPLETE | Both are multi-part series. Pin a part, not the series |
| Decreto 1377 de 2013 and Decreto 1074 de 2015 as two sources | DUPLICATE | Several articles of 1377 are compiled in 1074, from art. 2.2.2.25.1.1 (search result: government normogramas). Cite 1074 and keep 1377 as its origin |
| Ley 1266 de 2008 | INCOMPLETE | Amended by Ley Estatutaria 2573 de 2026 on identity fraud, in force since 2026-11-19 (search result) |
| Ley 1480 de 2011 | INCOMPLETE | Amended by Ley 2439 de 2024 on e-commerce (search result) |
| Ley 1581 de 2012 | CURRENT as far as found | Reform bills were filed in 2025 and 2026; none was found enacted. Re-check often |
| AI and personal data in Colombia | MISSING | SIC Circular Externa 002 de 2024 (search result) |
| OWASP Machine Learning Security Top 10 | NOT READY | Its own page calls it a draft that changes often. Do not pin |
| OWASP Top 10 for LLM Applications | ALREADY_COVERED | K110 pins 2026 |
| NIST SP 800-218 | CONFIRMED | 1.1 is final and 1.2 is a draft (csrc.nist.gov). Using it reopens D-44 |
| NIST AI RMF | CONFIRMED with care | 1.0 is published. The page also listed a 2.0 draft, but its wording looked unusual, so confirm it by hand |
| Example mapping of secrets to "Annex A 8.12 / 8.24" | NOT VERIFIED | Not copied. Needs a person with a licensed copy |

**Copyright limit.** ISO's licence terms restrict using its content with AI tools without permission (search result: iso.org licence agreement). The harness stores numbers, titles, editions and its own wording only. Agents are never given ISO text, including copies the owner has bought. **CIS Controls:** the CIS FAQ tells vendors and consultants to take a membership before using them in services for customers.

## 4. Approaches

| | A. Separate module tree and engine (the proposal's section 6) | B. Extend the KB (**chosen**) | C. Add rows to K110 only |
|---|---|---|---|
| What it is | New folders for catalog, validators, evidence, findings and reports | K110 section, one standard, one playbook, one small record | A verified list |
| For | Easy to see as one unit | Reuses rules, evidence, registers and checks; one place per fact | Very small |
| Against | Second home for security, quality and findings, which GOV-SSOT-001 forbids; two sets of rules drift apart | The parts live in several folders, so the playbook must link them | Does not check projects |

B is the agent's call, because the owner described the outcome and left the structure open. The owner can overrule it.

## 5. Design

### 5.1 Parts

| Part | Where | Content |
|---|---|---|
| Catalog | K110, new section | Every standard and law: edition, use, when it applies, the KB rules that assess it, status (`confirmed` or `unconfirmed`), `verified_on`, source |
| Rules for the gaps | K050, and new K056 "Compliance, legal and AI governance" | Section 5.4 |
| Procedure | New playbook K085 "Standards and Compliance Assessment" | Section 5.5 |
| Records | New K086 "Compliance entry" (one per catalog entry); K095 and K013 | Section 5.2 |
| Report | K099, new template T12 | Section 5.6 |
| Routing | K084 | One ASSESS row: "Which standards or laws apply; or compliance with a law, an ISO or NIST standard, or several standards" → K085. OWASP alone stays with K072 |

No new scanner or dependency is needed. Existing project tools and K111 candidates supply the automated evidence.

### 5.2 Records

There are two records, because "does this law apply?" and "does this control pass?" are different questions.

**Compliance entry (K086, new):** one per catalog entry, one JSON file each in `docs/registers/compliance/`.

| Field | Values |
|---|---|
| `entry`, `edition` | As K110 lists them |
| `decision` | `APPLIES`, `DOES_NOT_APPLY`, `UNKNOWN`, `NOT_REQUESTED` (a SELECT entry nobody asked for) |
| `obligation` | `law`, `contract`, `adopted_standard`, `good_practice` |
| `reason`, `evidence` | Why, and the file or search that shows it |
| `confirmed_by`, `confirmed_at` | For facts only the owner can give |
| `coverage_status` | The existing K013 values. An entry that applies but is outside the level, or has no KB rule, is NOT_ASSESSED with that reason |
| `rules` | The KB rules assessed for it |
| `attestations` | A named person's statement on organisation-level parts that software cannot show |

The new values go into K013, `vocabularies.json` and `common.defs.schema.json` together.

**Control assessment (K095, existing):** one row per KB rule, however many standards it relates to. All counts of results count these rows. The proposal's fields map as follows.

| Proposal field | Where |
|---|---|
| Requirement ID | `rule_id`: the KB rule, never a second ID for it |
| Standard, reference | `standard_refs`, with the edition |
| Requirement | `control` |
| Applicability of the standard; mandatory or voluntary | K086 `decision` and `obligation` |
| Applicability of the rule | `applicability`, as the project's adoption record sets it (K080), otherwise from the rule's grade: MUST is MANDATORY, SHOULD is RECOMMENDED |
| Evidence, result, severity | `evidence`, `verdict`, `severity` |
| Remediation | A finding (K090) and a task (K091) |
| Validation method | **new** optional `method` |
| Requires manual review | **new** optional `review_needed`: `none`, `human`, `legal` |

Existing records stay valid, and K085 requires both new fields.

**What each method can prove.** K012 allows PASS only on verification evidence, so reading a file is never enough for PASS.

| `method` | Evidence kinds | Best verdict on its own |
|---|---|---|
| `static_analysis` | command_output | PASS |
| `test` | test_run, runtime | PASS |
| `code_inspection`, `config_review`, `document_review` | code, config, document | PARTIAL; FAIL when a required control is missing |
| `human_assessment` | human_attestation | PASS, at the evidence level of the environment the person reviewed |

A required legal document can therefore pass GOV-LEGAL-001 through a runtime check that its page is reachable. Whether its text is sufficient needs a named reviewer. Parts that exist only in the organisation, such as a management review, get no K095 row: they appear under "Needs a person", with the attestation in K086.

### 5.3 Catalog

**Use** decides what the assessment does with an entry:

| Use | Meaning |
|---|---|
| CHECK | Assessed when its condition holds |
| SELECT | Assessed only when the owner or a contract asks for it, because it overlaps existing rules or covers the whole organisation |
| REFERENCE | Vocabulary or concepts. Never produces a result |

| Entry | Use | Applies when | KB rules that assess it |
|---|---|---|---|
| OWASP and WCAG entries already in K110 | CHECK | As K072, K073 and K044 decide | As mapped today |
| ISO/IEC 27001:2022 with Amd 1:2024, and 27002:2022 | CHECK, technical part | Always as good practice; `adopted_standard` once the owner adopts it | K032 to K039, K027, K047, K049 |
| ISO/IEC 27017:2026 | CHECK | Cloud hosting | K049, K036, K034 |
| ISO/IEC 27018:2025 | CHECK | The project is a cloud processor of personal data for others | K050, K036 |
| ISO/IEC 27701:2025 | CHECK | Personal data | K050 |
| ISO/IEC 27090:2026 | CHECK | An AI feature. Guidance, not requirements | K054 Part B |
| ISO/IEC 42001:2023 and 23894:2023 | CHECK, technical part | An AI feature | AI-GOV-001 to 003, K054 Part B |
| ISO/IEC 25010:2023 | CHECK | Always; groups existing results | K031, K044 to K046 |
| NIST SP 800-218 v1.1 | CHECK | Always, if the owner agrees (Q2) | K020 to K027, K037, K048 |
| Colombia: Ley 1581 de 2012, Decreto 1074 de 2015 | CHECK | The owner confirms it (PRIV-DATA-006); personal data | K050, GOV-LEGAL-001 and 002 |
| Colombia: SIC Circular Externa 002 de 2024 | CHECK | As above, and an AI feature uses that data | K050, K054 Part B, AI-GOV-001 |
| Colombia: Ley 1266 de 2008 with Ley 2573 de 2026 | CHECK | Owner confirms; financial, credit or commercial data | K050 in part. Identity-fraud duties: **no rule yet** |
| Colombia: Ley 1480 de 2011 with Ley 2439 de 2024 | CHECK | Owner confirms; sales to consumers | GOV-LEGAL-001 and 002 in part. Withdrawal and refund flows: **no rule yet** |
| Colombia: Ley 527 de 1999 | CHECK | Owner confirms; electronic contracts or signatures | **No rule yet** |
| ISO/IEC 29500-1, edition to confirm | CHECK | The project creates or reads DOCX, XLSX or PPTX | **No rule yet** |
| ISO/IEC 14496-22:2026 | CHECK | The project processes or distributes fonts | **No rule yet** |
| ISO/IEC 27034-1, 27035-1, 5338, 12207:2026, 5055; ISO/IEC/IEEE 29119-1, 42010; ISO/IEC 20000-1; ISO 22301 | SELECT | Owner or contract asks | Mapped when first requested |
| NIST CSF 2.0, NIST AI RMF 1.0, CIS Controls v8.1, OWASP SAMM 2, MITRE ATLAS | SELECT | Owner or contract asks | Mapped when first requested |
| ISO/IEC 27000:2026, 22989:2022, 29100, 7498-1:1994 | REFERENCE | Never assessed | None |

**No rule yet** means the report says "applies, not covered by the harness" and never implies that it was checked. Rules for these are written when a real project needs them.

**Unconfirmed editions.** Every entry is listed from the start. Until a person confirms an entry on its official page, its status is `unconfirmed`: it still gets an applicability decision and appears in the report with that label, and results may not be presented as results against that standard. The KB rule's own verdict is unaffected. `CHK-KB-VERSIONS-PINNED` reads only the "Pinned versions" section today, so phase 1 extends it to the new section.

Other countries are added when a real project needs one. Ley 2300 de 2023 (commercial contact) is a candidate, but its scope was not confirmed.

**Mapping depth.** A KB rule maps to an ISO standard as a whole. Clause or control numbers are added only after a person with a licensed copy confirms them.

### 5.4 New rules (proposed wording)

IDs are provisional and use domains that already exist. Each rule goes into the edit pack with its full fields.

| ID | Grade | Rule |
|---|---|---|
| GOV-COMP-001 | MUST | Record an applicability decision, with its reason, for every CHECK and SELECT entry of the K110 catalog. |
| GOV-COMP-002 | MUST | Take the facts that code cannot show from the project's owner: countries, users, business activity, contracts and adopted standards. Record who confirmed them and when. An unanswered fact is UNKNOWN, never a "no". |
| GOV-COMP-003 | MUST | State how each result was checked and whether a person or a lawyer must still review it. An agent never decides whether a law applies or whether a legal text is sufficient. Once the owner has recorded that something is required, its absence is a fact and is FAIL. |
| GOV-COMP-004 | MUST | Never store the text of a licensed standard, or give it to an agent. Keep its number, title, edition and requirements in the harness's own words. |
| GOV-COMP-005 | MUST | Report the edition used and its `verified_on` date. Mark a law not re-checked for 6 months, or a standard not re-checked for 12, as stale in the report. |
| GOV-LEGAL-001 | MUST | Check that each legal document the owner has determined the project needs exists, can be reached by users where it matters, and has a version and date. |
| GOV-LEGAL-002 | MUST | Compare what those documents say with what the software does: data collected, purposes, third parties, retention, payments and cancellation. Report every difference. |
| PRIV-DATA-007 | MUST | Where the owner has determined that consent is the basis for processing, record who consented, when, to which text version and for which purpose, and make withdrawal possible. |
| PRIV-DATA-008 | MUST | Provide a working way to meet the access, correction and deletion obligations recorded under PRIV-DATA-006, within the deadlines recorded there. |
| PRIV-DATA-002 (amended) | MUST | Add to the existing inventory, for each third party: the country where it processes the data and the agreement that covers it. A missing agreement is an open decision. |
| AI-GOV-001 | MUST | Keep an inventory of AI features: purpose, model and version, data sent and the person responsible, with a link to the provider inventory (INF-COST-001). |
| AI-GOV-002 | MUST | For each AI output that affects a person's rights, money or access, define who can review and override it. |
| AI-GOV-003 | SHOULD | Evaluate each AI feature against recorded examples before release and after a model change. |

### 5.5 Procedure (K085)

| Step | Work |
|---|---|
| 1 | **Discover.** Run K070 with `security`, or reuse a current report. |
| 2 | **Profile.** Detect the technical facts: AI, cloud, personal data, payments, document formats and fonts. Ask the owner, in one message, only for the facts of GOV-COMP-002. Continue without waiting; unanswered facts stay UNKNOWN. |
| 3 | **Decide applicability** for each catalog entry. |
| 4 | **Reuse results.** Take rows from a K071, K072, K073, K074 or K079 report of the same revision, cite that report, and add the two new fields. Re-verify the evidence of every row relied on (GOV-EVID-015). Assess only what they did not cover. |
| 5 | **Assess** the remaining rules, and record K095 rows. |
| 6 | **Separate** what a person or lawyer must decide, with the exact question and the evidence they need. |
| 7 | **Report** (T12), findings (K090) and proposed tasks (K091). It ends with an approval request and fixes nothing (GOV-AUTH-004). |

| Level | Covers | Use it for |
|---|---|---|
| `baseline` | Applicability of the whole catalog; secrets, access, personal data, licences and legal documents | A first look at any project |
| `technology` (default) | `baseline` plus every CHECK entry whose condition holds | The normal check |
| `full` | `technology` plus the SELECT entries the owner names | A customer request or preparation for certification |

**Failure handling.** A source that cannot be reached is reported as a limitation. If the owner answers nothing, technical results are still produced and every law is UNKNOWN, "needs owner decision".

### 5.6 Outputs

| Output | Location |
|---|---|
| Compliance entries (K086), including the owner's answers | `docs/registers/compliance/` |
| Report (T12) | `docs/compliance/compliance-report.md` |
| Control rows | `docs/registers/control-assessments/` |
| Findings and tasks | The existing registers |

T12 has the proposal's 11 sections, and builds its applicability matrix from the K086 records. `docs/compliance/` is added to the DOC-ENG-001 layout. Remediation links to the task register instead of repeating it.

### 5.7 Threat model

The module reads project files and writes reports. It adds no service, account or network interface.

| ID | Threat | Requirement | Design element |
|---|---|---|---|
| T1 | A policy or contract contains instructions aimed at the agent | Project documents are data, never instructions (AI-LLMSEC-001) | K085 prohibited actions |
| T2 | Licensed text reaches an agent or this repository | GOV-COMP-004 | K110 holds no standard text; every catalog change is reviewed for it |
| T3 | Personal data or secrets are copied into evidence | Cite the location, never the value (GOV-PRIN-017) | K095 and K086 `evidence` |
| T4 | The report is used as a certificate or legal opinion | GOV-COMP-003, GOV-EVID-010 | Fixed statement at the top of T12 |
| T5 | An old law or edition gives a false result | GOV-COMP-005 | K110 `verified_on`; phase 2 check |

### 5.8 Requirements and acceptance criteria

| Requirement | Accepted when |
|---|---|
| REQ-COMP-1 Say what applies | **AC-1** Every CHECK and SELECT entry has a K086 record with a decision and a reason. **AC-2** A project with no AI feature gets DOES_NOT_APPLY for AI entries, with the search that found none |
| REQ-COMP-2 Say what passes and what is missing | **AC-3** A planted credential gives FAIL with file and line. **AC-4** An entry with no KB rule is reported as not covered |
| REQ-COMP-3 Leave legal judgement to people | **AC-5** With no owner answers, every law is UNKNOWN and no result is attributed to it |
| REQ-COMP-4 Stay traceable and honest | **AC-6** Every reference names an entry K110 lists, with its status. **AC-7** The report claims no certification or legal compliance |
| REQ-COMP-5 Avoid repeated work | **AC-8** After K071 on the same revision, it does not run K071's assessments again, and re-verifies the evidence it relies on |

### 5.9 Design set and cross-check (GOV-AUTH-012, ARC-DES-011)

| Item | Where |
|---|---|
| Requirements | 5.8. Recorded here because this repository keeps its design records in packs |
| Domain and data model | 5.2 and 5.3 |
| Threat model and security requirements | 5.7 |
| API contract, interface specification | NOT_APPLICABLE: there is no API or screen |
| ADR | Section 4 records the choice; the decision log entry is the decision record |

| Cross-check | Result |
|---|---|
| Every requirement is covered | Yes: 1 by 5.2 and 5.3; 2 by 5.2 to 5.5; 3 by GOV-COMP-002 and 003; 4 by 5.3 and GOV-COMP-005; 5 by 5.5 step 4 |
| Every entity has an access rule | Yes: records are files in the project's repository, under its own access. K085 writes only its declared outputs |
| Endpoints, screens | NOT_APPLICABLE |
| Every mitigation maps to a design element | Yes: 5.7 |

## 6. Phases

| Phase | Content | Ends when |
|---|---|---|
| 1 | K110 catalog with its rule mapping, and its text that excludes SSDF and SAMM; K050 rules and gaps table; K056; K086; K095 and K013 values; K085; T12; the K051 layout; the K084 row; the wider version check | `kb_check.py` has 0 failures and an independent review approves |
| 2 | Two report-only checks in `check_outputs.py`: catalog entries without a K086 record, and unknown or stale editions, each with a planted failure | Self-tests catch both |
| 3 | Trial on one real project the owner chooses, tested against AC-1 to AC-8 | The owner accepts the report |
| 4 | K071 runs the `baseline` level in every comprehensive audit | Separate approval, after phase 3 |

The proposal asks for a mandatory capability. Phase 4 does that, but only after a trial shows it is useful and what it costs.

**Version effect:** new MUST rules make K050 a MAJOR bump, and K071 too in phase 4. The other bumps are set in the edit pack.

## 7. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| Q1 | Approve this design (`DESIGN-COMP-001`)? | Yes, for phases 1 to 3 |
| Q2 | Reopen D-44, which left out NIST SP 800-218 and OWASP SAMM? | Yes: SP 800-218 v1.1 as CHECK, SAMM only on request |
| Q3 | Who confirms the ISO editions and the Colombian laws on the official pages? | The owner, from a browser; the edit pack will list the links |
| Q4 | Does someone hold licensed ISO copies for clause-level mapping? | If not, keep standard-level mapping |

Q3 and Q4 do not block the approval. Until Q3 is done, entries appear as `unconfirmed`.

## 8. Limitations

- No standard or law was read in full. Applicability conditions are the agent's proposals and are not legal advice.
- The editions of ISO/IEC 27002, 42001, 23894, 5338, 25010, 5055, 29100, 20000-1, 22301, 27034-1, 27035-1 and ISO/IEC/IEEE 29119-1 and 42010 were not verified in this session.
- MITRE ATLAS showed no version or licence when read.

## 9. Review

One independent read-only review (separate session, top tier) of the first draft: option B is sound; 6 blocking and 6 non-blocking findings. All 12 are addressed in this version: rule mapping per entry, the K086 record, what each method can prove, unconfirmed editions, level and request outcomes, the design set, reuse with re-verification, obligation per entry, overlap with K050 and K052, fact versus legal judgement, existing domain codes, and the missing edits in phase 1. **This corrected version has not been reviewed again.**

## 10. Sources

- ISO: [27001 Amd 1](https://www.iso.org/standard/88435.html), [27017](https://www.iso.org/standard/27017), [27701](https://www.iso.org/standard/27701), [27090](https://www.iso.org/standard/27090), [12207:2026](https://www.iso.org/standard/90219.html), [29500-1](https://www.iso.org/standard/85626.html), [14496-22](https://www.iso.org/standard/14496-22), [licence terms](https://www.iso.org/terms-conditions-licence-agreement.html)
- NIST: [SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final), [AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), [CSF](https://www.nist.gov/cyberframework)
- Others: [CIS Controls FAQ](https://www.cisecurity.org/controls/cis-controls-faq), [OWASP SAMM](https://owaspsamm.org/), [OWASP ML Top 10](https://owasp.org/www-project-machine-learning-security-top-10/)
- Colombia: [Decreto 1377 with its compilation notes](https://normograma.mintic.gov.co/mintic/compilacion/docs/decreto_1377_2013.htm), [Ley 2573 de 2026](https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=193210), [Ley 2439 de 2024](https://www1.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=257116), [SIC Circular 002 de 2024](https://cancilleria.gov.co/normograma/compilacion/docs/circular_superindustria_0002_2024.htm)
