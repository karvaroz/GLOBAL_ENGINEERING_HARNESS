# Legal, Privacy and Regulatory Compliance (Approval Pack)

**Prepared:** 2026-12-29 · **Applies to:** `main` at 09963d9 (D-115) · **Input:** the owner's proposal of 2026-12-29, "Legal, Privacy, Data Protection & Regulatory Compliance" (10 domains) · **Decision ID if approved:** assigned at merge (GOV-TRC-007) · **Approver:** the KB maintainer · **Outcome:** G1 to G5 approved on 2026-12-29 ("Approve G1 to G5"), expires 2026-12-29 23:59 local; no merge or push

Nothing in `kb/`, `dist/` or the root `README.md` had changed when this pack was prepared; the approved edits were applied afterwards. The request for this work is not an approval of its edits (GOV-AUTH-014). Section 4 quotes every new rule in full and section 5 lists every file that changes.

**Not legal advice.** This pack describes engineering controls. A qualified lawyer decides which laws apply and whether a project complies.

## 1. Summary

The proposal is right about the gap. The harness can audit a project as secure and well built while its privacy policy promises a deletion that the code does not perform. No rule looks for that today.

About half of the proposal already exists under other names, so this pack adds only what is missing, in the harness's own format:

| Group | Change | Recommended |
|---|---|---|
| G1 | Four privacy rules in K050: consent, data-subject requests, third parties, trackers. One addition to the incident rules | Approve |
| G2 | A new standard, K056 Legal and Regulatory Compliance: obligations register, legal texts checked against the code, ownership, selling, marketing | Approve |
| G3 | A new reference, K115 Colombia: dated legal facts that owners and counsel can start from | Approve |
| G4 | Every general audit gets an area K, "Legal and compliance", and requests can be routed to it | Approve; needs G1 and G2 |
| G5 | The release gate asks about open legal conditions | Approve; needs G2 |

**This reopens a decision.** D-56 closed consent, impact assessments and international transfers "by design", because they depend on each country's law. G1 keeps that reasoning: the rules say what the software must be able to do once the owners have decided what applies. They do not interpret any law. Impact assessments stay closed.

## 2. What already exists

| Proposed domain | Already in the harness | Missing |
|---|---|---|
| 1. Legal documents | None | Everything: LEGAL-DOC-001, -002 |
| 2. Habeas Data rights | PRIV-DATA-006 records obligations the owners identified | The working mechanism: PRIV-DATA-008 |
| 3. Consent | None (closed by D-56) | PRIV-DATA-007, -010 |
| 4. Data lifecycle | PRIV-DATA-001 to -005: inventory, retention, deletion including backups and logs, minimization | Only that a soft-delete flag is not deletion: PRIV-DATA-008 |
| 5. Third parties | PRIV-DATA-002 lists who receives data; INF-COST-001 lists providers | Role, country, contract, own use and model training: PRIV-DATA-009 |
| 6. Security and incidents | K032 to K038; K027, where OBS-IR-004 sends notification to the owners | The reporting deadline: added to OBS-IR-004 |
| 7. IP and licences | SEC-SUPPLY-004, -006, -007 (SBOM), -010 and the D-54 licence policy | Ownership of the code, assets, brands: LEGAL-IP-001 |
| 8. Payments | BE-MONEY-001 to -004. Card data (PCI DSS) needs its own review | Terms shown to the buyer, renewal, cancellation: LEGAL-SALE-001 |
| 9. Marketing | None | LEGAL-MKT-001 |
| 10. Jurisdiction | PRIV-DATA-006, privacy only | All obligations: LEGAL-OBL-001; K115 for Colombia |
| AI addition | AI-LLMSEC-011 covers sensitive data in prompts and outputs | Provider retention and training use: PRIV-DATA-009. Ownership of generated code: LEGAL-IP-001 |

## 3. Where this pack differs from the proposal

| Proposal | This pack | Reason |
|---|---|---|
| 14 files in `standards/legal-compliance/` and a separate report folder | One new standard, one reference, additions to existing documents. Results go in the normal audit report and registers | One rule has one home (K001 §5). Separate copies of retention, licence and incident rules would drift from the existing ones |
| Five statuses, including NOT ASSESSED | The existing fields: `verdict` for a control (PASS, FAIL, PARTIAL, NOT_VERIFIED, UNVERIFIABLE, NOT_APPLICABLE) and `coverage_status` for an area (which has NOT_ASSESSED) | Same meaning. Only vocabulary values are allowed (GOV-VOC-001) |
| Fixed severity per rule, for example a missing privacy policy is always Critical | Severity stays judged by K013. A separate table states what each gap blocks (LEGAL-OBL-003) | A fixed severity conflicts with K013 and GOV-PRIN-018. The proposal itself says the auditor must evaluate the affected activity |
| Whole areas on every audit | Area K always has a coverage row; parts that do not apply are NOT_APPLICABLE with a reason | GOV-PRIN-007. A tool without users, sales or marketing has little to check |
| A new list of 12 top-level standards | Not adopted | It would renumber the KB without adding a control |

