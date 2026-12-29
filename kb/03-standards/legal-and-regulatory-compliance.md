---
id: K056
title: Legal and Regulatory Compliance
layer: standard
domains: [LEGAL, PRIV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K012, K013, K015, K050]
related: [K017, K027, K037, K045, K054, K055, K071, K084, K100, K115]
sources: [discovery/legal-compliance-pack.md, decision-log D-116, discovery/legal-wiring-pack.md, decision-log D-NEXT]
supersedes: []
---

# Legal and Regulatory Compliance

## Purpose

Software can be secure and well built and still break the law or its own published promises. This standard covers what engineering can check: that the obligations are known, that published legal texts match what the system does, and that ownership, sales and promotional messages have working controls.

It interprets no law and is not legal advice. The owners or their counsel decide what applies; agents supply facts and evidence.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| PRIV-DATA-001 to PRIV-DATA-010 | Personal data: inventory, retention, consent, requests, third parties, trackers (K050) |
| OBS-IR-004 | Incidents that affect personal data (K027) |
| SEC-SUPPLY-004, SEC-SUPPLY-007, SEC-SUPPLY-010 | Dependency licences, SBOM and licence policy (K037) |
| BE-MONEY-001 to BE-MONEY-004 | Moving and storing money (K055) |
| AI-LLMSEC-011 | Sensitive data in prompts, context and outputs (K054) |
| GOV-EVID-008 | A part that does not apply is NOT_APPLICABLE, with a reason |

Jurisdiction references: K115 (Colombia). A country without one has no starting list; say so in the report (GOV-PRIN-020).

Not covered: card data (PCI DSS), which needs its own security review (K055), and the drafting of policies or contracts.

## Register layout

The default register, `docs/registers/legal-obligations.md`, has a "Facts" section and one obligations table with these columns:

| ID | Obligation | Source | Requirement | Status | Decided by | Decided on | Control | Evidence | Next review |
|---|---|---|---|---|---|---|---|---|---|

Status is PROPOSED, APPLIES or DOES_NOT_APPLY. Only an entry decided by the owners or their counsel leaves PROPOSED. Dates are YYYY-MM-DD.

A register that holds only the facts has, in place of the table, the line "No obligation applies. Confirmed by: *name or role*. Date: YYYY-MM-DD. Next review: YYYY-MM-DD."

A project with its own register keeps its format (GOV-SSOT-002); the check then reports that it could not read it.

## Rules

### LEGAL-OBL-001 · MUST

Keep an obligations register in the project's owner artifact, by default `docs/registers/legal-obligations.md`. It first records the facts: where the company is established, where the product is offered, where its users are, the kinds of personal data, whether minors use it, what is sold and to whom, and the sector. Then, for each obligation: the legal source and article, the requirement in one sentence, any deadline or figure, who determined that it applies and when, the control that meets it, the evidence, and the next review date.

The register may hold only the facts once the owners confirm that no obligation applies; it then records who confirmed it and when.

An agent may propose entries, for example from a jurisdiction reference such as K115, and marks them PROPOSED. Only the owners or their counsel determine that an obligation applies or does not. This extends PRIV-DATA-006 to every legal area.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** The register has the facts, and each determined entry names who determined it and when.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-LEGAL-REGISTER
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack). Check added on 2026-12-29 (D-NEXT).

### LEGAL-OBL-002 · MUST

An agent reports whether a control exists and works. It never states that a project, document or contract is legally compliant, sufficient or valid. A question that needs legal judgement is listed for counsel as a precise question with the facts found, and its control is NOT_VERIFIED until a named person answers. Legal judgement includes: the legal basis; the wording of consent, policies and terms; the lawfulness of transfers; the justification of retention periods; ownership under contracts; and which sector rules apply.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Report review: no statement of legal compliance; questions for counsel are listed.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).

### LEGAL-OBL-003 · MUST

A gap in an obligation determined to apply blocks what it affects, not automatically the whole release:

| Gap | Blocks, until resolved or decided |
|---|---|
| Personal data collected without the required notice or consent, or without evidence of it | The affected collection or processing |
| A published legal text contradicts what the system does | The release of the affected feature |
| A required legal text is missing | Production release of the functions it covers |
| No working way to handle a required data-subject request | Production release that adds personal data |
| Personal data goes to an undocumented third party | That integration |
| Price, renewal or cancellation terms are missing or misleading | The affected sale |
| No working opt-out | The affected promotional messages |
| Personal data is exposed | Handled at once as an incident (K027) |

Severity is judged separately by K013. The owners may accept a gap only through a waiver (K015) that names the obligation and records who advised them. An ongoing exposure of personal data is never accepted by waiver.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Release readiness record compared with the open gaps in the register.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).

### LEGAL-DOC-001 · MUST

Compare each published legal text (privacy or data-treatment policy, privacy notice, terms, cookie, subscription and refund texts) with the system. List its factual claims, such as the data collected, purposes, recipients, retention, deletion, security measures, cancellation and refunds, and trace each to code, configuration, data or an observed behaviour. A claim the system contradicts is a finding, and so is a practice the text leaves out. The existence of a document is never a PASS.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Claim list with the evidence for each claim.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).

### LEGAL-DOC-002 · SHOULD

Version every published legal text with its effective date and keep earlier versions. Record which version each user accepted or was shown. A change to who is responsible for the data or to the purposes goes to the owners, who decide whether users must be told or asked again.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Version history of each text, and acceptance records that carry the version.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).

### LEGAL-IP-001 · MUST

Record who owns the software and on what basis: a reference to the written agreement for employees, contractors and agencies, never its content. Record the licence or permission for third-party images, fonts, icons, templates, text and brand names, and keep the notices they require. Record which AI tools generate shipped code or content, and the terms that govern their output. A contributor or asset with no recorded basis is a finding. Software dependencies stay under SEC-SUPPLY-004 and -010.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Ownership record compared with the contributors and the assets in the repository.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).

### LEGAL-SALE-001 · MUST

Where the product sells to users, verify in the running flow, or in code when no environment is authorized, that:

- before payment the buyer sees the seller's identity, the total price with taxes and charges, the billing period, the renewal terms and what happens when a trial ends;
- the buyer accepts by an explicit action, never by silence or a pre-selected option, and the acceptance is stored;
- the buyer can cancel in the product, cancellation stops later charges, and access afterwards matches the terms;
- refunds, withdrawal and payment reversals work as the terms and the obligations register say;
- receipts, payment history and subscription status agree with the payment provider.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Purchase, renewal, cancellation and refund run in an authorized environment (GOV-AUTH-003), or code review.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).

### LEGAL-MKT-001 · MUST

Separate promotional messages from messages needed to provide the service. Before each promotional send, on any channel, the server checks the person's consent where it is required, their preferences, the suppression list and the permitted sending times in the obligations register. Each message offers a working way to stop. An opt-out takes effect on every system that sends, and importing a contact list never removes it. Sensitive data is not used for targeting unless the obligations register permits it.

- **Concepts:** —
- **Sources:** discovery/legal-compliance-pack.md; decision-log D-116
- **Origin:** new
- **Status:** approved
- **Verification:** Send path review, and an opt-out and an out-of-hours send tested with synthetic data.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-116, legal compliance pack).