## 4. New rules

All rules: `origin: new`, source this pack. Status becomes `approved` only with the approval.

### G1. Privacy (K050, 1.0.0 → 2.0.0; K027, 1.0.0 → 2.0.0)

> **PRIV-DATA-007 · MUST.** For each purpose that the owners have determined needs the person's consent (LEGAL-OBL-001), the system:
>
> - asks for it no later than the moment of collection, and names the data and the purpose;
> - offers each optional purpose as its own choice, not pre-selected. Marketing consent is never a condition of registration or hidden in the acceptance of terms;
> - stores evidence: who, when, which purpose, which version of the text, and through which channel;
> - lets the person withdraw it free of charge and without contacting support, unless the owners recorded a reason against self-service;
> - enforces the choice on the server: processing for a withdrawn purpose stops, including at the third parties that received the data.
>
> Consent for sensitive data and for minors' data follows the extra conditions recorded in the obligations register.

> **PRIV-DATA-008 · MUST.** Where the owners have identified data-subject rights, the system or a written procedure can carry out each one: access, correction, proof of consent, withdrawal and deletion. For every request:
>
> - verify the requester's identity without collecting more data than needed;
> - find the person's data in every store of the inventory (PRIV-DATA-002), including files, logs, analytics and third parties;
> - keep what a recorded legal or contractual duty requires, name that duty, and delete or anonymize the rest;
> - pass the request on to the third parties that hold the data;
> - record the request, its deadline from the obligations register, the outcome and the reply.
>
> A record that is only marked as deleted is not deleted. Verify deletion by running it with synthetic data in an authorized environment (GOV-AUTH-003), never from the presence of an endpoint or a button.

> **PRIV-DATA-009 · MUST.** Before a third party receives personal data, record in the inventory: the data it receives and why; whether it acts on the project's behalf or for its own purposes; the countries where it stores or accesses the data; its subcontractors, where published; the contract or terms that cover the processing; how long it keeps the data and how it is deleted or exported at the end; and whether it uses the data for its own purposes or to train models. This includes hosting, analytics, error tracking, messaging, payment and AI model providers. A recipient found in the code, configuration or network traffic but not in the inventory is a finding. Whether a transfer to another country is allowed is the owners' determination.

> **PRIV-DATA-010 · SHOULD.** Keep a list of the cookies, local storage, pixels and SDKs that the interface loads, with the provider, purpose, lifetime and whether each collects personal data. Compare it with what a browser actually loads before and after the user chooses. Where the owners determined that a tracker needs consent, it does not load before the choice.

> **Added to OBS-IR-004:** Record when the incident was detected and when the responsible person or area learned of it. Take each reporting deadline from the obligations register, or, where it has none, ask the owners at once, and put the deadline in the incident record.

### G2. Legal and Regulatory Compliance (new K056, 1.0.0; new domain code `LEGAL`)

> **LEGAL-OBL-001 · MUST.** Keep an obligations register in the project's owner artifact, by default `docs/registers/legal-obligations.md`. It first records the facts: where the company is established, where the product is offered, where its users are, the kinds of personal data, whether minors use it, what is sold and to whom, and the sector. Then, for each obligation: the legal source and article, the requirement in one sentence, any deadline or figure, who determined that it applies and when, the control that meets it, the evidence, and the next review date.
>
> An agent may propose entries, for example from a jurisdiction reference such as K115, and marks them PROPOSED. Only the owners or their counsel determine that an obligation applies or does not. This extends PRIV-DATA-006 to every legal area.

> **LEGAL-OBL-002 · MUST.** An agent reports whether a control exists and works. It never states that a project, document or contract is legally compliant, sufficient or valid. A question that needs legal judgement is listed for counsel as a precise question with the facts found, and its control is NOT_VERIFIED until a named person answers. Legal judgement includes: the legal basis; the wording of consent, policies and terms; the lawfulness of transfers; the justification of retention periods; ownership under contracts; and which sector rules apply.

> **LEGAL-OBL-003 · MUST.** A gap in an obligation determined to apply blocks what it affects, not automatically the whole release:
>
> | Gap | Blocks, until resolved or decided |
> |---|---|
> | Personal data collected without the required notice or consent, or without evidence of it | The affected collection or processing |
> | A published legal text contradicts what the system does | The release of the affected feature |
> | A required legal text is missing | Production release of the functions it covers |
> | No working way to handle a required data-subject request | Production release that adds personal data |
> | Personal data goes to an undocumented third party | That integration |
> | Price, renewal or cancellation terms are missing or misleading | The affected sale |
> | No working opt-out | The affected promotional messages |
> | Personal data is exposed | Handled at once as an incident (K027) |
>
> Severity is judged separately by K013. The owners may accept a gap only through a waiver (K015) that names the obligation and records who advised them.

> **LEGAL-DOC-001 · MUST.** Compare each published legal text (privacy or data-treatment policy, privacy notice, terms, cookie, subscription and refund texts) with the system. List its factual claims, such as the data collected, purposes, recipients, retention, deletion, security measures, cancellation and refunds, and trace each to code, configuration, data or an observed behaviour. A claim the system contradicts is a finding, and so is a practice the text leaves out. The existence of a document is never a PASS.

> **LEGAL-DOC-002 · SHOULD.** Version every published legal text with its effective date and keep earlier versions. Record which version each user accepted or was shown. A change to who is responsible for the data or to the purposes goes to the owners, who decide whether users must be told or asked again.

> **LEGAL-IP-001 · MUST.** Record who owns the software and on what basis: a reference to the written agreement for employees, contractors and agencies, never its content. Record the licence or permission for third-party images, fonts, icons, templates, text and brand names, and keep the notices they require. Record which AI tools generate shipped code or content, and the terms that govern their output. A contributor or asset with no recorded basis is a finding. Software dependencies stay under SEC-SUPPLY-004 and -010.

> **LEGAL-SALE-001 · MUST.** Where the product sells to users, verify in the running flow, or in code when no environment is authorized, that:
>
> - before payment the buyer sees the seller's identity, the total price with taxes and charges, the billing period, the renewal terms and what happens when a trial ends;
> - the buyer accepts by an explicit action, never by silence or a pre-selected option, and the acceptance is stored;
> - the buyer can cancel in the product, cancellation stops later charges, and access afterwards matches the terms;
> - refunds, withdrawal and payment reversals work as the terms and the obligations register say;
> - receipts, payment history and subscription status agree with the payment provider.

> **LEGAL-MKT-001 · MUST.** Separate promotional messages from messages needed to provide the service. Before each promotional send, on any channel, the server checks the person's consent, their preferences, the suppression list and the permitted sending times in the obligations register. Each message offers a working way to stop. An opt-out takes effect on every system that sends, and importing a contact list never removes it. Sensitive data is not used for targeting unless the obligations register permits it.

### G3. Colombia (new reference K115, 1.0.0)

The table below becomes K115. It gives facts to start from, not a determination that they apply. Each row carries its source and the date it was read, and the document is reviewed every 6 months or when a listed change is adopted. Other countries get their own reference when a project needs one.

| Subject | What the text says | Source, read 2026-12-29 |
|---|---|---|
| Consent | Asked for no later than at collection, stating the data and all specific purposes. Silence is never consent. Proof must be kept. A change of purpose needs new consent | Decree 1074 of 2015, arts. 2.2.2.25.2.2, .2.4, .2.5 |
| Sensitive data | Prohibited except in listed cases. The person is told they need not agree, and no activity may depend on supplying it | Law 1581 of 2012, art. 6; Decree 1074, art. 2.2.2.25.2.3 |
| Minors | Prohibited except for public data and under stated conditions, with the legal representative's authorization after hearing the minor | Law 1581, art. 7; Decree 1074, art. 2.2.2.25.2.9 |
| Queries (access) | 10 business days, extendable by up to 5 with reasons | Law 1581, art. 14 |
| Claims (correct, update, delete) | 15 business days, extendable by up to 8 with reasons. The record is marked "reclamo en trámite" within 2 business days | Law 1581, art. 15 |
| Limits on deletion | Not available while the person has a legal or contractual duty to stay in the database. The means to ask must be free and easy to reach | Decree 1074, art. 2.2.2.25.2.6 |
| Retention | Only as long as reasonable and necessary for the purpose; procedures for retention and deletion must be documented | Decree 1074, art. 2.2.2.25.2.8 |
| Treatment policy | Minimum content: who is responsible and contact details, processing and purposes, rights, who handles requests, procedure, effective date and database validity period | Decree 1074, art. 2.2.2.25.3.1 |
| Transfer or transmission | Transfer: the recipient is itself responsible for the data. Transmission: the recipient processes on the sender's behalf. Transfers follow art. 26 of Law 1581. An international transmission needs neither notice nor consent when the required contract exists | Decree 1074, arts. 2.2.2.25.1.3, .5.1, .5.2 |
| Security incidents | Both the responsible party and the processor must inform the authority | Law 1581, arts. 17(n), 18(k) |
| Incident deadline | Report in the national database registry (RNBD) within 15 business days of detection and of the responsible person or area being told | SIC External Circular 001 of 2016 |
| Who must register databases | Companies and non-profits with total assets above 100,000 UVT, and public entities | Decree 1074, art. 2.2.2.26.1.2 (amended by Decree 90 of 2018) |
| Online sales | Seller identity, total price with taxes, payment methods, withdrawal right, contract terms available at all times, order summary, express acceptance. Clauses that treat silence as consent to pay are prohibited. A visible link to the consumer authority | Law 1480 of 2011, art. 50, as amended by Law 2439 of 2024 |
| Withdrawal | 5 business days, with exceptions that include services already begun with the buyer's agreement. Money back within 15 calendar days | Law 1480, art. 47, as amended; Constitutional Court C-192 of 2026 applies the 15 days to every sale type in the article |
| Recurring charges | The consumer may reverse payments for periodic services made by pre-authorized automatic debit, without giving a reason, on the terms the Government sets | Law 1480, art. 51, par. 2 |
| Minimum-stay clauses | Only when expressly agreed, in exchange for a substantial advantage, for up to one year, with exceptions | Law 1480, art. 41 |
| Promotional messages | SMS, app or web messages, email and calls only Monday to Friday 7:00 to 19:00 and Saturday 8:00 to 15:00, never on Sundays or public holidays. Consent cannot be forced by a purchase. An easy way to stop | Law 2300 of 2023, arts. 3 and 5; exceptions in art. 8 |
| Identity theft | Duties for telecoms, lenders and businesses with that role towards impersonated people | Law 2573 of 2026, art. 1 |
| Software copyright | Protected like a literary work. Registration is not required; it is evidence | Andean Decision 351 of 1993, arts. 23, 52, 53 |
| Work by employees and contractors | Economic rights are presumed transferred only if the contract is in writing, and only as far as the hirer's usual activities at the time require | Law 23 of 1982, art. 20, as amended by Law 1450 of 2011, art. 28 |
| Assignment of rights | Must be in writing. With no term stated it lasts 5 years; with no territory stated it covers only the country where it is made | Law 23 of 1982, art. 183, as amended by Law 1450, art. 30 |

**Compared with the proposal.** Its Colombian claims that were checked hold. It leaves out Law 2300 of 2023 (sending hours), Law 2439 of 2024 (named only as "subsequent legislation"), Law 2573 of 2026 and the written-contract condition for ownership. These have the most direct effect on code and contracts.

**Open points that K115 will list as unresolved:**

1. Whether the 15-business-day period binds a company below the registry threshold. The duty in Law 1581 has no size limit; the period was read only in the registry rules. Question for counsel.
2. The current consolidated text of the SIC circular was not read, only the 2016 text. The SIC has published a draft that rewrites its Title V (reported by Forvis Mazars); no evidence was found that it was adopted.
3. A bill to reform Law 1581 (282 of 2026, House) appears in search results as still in progress. Its official status was not confirmed.
4. Law 1266 of 2008 (credit data) and the cookie position of the SIC were not checked in the source.

**How the sources were read.** Laws from the Senate's compilation (secretariasenado.gov.co), Decree 1074 and the circular from the DIAN's compilation (normograma.dian.gov.co), C-192 from the Constitutional Court, Decision 351 from the copyright office. Función Pública and SUIN were not used, because their certificates could not be validated.

### G4. Audits and routing

| Document | Change |
|---|---|
| K071 (8.0.0 → 9.0.0) | Area **K. Legal and compliance**: obligations register, legal texts against the system, consent, data-subject requests, third parties, trackers, ownership and assets, sales, marketing. Standards K050, K056, and K115 when Colombia is among the recorded or proposed jurisdictions. "A–J" becomes "A–K" throughout. K071 assesses the area itself; there is no new playbook. The legal part of privacy moves from area B to area K, while access control and exposure of personal data stay in B. The report ends the area with the questions for counsel |
| K084 (3.0.0 → 4.0.0) | New facet `legal`: legal texts, consent, sales or subscriptions, promotional messages, trackers, ownership or a new jurisdiction → K056, K050, and K115 for Colombia. New ASSESS row: legal, privacy or compliance review → K071 limited to area K |
| K070 (next MINOR) | Inventory item 16 also records the countries and the third parties that receive personal data, as far as the repository shows them |

### G5. Release gate

Added to QA-REL-001 in K045 (next MAJOR):

> - where an obligations register exists or LEGAL-OBL-001 requires one: no open gap blocks a function in this release (LEGAL-OBL-003), and questions waiting for counsel are listed with the owners' decision to proceed or not;

## 5. Files that change

| Group | Files |
|---|---|
| G1 | `kb/03-standards/privacy-and-data-protection.md`, `kb/02-lifecycle/incident-response.md`, `discovery/gap-register.md` (GAP-PRIV) |
| G2 | New `kb/03-standards/legal-and-regulatory-compliance.md`; `kb/01-governance/vocabularies.json`, `kb/01-governance/classification-vocabularies.md` and `kb/06-schemas/common.defs.schema.json` (domain `LEGAL`); `kb/01-governance/ssot-registry.md` and `kb/03-standards/documentation.md` (home of the register) |
| G3 | New `kb/08-references/legal-reference-colombia.md` |
| G4 | `kb/05-playbooks/engineering-audit.md`, `work-routing.md`, `project-discovery.md` |
| G5 | `kb/03-standards/testing-and-quality-assurance.md` |
| G2 (amendment, approved 2026-12-29) | `kb/tools/kb_check.py`: `LEGAL` in the two code lists |
| All | `kb/00-meta/catalog.json`, `kb/00-meta/README.md`, `README.md` (counts), `dist/adapters/` (regenerated), `discovery/decision-log.md` |

481 rules become 493: 10 MUST and 2 SHOULD are added. No rule, file or check is removed. The installed adapter copy in the owner's home folder is not touched by this approval.

## 6. Not proposed

- **New automated checks.** Finding legal files, trackers or personal-data columns by pattern gives many false results, and a green check would suggest compliance. First use area K on one real project, then decide which checks are worth building.
- **Impact assessments.** Still closed under D-56 until an owner's register requires one.
- **PCI DSS.** Still a separate security review (K055).
- **Templates for policies or contracts.** That is legal drafting.

## 7. Evidence and limits (AI-INSTR-004)

- **Basis:** `reported`. The gaps were read in the KB. No project audit was examined to show the harm, and no trial has run, so the effect is unproven.
- **Baseline:** `kb_check.py` on this branch before any edit: 28 pass, 0 fail, 1 existing warning (CHK-KB-DPREF).
- **Cost:** every general audit gets one more area. For a project with users and sales this is real extra work, and it will produce questions that only a lawyer can close.

## 8. After approval

Apply G1 to G5 on this branch, run `kb_check.py`, regenerate the adapters, then have a separate session review it (CQ-REVIEW-007). Merging and pushing need their own approval.

**Approval requested:** groups G1 to G5, or a subset, with an expiry date.

## Addendum: G6, corrections after the independent review

**Prepared:** 2026-12-29, after the review of 3db8898 (request changes: 5 blocking, 10 non-blocking). **Outcome:** approved on 2026-12-29 and applied, expires 2026-12-29 23:59 local; no merge or push. The author checked every finding against the files and, for the legal rows, against the law texts; all of them hold. Where this table differs from sections 4 and 5, it replaces them.

| # | Target | Change | Why |
|---|---|---|---|
| B1 | K070 `version` | 2.1.0 becomes 3.0.0 | Item 16 widens a mandatory procedure step, which K001 §2.1 makes MAJOR. "Next MINOR" in section 4 was wrong |
| B2 | K071, completion criterion and its copy in the skill block | "Area K lists the questions for counsel, or says that there are none, or its coverage row says why it was not assessed" | An audit limited to another area could not meet the criterion |
| B3 | K115, Promotional messages | Replace "never on Sundays or public holidays." with "not on Sundays or public holidays; other hours only if the consumer asks for them expressly, in a separate, later document. Art. 3 also limits frequency: after direct contact, not through several channels in the same week, nor more than once a day. It is written for debt collectors, and art. 5 extends the law to commercial messages in the same terms; whether the frequency limit reaches advertising is a question for counsel." | The row gave only the hours |
| B4 | K115, Software copyright and Assignment of rights | "Registration is not required" becomes "Registration of the work is not required". Add to Assignment: "The act of transfer, and any exclusive contract, must be registered to be effective against third parties. A general transfer of future works has no effect." | Art. 183 requires registration of transfers; a reader would have concluded the opposite |
| B5 | K084, ASSESS row for legal, privacy or compliance reviews | "K071, limited with `focus_areas` to area K; for a privacy review, also area B, limited to personal data" | Access to personal data and its exposure stay in area B, so a privacy review would have skipped them |
| N2 | K056, LEGAL-OBL-003 | Add at the end: "An ongoing exposure of personal data is never accepted by waiver." | The waiver sentence also covered the exposure row |
| N3 | K056, LEGAL-OBL-001 | Add after the first paragraph: "The register may hold only the facts once the owners confirm that no obligation applies." | The rule has no lighter form for a small tool. The release-gate text stays as it is |
| N4 | K056, LEGAL-MKT-001 | "the person's consent" becomes "the person's consent where it is required" | PRIV-DATA-007 requires consent only where the owners determined that it is needed |
| N5 | K115, Identity theft | "Duties for telecoms, lenders and businesses with that role to protect impersonated people from negative credit reports and debt collection. In force within six months of promulgation; two paragraphs of art. 5 at once" · Law 2573 of 2026, arts. 1, 5 and 13 | The duties are in art. 5, and the subject was missing |
| N6 | K115, Withdrawal | "For seller-financed, timeshare, non-traditional and distance sales: 5 business days from delivery, or from signing for services, with exceptions that include services already begun with the buyer's agreement. Money back within 15 calendar days after the buyer uses the right, gives the correct data and returns the product" | The scope and the start of both periods were missing |
| N7 | K115, Work by employees and contractors | "Economic rights are presumed transferred" becomes "Unless agreed otherwise, economic rights are presumed transferred" | Condition in art. 20 |
| N8 | K115, Minimum-stay clauses | Add: "The provider must also offer an option without a minimum stay. Leaving early costs only the proportional part of the subsidy." | Conditions in art. 41 |
| N9 | K115, Online sales | Begin with "For sellers located in Colombia:" | Scope of art. 50 |
| N10 | K115, Security incidents | "When security codes are violated and there are risks in managing the data, both the responsible party and the processor must inform the authority" | The trigger was missing |

N1 asked for a "Deviations" row in the decision log. It changes no approved text and is done.

**Files:** K056, K070, K071, K084, K115, this pack and the decision log. `dist/adapters/` is regenerated only if its check asks for it.

**Version effect:** only B1. The other versions already belong to this unmerged change.

**Evidence basis (AI-INSTR-004):** `reported` (independent review), confirmed by reading. No trial ran.

**After approval:** apply, run `kb_check.py`, and have the same reviewer check the changed parts (CQ-REVIEW-008). Merging and pushing still need their own approval.

**Decision G6 (B1 to B5, N2 to N10):** ☑ Approve ☐ Reject — *Notes:* "Approve G6. Apply all 14 fixes here and have the same reviewer recheck; no merge or push", 2026-12-29 (D-NEXT)

## Addendum: G7, two optional clarifications after the re-review

**Prepared:** 2026-12-29, after the re-review of 303c061 (approve: 0 blocking, 2 non-blocking). **Outcome:** approved on 2026-12-29 and applied, expires 2026-12-29 23:59 local; merge to local `main` approved, no push.

| # | Target | Change | Why |
|---|---|---|---|
| C1 | K056, LEGAL-OBL-001 | "The register may hold only the facts once the owners confirm that no obligation applies; it then records who confirmed it and when." | Every other determination records who made it and when |
| C2 | K115, Identity theft | "In force within six months of promulgation" becomes "In force within six months of promulgation (Diario Oficial of 20 May 2026)" | A reader cannot tell whether the period has ended |

**Version effect:** none, because the change is not merged. **Evidence basis (AI-INSTR-004):** `reported` (independent re-review).

**Decision G7 (C1 and C2):** ☑ Approve ☐ Reject — *Notes:* "Approve G7, merge. Apply both clarifications, get them rechecked, merge to local main; no push", 2026-12-29 (D-NEXT)
