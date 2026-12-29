# Every Rule Has a Proof: Exact Rule Changes for E1 to E3 (Approval Pack)

**Prepared:** 2026-12-29 · **Applies to:** `main` at 693f0ce (D-121) · **Task:** TASK-ENF-002, under APR-ENF-002 · **Input:** decisions E1, E2 and E3 of [DESIGN-ENF-001](../docs/design/rule-enforcement.md) · **Decision ID if approved:** assigned at merge (GOV-TRC-007) · **Approver:** the KB maintainer · **Outcome:** G1 to G4 approved in full on 2026-12-29, with the recommended answer to each of the eight questions (APR-ENF-005, decision-log D-122)

When this pack was written, nothing in `kb/` or the root `README.md` had changed. The design approval accepted the direction of E1 to E3. It did not approve this wording, and the request for this pack is not an approval of its edits (GOV-AUTH-014).

## 1. Summary

- **Results must pass.** 43 rules say "assess" or "verify". When an app is built or changed, an assessment that says "no" is no longer enough. Each rule gets a yes-or-no condition. Two rules cannot have one, and move to another group.
- **Analyses must be finished.** 22 rules, including those two, ask for an analysis. It must be complete, and every finding needs a decision or a task.
- **"Application" is meant broadly.** It includes scripts, jobs, workflows and configuration, also in this repository, so that nothing escapes by its name (question 8).
- **Missing proofs are visible.** When a proof cannot be produced yet, the task and the pull request list the rule as `PROOF_NOT_AVAILABLE`. It never reads as passed.
- **Unknown technology stops the work.** You are asked first: write its profile, or continue as "partly enforced"?
- **Five wrong check names are settled.**

**At first, almost every marked rule will be `PROOF_NOT_AVAILABLE` or need new tests.** You will see long lists. A known breach stops the task from the first day, until it is fixed or you grant a waiver.

**You will also notice:** tasks wait for you when a value is missing, such as a login limit, and when sign-in, permissions or legal matters need your decision. This repository uses Python, which has no profile, so you will be asked about it once.

**What does not change:** audits, your approval gates, and checks that already block.

| Group | Change | Recommended |
|---|---|---|
| G1 | One general rule and one document with the pass conditions | Approve |
| G2 | One rule, two vocabularies and the area states | Approve |
| G3 | One new step in the routing playbook | Approve |
| G4 | Five check names corrected | Approve |

G1 and G2 depend on each other: approve both or neither. G3 needs G2. G4 stands alone.

## 2. How to read the edits

- Each edit shows the file, the old text and the new text. The old text is copied from the file and occurs there exactly once.
- An edit that only adds text repeats the line it is placed next to.
- Section 7 lists version numbers, front matter and README counts together.

## 3. Group G1: the result must pass (E1)

### Where the general rule belongs

K014 (Definition of Done), as **GOV-DOD-007**. The numbers 001 to 006 are used, and 007 is free.

| Candidate | Why, or why not |
|---|---|
| **K014** | Chosen. It says what must be true before a task is done, which is what E1 changes. K084 and K082 load it, so it reaches every task |
| K012 (evidence) | It says how to prove a claim, not what must be true |
| K032 (security baseline) | Seven of the 43 rules are about AI, legal, privacy, accessibility or interfaces, and live elsewhere |
| K001 (conventions) | It tells authors how to write rules. It does not bind the agents that build apps |

### Where the pass conditions live

In one new document, **K058**, `kb/03-standards/assessment-pass-conditions.md`.

- The 43 rule texts stay as they are. They keep the obligation, and K058 holds only the condition (GOV-SSOT-001).
- The rule map (`kb/policy/rule-proof-map.csv`) stays the owner of the choice between "result must pass" and "analysis complete". It may hold only IDs and known values, so the conditions cannot live there.
- K014 is loaded for every request. A table of this size there would be read even for a question. K058 is loaded only when an app is built or changed.
- A field in each rule would mean 43 edits and a change to the rule format (K001, K097).

### Edit G1-1 · `kb/01-governance/definition-of-done.md` (GOV-DOD-007 and GOV-DOD-008)

GOV-DOD-008 belongs to group G2 and is explained in section 4. Both are shown here because they are added at the same place.

**Old text**

~~~text
### GOV-DOD-006 · MUST
~~~

**New text**

~~~text
### GOV-DOD-007 · MUST

When a task builds or changes an application, the result of each rule marked "result must pass" in the rule map (`kb/policy/rule-proof-map.csv`) must pass. Writing the assessment is not enough. For each rule marked "analysis complete, findings settled", the analysis is complete, and each finding is fixed, covered by a waiver, or has a task or a recorded disposition (GOV-TRC-002). Both groups are "marked rules" below.

An application is anything that runs or is delivered: a program, script, function, job, workflow, configuration, infrastructure definition, or text published to users. Internal documents and records are not. When it is unclear, it is an application.

- **Condition.** For a "result must pass" rule, the pass condition that K058 states is true for everything the change adds, alters or newly exposes, or whose behaviour, protection or truth it can affect. For a new application, it is true for the whole application.
- **Evidence.** It is recorded by rule ID and commit (GOV-EVID-001), and a reviewer who is not the author confirms it (GOV-AUTH-011).
- **Owner.** When a rule applies through the `auth` or `legal` facet (K084) and its proof includes a review, the reviewer reports and the owner decides, once for the whole group. This holds for PROOF_NOT_AVAILABLE too.
- **Rules left out.** Each marked rule that is left out or NOT_APPLICABLE is listed with its reason, and a reviewer who is not the author confirms it (GOV-EVID-008). Rules left out because the same trigger was not raised may share one reason. Only the owner rules out a whole facet that was declared or that the diff touches. When it is unclear whether a rule applies, it applies.
- **Breach.** A condition that is not true is a breach. It is fixed, or covered by a waiver where K015 allows one.

A pass condition never narrows its rule: where the rule text asks for more, the rule text decides. GOV-DOD-008 says what each result means for the task.

In an audit or other read-only work, the literal reading of these rules stays: the assessment is complete, and a failed assessment becomes a finding.

- **Concepts:** C063
- **Sources:** docs/design/rule-enforcement.md §7; discovery/rule-enforcement-pack.md; decision-log D-120
- **Origin:** decision
- **Status:** approved
- **Verification:** The task or its report gives, for each marked rule, the result with its evidence, the later step at which it is due, or the reason why it was left out; the reviewer compares the list with the rule map and the diff.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-DOD-008 · MUST

Each rule in the scope that K100 states gets one `rule_result` (K013) when it applies to a task. Each area is REPORTING or ENFORCED (`area_state`, K013), as recorded in K100. The `blocks` column of the rule map says when a result is due. For the rules that GOV-DOD-007 covers, the result decides whether that step may happen, for example whether the task may move to VERIFIED ("before done") or the release may start ("before release"):

| Result | REPORTING area | ENFORCED area |
|---|---|---|
| PASSED | Yes | Yes |
| NOT_APPLICABLE | Yes, when a reviewer who is not the author has confirmed the reason | The same |
| PROOF_NOT_AVAILABLE | Yes, when a reviewer who is not the author has confirmed the reason and answered for the rule, citing a file and line or a captured result | No |
| FAILED | No | No |
| NOT_RUN, BLOCKED, INCONCLUSIVE | No | No |

- A rule can have several parts. Its result is that of its worst part, in this order: FAILED; then NOT_RUN, BLOCKED or INCONCLUSIVE; then PROOF_NOT_AVAILABLE; then PASSED. A NOT_APPLICABLE part is left out of this order and listed. Every part that is not PASSED is named.
- A result that is due at a later step does not stop the task from being VERIFIED. The task, its report and the pull request list the rule by ID as due at that step, never as passed. A breach that is already known is FAILED now, also when the result is due later, and it stops the task.
- "No" holds until the cause is resolved, or a waiver that K015 allows covers the rule. When the reviewer's answer is that the rule is not met, the result is FAILED.
- Every result other than PASSED is listed by rule ID in the task, its report and the pull request before the merge is decided. NOT_APPLICABLE and PROOF_NOT_AVAILABLE are listed with their reason.
- PROOF_NOT_AVAILABLE is never counted, shown or summarized as passed, met or verified. A test that the task could write and run now is not unavailable: it is NOT_RUN.
- For a rule that GOV-DOD-007 does not cover, a REPORTING area shows NOT_RUN, BLOCKED and INCONCLUSIVE without stopping the task. The other rows apply.
- REPORTING relaxes nothing. A check that K100 lists as blocking, the project's own merge gate and every human approval gate keep blocking.
- A report calls a project "fully enforced" only when every applicable rule has a working proof (K100), every technology it uses has a profile, and every check that covers only part of its rule is completed by another proof. Otherwise the report says "partly enforced" and lists what is missing.

- **Concepts:** C063
- **Sources:** docs/design/rule-enforcement.md §6 and §9; discovery/rule-enforcement-pack.md; decision-log D-120
- **Origin:** decision
- **Status:** approved
- **Verification:** The rule IDs whose result is not PASSED or is due later are the same in the task, the report and the pull request, and no summary counts them as passed; K100 gives the state of each area.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-DOD-006 · MUST
~~~

### Edit G1-2 · `kb/01-governance/definition-of-done.md` (checklist)

GOV-DOD-001 already lets a task advance only when each checklist item is met. The new item connects the marked rules to that gate.

**Old text**

~~~text
| U11 | Limitations and unverified items are reported | GOV-PRIN-020 |
~~~

**New text**

~~~text
| U11 | Limitations and unverified items are reported | GOV-PRIN-020 |
| U12 | Application changes: each marked rule has a result that lets the task advance, or is due at a later step. The item's note lists by ID every rule whose result is not PASSED, with the reason, and every rule due later | GOV-DOD-007, GOV-DOD-008 |
~~~

### Edit G1-3 · new file `kb/03-standards/assessment-pass-conditions.md` (K058)

The file has two parts: the text below, then the table that follows it.

~~~text
---
id: K058
title: Pass Conditions for Assessment Rules
layer: standard
domains: [GOV, QA, SEC]
scope: universal
modes: [greenfield, brownfield-feature]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K012, K013, K014]
related: [K015, K024, K025, K032, K044, K045, K082, K093, K100]
sources: [docs/design/rule-enforcement.md §7, discovery/rule-enforcement-pack.md, decision-log D-120]
supersedes: []
---

# Pass Conditions for Assessment Rules

## Purpose

Some rules ask for an assessment. When a task builds or changes an application, GOV-DOD-007 also requires the result to pass. This document says, for each of those rules, what "pass" means. The rule text stays in its home document, and the rule map says which rules are marked.

This document adds no rule. The table is binding only through GOV-DOD-007. The assessment rules in the map's other group have no condition here: GOV-DOD-007 says what they need.

A pass condition is part of an obligation. Changing one needs the owner's approval and a MAJOR version of this document (K001 §3.1).

## Words used in the table

| Word | Meaning |
|---|---|
| in scope | Everything the rule names that the change adds, alters or newly exposes, or whose behaviour, protection or truth it can affect. Examples: every route behind a changed middleware or session helper, every permission in a changed role table, a legal text that a new data practice makes false. For a new application, everything the rule names |
| listed | The items in scope are written down, taken from the code, the configuration or a command output. If the reviewer finds an item that is missing, the condition is not true |
| tested | A test ran on the reviewed commit and passed, and its output is stored (GOV-EVID-006). Tests that send requests or start services follow GOV-AUTH-003 |
| shown | A file and line, a configuration value that is active (GOV-EVID-005) or a captured output shows it, and a reviewer who is not the author confirms it |
| recorded value | A number or choice in an approved requirement (K093) or design record. The project owner sets it. An agent may propose one, marked as proposed. It never permits what the rule, or a standard the rule cites, calls weak. While it is missing, the result is BLOCKED and names the value |
| settled | Each candidate has an outcome (GOV-EVID-018). No finding in scope is still open as CONFIRMED or LIKELY without a fix or a waiver. An open INCONCLUSIVE or UNVERIFIED finding makes the result INCONCLUSIVE, not PASSED |

## How to answer

- Answer each numbered part with yes or no, and give the evidence. One "no" means FAILED. GOV-DOD-008 says how the parts make one result, and what each result means for the task.
- Reading code is never enough on its own. Each PASSED result has at least one test run, command output, runtime capture or human attestation (GOV-EVID-016). An agent's own statement is not a human attestation.
- A part about something the application does not have is NOT_APPLICABLE with the reason.
- Reading code never replaces a test. Without the test, the result is PROOF_NOT_AVAILABLE when the test cannot be produced yet, for example because no environment is authorized. What the reviewer read in the code is then the cited answer. The result is BLOCKED when the test exists and is temporarily stopped, and NOT_RUN when it could run and did not.
- Skipped authorization and exposed secrets are never waived (GOV-EXC-005).

## Pass conditions
~~~

**The table of K058, and all 43 rules**

The first table goes into K058. The second holds the two rules for which no objective condition was found.

<!-- K058 table start -->
| Rule | What it asks to assess | Passes when |
|---|---|---|
| UX-A11Y-001 | WCAG 2.2 AA in every interface | (1) Every screen and state in scope is listed, and each WCAG 2.2 level A and AA criterion that applies is marked met with evidence. (2) An automated scan with the WCAG 2.2 rules ran, and its results are settled. (3) Tested by keyboard only: every action can be completed, and focus is always visible. (4) Shown in the accessibility tree or with a screen reader: headings, landmarks and controls have the correct role and name, every field has a label, and status, validation and error messages are announced. (5) Text and control contrast meets the ratios of WCAG 2.2 AA |
| AI-LLMSEC-011 | AI features against the OWASP lists for LLM and agentic applications | (1) Each entry of the LLM list, and of the agentic list when the feature runs agents, has a named control or is NOT_APPLICABLE. (2) Tested: instructions placed in user input and in retrieved content cause no tool call and no data access outside the user's rights. (3) Shown: what enters prompts, context and outputs is listed, with no secret and no sensitive data without a recorded need. (4) Tested: model output is validated or encoded before it is executed, rendered or stored. (5) Each tool's permissions equal an approved list. (6) Tested: limits on tokens, cost, calls and time stop the feature at their recorded values. (7) Every model, prompt and plugin has a recorded source and a pinned version |
| LEGAL-DOC-001 | Published legal texts against the real system | (1) Every factual claim in each text in scope is listed and traced to code, configuration, data or observed behaviour. (2) No claim is contradicted. (3) Every practice in the personal-data inventory, and every sale, cancellation and refund practice, appears in the text that should state it. (4) The owner's approval of the result is recorded. That a text exists proves nothing |
| LEGAL-SALE-001 | What the buyer sees, accepts, pays and can cancel | Tested in the running flow. When no environment is authorized, the parts are checked in code, and the result is PROOF_NOT_AVAILABLE. (1) Before payment the buyer sees the seller's identity, the total price with taxes and charges, the billing period, the renewal terms and what happens after a trial. (2) Payment is impossible without an explicit action that is not pre-selected, and the acceptance is stored. (3) The buyer can cancel in the product, no later charge follows, and access afterwards matches the terms. (4) Refund, withdrawal and payment reversal end as the terms and the obligations register say. (5) Receipts, payment history and subscription status equal the payment provider's records |
| PRIV-DATA-001 | Handling of personal and sensitive data | (1) Every field in scope is in the data inventory with where it is collected, stored, processed, cached and sent, and who and what can access it. (2) Tested: a caller outside that access list gets none of it from APIs, responses, exports or error messages. (3) Shown: it is encrypted in transit and at rest as the recorded value requires. (4) Each category has a recorded retention period, and tested: deletion removes the data as documented. (5) The documentation says when deleted data leaves the backups, and the backup settings match it |
| SEC-AUTHN-001 | Authentication on every protected endpoint and operation | (1) Every endpoint and operation in scope is listed from the code as public or protected. (2) Each public one has a recorded reason. (3) Tested: every protected one refuses a request without credentials and a request with invalid credentials, and does nothing else |
| SEC-AUTHN-002 | Protection against brute force | Tested on every sign-in, reset, recovery and one-time-code path in scope: after the recorded number of failed attempts, the next attempt is delayed or refused for the recorded time, also when attempts are spread over accounts or addresses as the recorded value describes |
| SEC-AUTHN-003 | Sign-in mechanisms | (1) Tested: credentials are never accepted over an unencrypted connection. (2) Shown: no default credential works. (3) Tested: passwords outside the recorded policy are refused. (4) Shown: passwords are stored only with the recorded password-hashing algorithm and settings. (5) Tested: MFA is required where the recorded value says so. (6) Tested: change, reset and recovery need proof of identity, and reset tokens expire at the recorded time and work once. (7) Tested: no listed alternative channel or direct request bypasses sign-in. (8) Tested: remember-me tokens can be revoked and expire at the recorded time |
| SEC-AUTHN-004 | Identity management | (1) Every role is defined in a recorded list, and the code has no other. (2) Tested: registration and provisioning give only the recorded default role. (3) Tested: a deactivated account cannot sign in or use an old session, and reactivation follows the recorded procedure. (4) Tested: identity is verified as the recorded value says before the account can act. (5) Tested: sign-in, registration and recovery answer the same for existing and unknown accounts. (6) Tested: user names follow the recorded policy, and accounts cannot be guessed from a sequence |
| SEC-SESS-001 | Sessions and tokens | Tested, except that part (1) may be shown: (1) session identifiers and tokens come from a cryptographic random source or are signed, and do not appear in URLs, logs or page content; (2) session cookies have Secure, HttpOnly and SameSite, or a recorded value gives the reason for a difference; (3) the identifier changes at sign-in and at a change of privilege; (4) after sign-out the session is refused. For stateless tokens, a recorded value may instead set the longest time they stay valid, with the remaining risk stated; (5) sessions and tokens expire at the recorded times; (6) concurrent sessions follow the recorded value; (7) session data from one flow gives no rights in another, and the recorded measures against stolen sessions work; (8) a token with a wrong signature, algorithm or expiry, or a wrong issuer or audience where the token has them, is refused |
| SEC-SESS-002 | CSRF protection | (1) Every state-changing request in scope is listed, with how it is authenticated. (2) Tested: each one that a browser authenticates automatically, for example with a cookie, refuses a request from another origin and a request without a valid anti-CSRF proof: a token bound to the session, or a server check of the request's origin headers. A SameSite cookie alone is not a proof. (3) No listed GET request changes state |
| SEC-AUTHZ-001 | Authorization on the server for every sensitive operation | (1) Every sensitive operation in scope is listed with who may do it and on which resources. (2) Tested for each one: a signed-in user without the permission is refused, and a user with the permission is refused on a resource outside their access. (3) Shown: the check runs on the server before the operation takes effect |
| SEC-AUTHZ-002 | The backend enforces what the frontend restricts | (1) Every restriction the interface shows in scope is listed: hidden, disabled, filtered or validated. (2) Tested: a direct request that ignores each one is refused by the backend |
| SEC-AUTHZ-004 | Access control | Tested against the role-permission matrix (QA-PERM-001): (1) each role and attribute rule, and each inherited permission, allows and refuses as the matrix says; (2) no user gains the rights of a higher role or of another user; (3) changing an identifier in a request gives no access to another user's, tenant's or organization's data; (4) every administrative function refuses other roles; (5) the database refuses what the matrix refuses, where users or their tokens reach it; (6) access ends after a role change and after deactivation, within the recorded time |
| SEC-AUTHZ-005 | The request path of each protected operation | (1) Each protected operation in scope has a trace with file and line from entry to data. (2) The trace names the point that decides access, and that point checks this caller for this operation and this resource. (3) Every other path to the same operation is listed and passes the same decision or an equal one. (4) Each trace names a passing test that refuses an unauthorized caller. (5) The owner's decision on the whole group is recorded |
| SEC-AUTHZ-006 | Database access controls | (1) A command output lists all grants in scope, and each equals a recorded need. (2) Where the database supports row-level security, it is on for every exposed table, and tested: for own, shared, tenant and administrator rows, each policy allows and refuses what the role-permission matrix says (QA-PERM-001). (3) Each privileged function is listed with its reason, its fixed search path where the database has one, and who may run it. (4) Tested: an application role cannot raise its own rights. (5) Shown: database credentials are not in the code, belong to one environment, and connections are encrypted |
| SEC-INPUT-001 | Input validation and output encoding | (1) Every input that crosses a trust boundary in scope is listed. (2) Tested: each one refuses values outside its recorded type, length, range or format on the server. (3) Every place that outputs such data is listed, and shown: it encodes for that context (HTML, attribute, URL, script, SQL, shell, file or log). (4) Tested: a value with special characters for that context appears as plain data |
| SEC-INPUT-002 | Injection | (1) Every place in scope where input reaches a query, command, directory lookup, template, page, deserializer, file path or parameter parser is listed. (2) Static analysis ran on the reviewed commit, and its results for these classes are settled. (3) Shown for each place: a parameterized call, a safe parser or an allowlist separates data from code. (4) Tested: for each listed place, an attack string of its class has no effect: SQL, NoSQL, command, LDAP, template, reflected, stored and DOM-based XSS, deserialization, path traversal, file include and repeated parameters |
| SEC-INPUT-003 | Server-side request forgery | (1) Every outbound request that input can influence is listed. (2) Tested: each one reaches only the recorded allowlist. A feature that must call addresses its customers supply reaches only public addresses. (3) Tested in both cases: private, loopback, link-local and cloud metadata addresses and other URL schemes are refused, also through a redirect or a name that resolves to them |
| SEC-INPUT-004 | File upload and download | Tested: (1) files over the recorded size, or outside the recorded types by content and not only by name, are refused; (2) a file name cannot change the storage path; (3) uploaded files are stored where they cannot run, and are served in a way that a browser does not execute; (4) a user cannot download a file they have no access to; (5) a damaged, disguised or unexpected file ends in a controlled refusal, and a malicious file is stopped by the control that the recorded value names; (6) the stored file equals the uploaded file, or the recorded transformation of it |
| SEC-CLIENT-001 | Client-side security | (1) Every use in scope of script-writing functions, dynamic code, browser storage, web messages and redirects is listed. (2) Tested: input does not reach the page or a script as code. (3) Shown: browser storage, page source and scripts hold no secret and no sensitive data without a recorded need. (4) Tested: other sites cannot frame the page, except those in a recorded list. (5) Tested: a message from an origin outside the recorded list is ignored. (6) Tested: every action still fails on the server when the client-side check is removed. (7) Tested: a redirect target whose resolved origin is not in the allowlist is refused, on client and server |
| SEC-LOG-002 | Security logging and alerting | (1) Tested: a sign-in success and failure, a refused permission, an administrative action and each sensitive operation in scope each write one entry with time, actor, action, target and outcome. (2) The suspicious patterns to detect are a recorded value. (3) Tested: each pattern raises an alert that reaches the recorded recipient. (4) Tested: application users and the roles they use cannot change or delete the entries. (5) Entries are kept for the recorded time |
| SEC-ERR-001 | Handling of errors and exceptional conditions | (1) Every operation in scope that uses a database, file, network service, queue or security check is listed with what happens when it fails. (2) Tested: when a security check fails with an error, access is refused. (3) Tested: a failure in the middle of a transaction leaves no partial change. (4) Tested: an unhandled error, an unexpected state and an exhausted resource each end in a controlled response, and the system keeps serving. (5) Tested: no response shows a stack trace, database error, internal path or version, and equal errors give equal responses |
| SEC-ABUSE-001 | Rate limiting and abuse prevention | (1) Every exposed endpoint in scope has a recorded limit, or a recorded reason for having none. (2) Tested: requests over the limit are refused. (3) Tested: changing a client-supplied header, address header, letter case, path form, account or token does not reset the limit, unless the recorded value allows it |
| SEC-BIZ-001 | Abuse of business logic | (1) Every business rule, state change, value and approval in scope is listed, each with its abuse cases for: bypass, invalid state change, race or time gap, transaction abuse, repeated submission, changed price, quantity or amount, and skipped approval. (2) Tested: every listed abuse case is refused or has no effect, with parallel requests for races and repeated requests for duplicates. (3) A reviewer who is not the author confirms the list against the requirements |
| SEC-INTEG-001 | Webhook authentication | (1) Every webhook in scope is listed. (2) Tested for each one: a request without a signature, with a wrong signature and with a changed body is refused before any processing. (3) Shown: the signature is checked with the provider's documented method |
| SEC-INTEG-002 | Data integrity and integrations | (1) Every third-party service, job and queue in scope is listed with the data it receives and returns. (2) Tested: a response or message that is changed, malformed or from an unknown sender is refused. (3) Tested: a job that runs twice or fails in the middle leaves correct data. (4) Tested: a user cannot change data on its way to a job, queue or service. (5) Shown: each connection is encrypted and authenticated, with only the rights it needs |
| SEC-SECRETS-002 | Privileged keys and handling of secrets | (1) A secret scan ran on the reviewed commit and on the built client files, and its results are settled with no real secret found. (2) Shown: no public variable, client file or public configuration holds a privileged key. (3) Every API key, database credential, private key, token, environment secret and deployment secret in scope is listed by name only, with its store, its environment and who can read it. (4) Each one is read from that store at run time or deployment |
| SEC-ENV-002 | Configuration risks | (1) A command output or settings record compares the production and development configuration, and each difference has a recorded reason. (2) No setting in scope is one that the framework's or provider's documentation calls unsafe for production. (3) Each permission given to a file, service, role or token equals a recorded need |
| SEC-CRYPTO-001 | Cryptography | (1) Every use in scope of encryption, hashing, random values and keys is listed. (2) Each algorithm, mode, key length and TLS version is on the recorded allowed list. (3) Shown: sensitive data, credentials and tokens are encrypted in transit and at rest, or hashed, as that list says. (4) Shown: security values use a cryptographic random source. (5) A scan finds no hardcoded key. (6) Each key has a recorded owner, store, rotation time and way to revoke it. (7) Tested: the endpoint refuses TLS versions outside the list. (8) Tested: responses and errors in scope expose no sensitive value |
| SEC-BASE-002 | Security configuration | (1) Server, application, environment and cloud or hosting settings in scope are listed from the active configuration. Each equals the recorded value, or the secure value in the vendor's documentation. (2) Tested on the built app: debug mode is off. (3) Tested: no default credential works. (4) Tested: default files, backup files, temporary files and administrative interfaces are not reachable without permission. (5) Every publicly reachable resource is on a recorded list |
| SEC-BASE-003 | HTTPS, TLS, security headers and CORS | Tested against the running app: (1) plain HTTP is redirected or refused; (2) only the TLS versions and ciphers of the recorded value are accepted, and the certificate is valid; (3) every response type in scope has the headers of the recorded list, with those values; (4) an origin outside the recorded CORS list gets no access, and no response allows any origin together with credentials |
| SEC-BASE-004 | Backup and recovery | (1) Every data store in scope is in the backup plan, or has a recorded reason. (2) A command output or settings record lists who can read, change and delete backups, and it equals a recorded need. (3) Shown: backups are not publicly reachable and are encrypted. (4) Tested by an authorized person within the recorded interval: a restore gave complete data within the recorded recovery time |
| SEC-BASE-005 | Caching of sensitive data | (1) Every server, CDN and browser cache in scope is listed with what it stores and its key. (2) Tested: after one user's request, another user and a signed-out visitor do not receive that user's data from any cache. (3) Tested: responses with sensitive data carry headers that forbid shared and browser storage, unless a recorded value allows it. (4) Tested: after sign-out, the browser's back button does not show sensitive data |
| SEC-BASE-013 | Infrastructure and network exposure | (1) A scan or provider output lists every host, port and service in scope that is reachable from the internet, and it equals the recorded list. (2) Each server and service account has only the permissions of a recorded need. (3) Each hosting setting in scope equals its recorded value. (4) Shown: the point where TLS ends is recorded, and traffic after that point is encrypted or stays inside a recorded private network |
| SEC-BASE-014 | API security | (1) Every endpoint in scope is listed as public or protected. (2) For each one, the conditions of SEC-AUTHN-001, SEC-AUTHZ-001, SEC-INPUT-001 and SEC-ABUSE-001 are true. (3) Tested: responses contain only the fields of the contract. (4) Shown: API keys are stored as secrets, limited to a recorded need and can be revoked. (5) Tested: identifiers and responses do not let a caller list accounts or records. (6) Each finding names its entry in the OWASP API Security Top 10 2023, and all are settled |
| SEC-BASE-015 | What an outsider can learn | Tested on the running app: (1) headers, pages and errors show no product version, and name only technologies on a recorded list; (2) every reachable entry point is on the list of endpoints; (3) names of internal hosts, services and paths do not appear; (4) source maps, repository folders, configuration files, metafiles and metadata are not reachable, unless on a recorded list; (5) pages and search-engine rules expose no private address or content; (6) each endpoint accepts only the HTTP methods of its contract |
| SEC-SUPPLY-001 | Dependencies | (1) A vulnerability scan ran on the reviewed lockfile, and its results are settled. (2) Every package in scope is within the deadlines and update rhythm of the project's policy (SEC-SUPPLY-009). (3) No package in scope is marked abandoned, deprecated or end of life by its registry or maintainer, unless it is in the debt register with a plan. (4) A lockfile exists for each package manager, and an install in locked mode passes with its integrity checks. (5) Each third-party script is listed, pinned to a version, and has an integrity value or a recorded reason. (6) Each new package has a dependency record |
| SEC-SUPPLY-003 | Security of the CI/CD pipeline | (1) Every workflow, job and deployment step in scope is listed with its trigger, permissions and secrets. (2) Shown: code from outside contributors cannot reach a secret or a write permission. (3) Each job has only the permissions of a recorded need. (4) Actions, images and tools are pinned to an immutable reference. (5) The output deployed is shown to be the output built from the reviewed commit. (6) No update from outside is installed or merged without the project's checks and review |
| UX-UI-003 | The experience on every supported screen size | (1) The supported sizes are a recorded value. (2) Every screen in scope is captured at each size. (3) Tested at each size: every task can be completed, with no overlap, no cut-off content, no lost action and no sideways scrolling of the page. (4) A reviewer who is not the author scores the captures, and the criterion "Responsive", or the project's own criterion for it, reaches its threshold (UX-UI-013). (5) The approved design or the text mock-up states the layout for each size, and the captures match it. When only static text changes, parts (2), (4) and (5) are NOT_APPLICABLE, because UX-UI-013 asks for no scored round |
| UX-UI-004 | Feedback in every state | (1) Every screen in scope is listed with its loading, empty, error and success states, and each is captured or NOT_APPLICABLE. (2) Tested: each invalid value shows a message beside its field, at the moment the approved design states and at the latest on submission. (3) Each message names the problem and how to correct it. (4) Tested: the user can correct the mistake and continue without entering the other values again. (5) A reviewer who is not the author scores the criterion "States", or the project's own criterion for it, and it reaches its threshold (UX-UI-013). When only static text changes, parts (1) and (5) are NOT_APPLICABLE, because UX-UI-013 asks for no scored round |
<!-- K058 table end -->

| Rule | What it asks to assess | Why no objective condition is possible |
|---|---|---|
| SEC-BASE-011 | Trace sensitive operations from end to end; find entry points, trust boundaries, attack surfaces and the most important attack paths | The rule asks for an analysis and names no property of the app. "The most important attack paths" is a judgement, and a list of paths does not pass or fail. The parts that can pass or fail are already in SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-005 and SEC-INPUT-001 |
| SEC-BASE-016 | Security of the design: missing controls, abuse cases, sensitive workflows, insecure decisions, trust boundaries | Nobody can show that no control is missing or that no decision is insecure. A yes or no would be an opinion. The similar rule SEC-TM-003 (find threats) is already in the analysis group |

**Proposal:** move both to the analysis group. GOV-DOD-007 then asks for a complete analysis with each finding settled. The rule texts do not change. The last value in two rows of the rule map changes:

### Edit G1-14 · `kb/policy/rule-proof-map.csv` (move to the analysis group)

**Old text**

~~~text
SEC-BASE-011,K032,security-baseline,assessment or auth or api or data or money,independent review,validated record,before done,no check,,add to the reviewer checklist,result must pass
~~~

**New text**

~~~text
SEC-BASE-011,K032,security-baseline,assessment or auth or api or data or money,independent review,validated record,before done,no check,,add to the reviewer checklist,"analysis complete, findings settled"
~~~

### Edit G1-15 · `kb/policy/rule-proof-map.csv` (move to the analysis group)

**Old text**

~~~text
SEC-BASE-016,K032,security-baseline,new-system-or-module or auth or api or integration or money,independent review,,before design approval,no check,,add to the reviewer checklist,result must pass
~~~

**New text**

~~~text
SEC-BASE-016,K032,security-baseline,new-system-or-module or auth or api or integration or money,independent review,,before design approval,no check,,add to the reviewer checklist,"analysis complete, findings settled"
~~~

The marked group then has 41 rules and the analysis group 22. If the owner does not agree, the two stay marked, and GOV-DOD-007 asks for a condition that does not exist, so their result is BLOCKED until someone writes one.

**Numbers.** The table contains no invented number. Limits, times, sizes and lists are recorded values that the owner sets. The WCAG ratios come from the standard pinned in K110, and score thresholds from UX-UI-013.

### Edit G1-4 · `kb/00-meta/catalog.json`

**Old text**

~~~text
      "title": "Standards compliance and AI governance",
      "status": "written"
    },
~~~

**New text**

~~~text
      "title": "Standards compliance and AI governance",
      "status": "written"
    },
    {
      "id": "K058",
      "layer": "standard",
      "layer_order": 3,
      "path": "03-standards/assessment-pass-conditions.md",
      "title": "Pass conditions for assessment rules",
      "status": "written"
    },
~~~

### Edit G1-5 · `kb/00-meta/kb-conventions.md`

K001 explains why these rules say "assess" (D-25). Without a pointer, a reader could conclude that the result does not matter.

**Old text**

~~~text
Items that appear only in "Consider / Evaluate / Inspect" lists are written as "Assess …" or "Verify …" rules.
~~~

**New text**

~~~text
Items that appear only in "Consider / Evaluate / Inspect" lists are written as "Assess …" or "Verify …" rules. When an application is built or changed, GOV-DOD-007 says for which of them the result must also pass.
~~~

### Edit G1-6 · `kb/03-standards/security/security-baseline.md` (promotion note)

K032 says that turning such a rule into a requirement needs a recorded decision. E1 (D-120), with the approval of this pack, is that decision for building work.

**Old text**

~~~text
Promoting any of them to a requirement ("the system MUST …") needs a recorded decision:
~~~

**New text**

~~~text
Promoting any of them to a requirement ("the system MUST …") needs a recorded decision. For work that builds or changes an application, D-120 (E1) is that decision, and GOV-DOD-007 applies it. In an audit they stay assessments:
~~~

### Edit G1-7 · `kb/03-standards/security/security-baseline.md` (how to read the rules)

**Old text**

~~~text
A failed assessment becomes a finding (K090) with a severity (K013).
~~~

**New text**

~~~text
A failed assessment becomes a finding (K090) with a severity (K013). When a task builds or changes an application, GOV-DOD-007 says which results must also pass, and which analyses must be complete.
~~~

### Edit G1-8 · `kb/05-playbooks/implementation-and-verification.md` (load K058)

Without this, no playbook loads K058, and CHK-KB-REACHABLE fails.

**Old text**

~~~text
| The task has any facet of K084 | The documents the K084 Facets table lists for it, including the matching technology profile, in both roles |
~~~

**New text**

~~~text
| The task has any facet of K084 | The documents the K084 Facets table lists for it, including the matching technology profile, in both roles |
| The task builds or changes an application | K058 for the marked rules that apply, the section "Area states" of K100, and the rule map `kb/policy/rule-proof-map.csv`, in both roles |
~~~

### Edit G1-9 · `kb/05-playbooks/implementation-and-verification.md` (governing rules)

**Old text**

~~~text
| GOV-DOD-002 | Definition of Done in the task |
~~~

**New text**

~~~text
| GOV-DOD-002 | Definition of Done in the task |
| GOV-DOD-007 | results that must pass when an application changes |
| GOV-DOD-008 | what each rule result means |
~~~

### Edit G1-10 · `kb/05-playbooks/implementation-and-verification.md` (skill block, same two rules)

**Old text**

~~~text
    "GOV-DOD-002",
~~~

**New text**

~~~text
    "GOV-DOD-002",
    "GOV-DOD-007",
    "GOV-DOD-008",
~~~

### Edit G1-11 · `kb/05-playbooks/implementation-and-verification.md` (verifier, step 4)

**Old text**

~~~text
check every acceptance criterion, check the result against the user's original request, and compare the changed files with the approval.
~~~

**New text**

~~~text
check every acceptance criterion, check the result against the user's original request, and compare the changed files with the approval. When the task builds or changes an application, answer the K058 condition of each "result must pass" rule that applies, and confirm that the analysis of each other marked rule is complete, by rule ID and with the evidence. Confirm the reason for each marked rule that was left out, and list every rule whose result is not PASSED.
~~~

### Edit G1-12 · `kb/05-playbooks/implementation-and-verification.md` (completion criteria)

**Old text**

~~~text
- [ ] Verifier: no reviewer is an author, and both are recorded
~~~

**New text**

~~~text
- [ ] Verifier: each marked rule that applies to an application change has a result and its evidence, or is listed as due at a later step, and every result other than PASSED is listed by ID
- [ ] Verifier: no reviewer is an author, and both are recorded
~~~

### Edit G1-13 · `kb/05-playbooks/implementation-and-verification.md` (skill block, same criterion)

**Old text**

~~~text
    "Verifier: no reviewer is an author, and both are recorded",
~~~

**New text**

~~~text
    "Verifier: each marked rule that applies to an application change has a result and its evidence, or is listed as due at a later step, and every result other than PASSED is listed by ID",
    "Verifier: no reviewer is an author, and both are recorded",
~~~

### Edit G1-16 · `kb/policy/rule-proof-map.csv` (GOV-DOD-007 and GOV-DOD-008)

**Old text**

~~~text
GOV-DOD-006,K014,definition-of-done,milestone,validated record,owner approval,before release,no check,,define required fields and validate,
~~~

**New text**

~~~text
GOV-DOD-006,K014,definition-of-done,milestone,validated record,owner approval,before release,no check,,define required fields and validate,
GOV-DOD-007,K014,definition-of-done,every-change,independent review,executed test + owner approval,before done,no check,,add to the reviewer checklist,
GOV-DOD-008,K014,definition-of-done,every-change,validated record,independent review,before done,no check,,define required fields and validate,
~~~

### Edit G1-17 · `kb/00-meta/kb-conventions.md` (tables that complete a rule)

**Old text**

~~~text
## 4. Normative language
~~~

**New text**

~~~text
### 3.1 Tables that complete a rule

A rule may refer to a table that says exactly what it asks for, in its own document or in another one. The table binds only through that rule. Changing what it asks for changes the obligation: it needs the same approval as a rule change, and a MAJOR version of the document that holds the table.

## 4. Normative language
~~~

LIGHT is short, and the design keeps it so (its section 4): automatic proofs run as usual, and the owner's review of the diff answers the review rows. The next edits put this into K084.

### Edit G1-18 · `kb/05-playbooks/work-routing.md` (LIGHT, step 4)

**Old text**

~~~text
store their output as `evidence`, fill the `dod` checklist
~~~

**New text**

~~~text
store their output as `evidence`, list the results of the marked rules (GOV-DOD-007), fill the `dod` checklist
~~~

### Edit G1-19 · `kb/05-playbooks/work-routing.md` (LIGHT, after the procedure)

**Old text**

~~~text
If a condition stops holding, route again as STANDARD.
~~~

**New text**

~~~text
**Marked rules in LIGHT.** They apply when the edit changes an application. Automatic proofs run as usual. The approver's answer to the diff also answers the marked rules that need a review, and confirms the list of rules left out. A marked rule that only a test can show is NOT_APPLICABLE, because behaviour does not change.

If a condition stops holding, or an edit can affect what such a test would show, route again as STANDARD.
~~~

### Edit G1-20 · `kb/05-playbooks/work-routing.md` (conditional context)

**Old text**

~~~text
| The route names a facet | The documents the Facets table lists for it, without their closures |
~~~

**New text**

~~~text
| The route names a facet | The documents the Facets table lists for it, without their closures |
| LIGHT, and the edit changes an application | K058, and the section "Area states" of K100 |
~~~

### Edit G1-21 · `kb/05-playbooks/work-routing.md` (governing rules)

**Old text**

~~~text
| GOV-TRC-003 | task traceability |
~~~

**New text**

~~~text
| GOV-TRC-003 | task traceability |
| GOV-DOD-007 | results that must pass when an application changes |
~~~

### Edit G1-22 · `kb/05-playbooks/work-routing.md` (skill block, same rule)

**Old text**

~~~text
    "GOV-TRC-003",
~~~

**New text**

~~~text
    "GOV-TRC-003",
    "GOV-DOD-007",
~~~

## 4. Group G2: rules whose proof does not exist yet (E2)

The obligations, and the table of what each result means for a task, are in GOV-DOD-008 (edit G1-1). This group adds the values and the place that records the state of each area.

**Why a new vocabulary.** The design says that results use the K013 test results, and that `PROOF_NOT_AVAILABLE` is a new K013 value. Added to `test_result`, it would also be allowed in test-case records (K092) and in interface rounds (K091), where it has no meaning. The new vocabulary `rule_result` therefore repeats the five test results and adds two values. `test_result` does not change.

| Where | May `PROOF_NOT_AVAILABLE` be used? |
|---|---|
| Result of a rule for a task, in a REPORTING area | Yes, when no proof can be produced yet, with the reviewer's cited answer |
| Task, implementation report and pull request | Yes, as a list of rule IDs |
| ENFORCED area | No |
| Test case (K092), interface round, control verdict (K095), finding, work status | No. These keep their own values |
| A proof exists but did not run, or the task could write and run the test now | No: NOT_RUN or BLOCKED |
| The rule is known to be broken | No: FAILED, then a fix or a waiver (GOV-EXC-001) |

### Edit G2-1 · `kb/01-governance/classification-vocabularies.md`

**Old text**

~~~text
## Edit effect (harness changes) — D-79
~~~

**New text**

~~~text
## Rule result and area state — D-120

`rule_result` is the result of one rule for one task (GOV-DOD-008). It is not a control verdict (K012) and not a test result.

| Value | Meaning |
|---|---|
| PASSED | The proof ran on the reviewed commit and shows that the rule is met. A first run counts |
| FAILED | The rule is not met. This is a known breach: it is fixed, or covered by a waiver (GOV-EXC-001) |
| BLOCKED | The proof exists but is temporarily stopped, for example because a recorded value or a decision is missing. The blocker is named |
| INCONCLUSIVE | The proof ran, but its result is ambiguous |
| NOT_RUN | The proof exists or could be written now, and has not run on this commit |
| NOT_APPLICABLE | The rule does not apply to this change. The reason is given (GOV-EVID-008) |
| PROOF_NOT_AVAILABLE | No proof can be produced yet: the check or test does not exist and the task cannot supply it, or no authorized environment exists (GOV-AUTH-003). Nobody has shown whether the rule is met. Never counted as passed |

`area_state` is the state of one area. K100 defines an area and records its state.

| Value | Meaning |
|---|---|
| REPORTING | Not every rule of the area has a working proof. Missing proofs are listed. What already blocks keeps blocking |
| ENFORCED | Every rule of the area has a working proof. PROOF_NOT_AVAILABLE no longer lets a task advance |

## Edit effect (harness changes) — D-79
~~~

### Edit G2-2 · `kb/01-governance/vocabularies.json`

**Old text**

~~~text
    "edit_effect": {
~~~

**New text**

~~~text
    "rule_result": {
      "values": [
        "PASSED",
        "FAILED",
        "BLOCKED",
        "INCONCLUSIVE",
        "NOT_RUN",
        "NOT_APPLICABLE",
        "PROOF_NOT_AVAILABLE"
      ],
      "applies_to": "one rule for one task",
      "source": "GOV-DOD-008",
      "decision": "D-120"
    },
    "area_state": {
      "values": [
        "REPORTING",
        "ENFORCED"
      ],
      "applies_to": "area of the rule map (K100)",
      "source": "GOV-DOD-008",
      "decision": "D-120"
    },
    "edit_effect": {
~~~

### Edit G2-3 · `kb/06-schemas/common.defs.schema.json`

CHK-KB-VOCAB-SYNC requires the same values here. No record schema uses them yet. A record that ties a result to a rule and a commit belongs to step C of the design.

**Old text**

~~~text
    "edit_effect": {
~~~

**New text**

~~~text
    "rule_result": {
      "enum": [
        "PASSED",
        "FAILED",
        "BLOCKED",
        "INCONCLUSIVE",
        "NOT_RUN",
        "NOT_APPLICABLE",
        "PROOF_NOT_AVAILABLE"
      ]
    },
    "area_state": {
      "enum": [
        "REPORTING",
        "ENFORCED"
      ]
    },
    "edit_effect": {
~~~

### Edit G2-4 · `kb/07-checks/check-catalog.md`

**Old text**

~~~text
## How a check moves to blocking
~~~

**New text**

~~~text
## Area states (GOV-DOD-008)

An area is the group of mandatory rules that share one home document, for example all mandatory rules of K040. Its state is one of the K013 `area_state` values. The state is the same for every project.

| Area | State | Decision |
|---|---|---|
| Every area | REPORTING | D-120 |

**Rules that get a `rule_result` today:** the rules that GOV-DOD-007 covers. The other mandatory rules join when the report of applicable rules (TASK-ENF-003) is in use. The owner decides that, and the change is recorded here.

**Working proof.** This is only the bar for ENFORCED. It does not decide a `rule_result`. A proof works when all of these are true:

- the check, test, record validation, review or approval that the rule map names for the rule exists;
- it has run on real work, and its results were triaged;
- its result can be traced to the rule and the commit.

An automatic check that K100 keeps report-only permanently informs the review. It is not a working proof on its own.

**How an area becomes ENFORCED:**

1. Every rule of the area has a working proof. Each automatic check among them has moved to blocking by the procedure below.
2. Existing breaches are fixed or covered by waivers (K015), so the first enforced run is green.
3. The owner approves the change and names the area. It is recorded here and in the decision log.

Only the owner returns an area to REPORTING, with a recorded decision. A proof that stops working does not change the state: its rules then block, like any missing result.

## How a check moves to blocking
~~~

### Edit G2-5 · `kb/06-schemas/report-templates.md` (T3)

**Old text**

~~~text
8. Outstanding risks
~~~

**New text**

~~~text
8. Outstanding risks, and every rule whose result is not PASSED, by ID (GOV-DOD-008), or "none"
~~~

## 5. Group G3: a technology without a profile (E3)

Today K084 only asks the agent to mention the missing profile in the report, after the work. The new step asks before.

### Edit G3-1 · `kb/05-playbooks/work-routing.md` (procedure)

Step 5 says that an agent stops only at the gates in the Tracks table. It must name the new stop, or the two steps contradict each other.

**Old text**

~~~text
4. **State the route** in one line: track, facets, playbooks, and the approval ID or "read-only". An ANSWER needs no route line.
5. **Follow the track's stages in order**, without asking for permission between read-only stages. Stop for a human only at the gates in the Tracks table.
6. **Route again** when a new facet, file or requirement appears. Stop changing files until the new route has its approvals.
~~~

**New text**

~~~text
4. **Check the profiles.** Compare the technologies of the work with the `stack` row of the Facets table, as soon as inspection shows them. When one has no profile, stop before any design, plan or file change, and ask the owner to choose:
   - write the profile first, as a separate request; or
   - continue with the general rules only. The status is then "partly enforced" (GOV-DOD-008).

   "Technologies without a profile" below says what counts and when an earlier answer is reused.
5. **State the route** in one line: track, facets, playbooks, and the approval ID or "read-only". An ANSWER needs no route line.
6. **Follow the track's stages in order**, without asking for permission between read-only stages. Stop for a human only at step 4 and at the gates in the Tracks table.
7. **Route again** when a new facet, file, technology or requirement appears. Stop changing files until the new route has its approvals.
~~~

### Edit G3-2 · `kb/05-playbooks/work-routing.md` (what counts)

**Old text**

~~~text
When a technology has no profile, say so in the report (GOV-PRIN-020).
~~~

**New text**

~~~text
### Technologies without a profile

Used by step 4 of the procedure. A technology counts when the work adds it, or writes code or configuration for it, **and** it is one of these:

- a language that the application's own code is written in;
- a framework or platform that the application is built on or runs on, including mobile and desktop platforms;
- a database, or a service for files, queues or caching;
- a sign-in provider;
- a hosting, cloud, container or CI platform.

These do not count:

- a library, package or command-line tool used inside a technology. The `dependency` facet covers it;
- an outside service that the application only calls. The `integration` facet covers it;
- a file format or markup language, such as JSON, Markdown or CSS;
- a language that an existing profile already covers, such as TypeScript in a Next.js project.

When it is unclear whether something counts, it counts.

**The answer.** Record it in the project's decision index (see Outputs), with the technology, the choice and the date. It holds for that technology in that project until the owner changes it. Do not ask again for each task. Until the profile exists, every report names the technology and says "partly enforced".

**Tracks.** DESIGN_FIRST and STANDARD stop as step 4 says. LIGHT puts the question in its one approval request. INCIDENT, ASSESS and ANSWER do not stop, because they build nothing: name the technology in the report or the answer (GOV-PRIN-020).
~~~

### Edit G3-3 · `kb/05-playbooks/work-routing.md` (governing rules)

**Old text**

~~~text
| GOV-DOD-002 | Definition of Done in the task |
~~~

**New text**

~~~text
| GOV-DOD-002 | Definition of Done in the task |
| GOV-DOD-008 | "partly enforced" and missing proofs |
| GOV-PRIN-020 | report limitations |
~~~

### Edit G3-4 · `kb/05-playbooks/work-routing.md` (skill block, same two rules)

**Old text**

~~~text
    "GOV-DOD-002",
~~~

**New text**

~~~text
    "GOV-DOD-002",
    "GOV-DOD-008",
    "GOV-PRIN-020",
~~~

### Edit G3-5 · `kb/05-playbooks/work-routing.md` (skill block, steps)

**Old text**

~~~text
    "Name the facets",
~~~

**New text**

~~~text
    "Name the facets",
    "Check the profiles",
~~~

### Edit G3-6 · `kb/05-playbooks/work-routing.md` (completion criteria)

**Old text**

~~~text
- [ ] The route line is stated, except for ANSWER
~~~

**New text**

~~~text
- [ ] Before design or building, each technology without a profile has the owner's recorded answer
- [ ] The route line is stated, except for ANSWER
~~~

### Edit G3-7 · `kb/05-playbooks/work-routing.md` (skill block, same criterion)

**Old text**

~~~text
    "The route line is stated, except for ANSWER",
~~~

**New text**

~~~text
    "Before design or building, each technology without a profile has the owner's recorded answer",
    "The route line is stated, except for ANSWER",
~~~

### Edit G3-8 · `kb/05-playbooks/work-routing.md` (outputs)

**Old text**

~~~text
| Route line | One line | the agent's first reply |
~~~

**New text**

~~~text
| Route line | One line | the agent's first reply |
| Owner's answer about a technology without a profile | Technology, choice and date | the project's decision index, by default in `docs/registers/` |
~~~

## 6. Group G4: five check names that K100 does not have

The names come from early decisions in the decision log. Each was compared with the schemas and with `kb/tools/check_outputs.py`.

| Name | Used by | What exists today | Proposal |
|---|---|---|---|
| CHK-REVIEWER-NOT-AUTHOR | GOV-AUTH-011 | CHK-VERIFIER-INDEPENDENT compares the author and reviewer identities. K100 already lists it for GOV-AUTH-011, and it blocks | Same check under another name: correct the rule's line |
| CHK-PROD-EVIDENCE-SOURCE | GOV-AUTH-009 | The task and control schemas refuse VERIFIED_PRODUCTION without telemetry or human attestation. CHK-SCHEMA-VALID runs them, and it blocks where `jsonschema` is installed | Merged: correct the rule's line. Whether an agent touched production is not checked |
| CHK-FIX-HAS-REGRESSION-TEST | QA-STRAT-007 | The task schema asks each fix for a test or a waiver (CHK-SCHEMA-VALID). CHK-RTM-COMPLETE asks a verified fix of a finding for a test-case record. Both block | Merged: correct the rule's line. That the test failed before the fix is not checked; the K082 verifier does that |
| CHK-DELETION-NAMED-APPROVAL | GOV-AUTH-005 | The schema asks a REMOVAL task for a list of deletions. Nothing compares the list with the diff | A real gap: add it to K100 as not implemented |
| CHK-READONLY-NO-WRITES | GOV-AUTH-001, GOV-AUTH-002 | No implementation was found | A real gap: add it to K100 as not implemented |

The two new rows change no result: a planned check proves nothing, so its rules stay without a working proof.

### Edit G4-1 · `kb/01-governance/authority-and-approval-gates.md` (GOV-AUTH-011)

**Old text**

~~~text
- **Checks:** CHK-REVIEWER-NOT-AUTHOR
~~~

**New text**

~~~text
- **Checks:** CHK-VERIFIER-INDEPENDENT
~~~

### Edit G4-2 · `kb/01-governance/authority-and-approval-gates.md` (GOV-AUTH-009)

**Old text**

~~~text
- **Checks:** CHK-PROD-EVIDENCE-SOURCE
~~~

**New text**

~~~text
- **Checks:** CHK-SCHEMA-VALID
~~~

### Edit G4-3 · `kb/03-standards/testing-and-quality-assurance.md` (QA-STRAT-007)

**Old text**

~~~text
- **Checks:** CHK-FIX-HAS-REGRESSION-TEST, CHK-SCHEMA-VALID
~~~

**New text**

~~~text
- **Checks:** CHK-SCHEMA-VALID, CHK-RTM-COMPLETE
~~~

### Edit G4-4 · `kb/07-checks/check-catalog.md` (two planned checks)

**Old text**

~~~text
| CHK-RUN-CLEANUP | AI-ORCH-008, AI-ORCH-009, AI-ORCH-010 |
~~~

**New text**

~~~text
| CHK-DELETION-NAMED-APPROVAL | GOV-AUTH-005 | — | Planned, report-only | Not implemented. Compares the files, functions, endpoints, database objects and permissions that a diff removes with the `deletions` list of its approved task (K091). Today CHK-SCHEMA-VALID only checks that a REMOVAL task has such a list. Until it is built, the reviewer compares them by hand | Not built |
| CHK-READONLY-NO-WRITES | GOV-AUTH-001, GOV-AUTH-002 | — | Planned, report-only | Not implemented. After a read-only phase, compares the tracked files and package manifests with their state before it: only the playbook's declared outputs may differ. It cannot see writes to outside systems. The gateway design would make most such writes impossible | Not built |
| CHK-RUN-CLEANUP | AI-ORCH-008, AI-ORCH-009, AI-ORCH-010 |
~~~

### Rule map and `kb_check.py`

The map repeats check names and states, so six rows change with the edits above. The list of names still to settle becomes empty. The self-test of the check uses one of those names, so it gets its own list.

### Edit G4-5 · `kb/policy/rule-proof-map.csv` (GOV-AUTH-001)

**Old text**

~~~text
GOV-AUTH-001,K011,authority-and-approval-gates,read-only-stage,gateway control,automatic check,during the run,check not in catalog,CHK-READONLY-NO-WRITES,build into the gateway,
~~~

**New text**

~~~text
GOV-AUTH-001,K011,authority-and-approval-gates,read-only-stage,gateway control,automatic check,during the run,"listed, not built",CHK-READONLY-NO-WRITES,build into the gateway,
~~~

### Edit G4-6 · `kb/policy/rule-proof-map.csv` (GOV-AUTH-002)

**Old text**

~~~text
GOV-AUTH-002,K011,authority-and-approval-gates,read-only-stage,gateway control,,during the run,check not in catalog,CHK-READONLY-NO-WRITES,build into the gateway,
~~~

**New text**

~~~text
GOV-AUTH-002,K011,authority-and-approval-gates,read-only-stage,gateway control,,during the run,"listed, not built",CHK-READONLY-NO-WRITES,build into the gateway,
~~~

### Edit G4-7 · `kb/policy/rule-proof-map.csv` (GOV-AUTH-005)

**Old text**

~~~text
GOV-AUTH-005,K011,authority-and-approval-gates,removal,automatic check,owner approval,before done,check not in catalog,CHK-DELETION-NAMED-APPROVAL,build the check,
~~~

**New text**

~~~text
GOV-AUTH-005,K011,authority-and-approval-gates,removal,automatic check,owner approval,before done,"listed, not built",CHK-DELETION-NAMED-APPROVAL,build the check,
~~~

### Edit G4-8 · `kb/policy/rule-proof-map.csv` (GOV-AUTH-009)

**Old text**

~~~text
GOV-AUTH-009,K011,authority-and-approval-gates,release,validated record,,before done,check not in catalog,CHK-PROD-EVIDENCE-SOURCE,define required fields and validate,
~~~

**New text**

~~~text
GOV-AUTH-009,K011,authority-and-approval-gates,release,validated record,,before done,can block,CHK-SCHEMA-VALID,define required fields and validate,
~~~

### Edit G4-9 · `kb/policy/rule-proof-map.csv` (GOV-AUTH-011)

**Old text**

~~~text
GOV-AUTH-011,K011,authority-and-approval-gates,every-change,gateway control,independent review,before done,can block,CHK-REVIEWER-NOT-AUTHOR CHK-VERIFIER-INDEPENDENT,build into the gateway,
~~~

**New text**

~~~text
GOV-AUTH-011,K011,authority-and-approval-gates,every-change,gateway control,independent review,before done,can block,CHK-VERIFIER-INDEPENDENT,build into the gateway,
~~~

### Edit G4-10 · `kb/policy/rule-proof-map.csv` (QA-STRAT-007)

**Old text**

~~~text
QA-STRAT-007,K045,testing-and-quality-assurance,bug-fix,executed test,gateway control,before done,can block,CHK-FIX-HAS-REGRESSION-TEST CHK-SCHEMA-VALID,define the test; verifier runs it,
~~~

**New text**

~~~text
QA-STRAT-007,K045,testing-and-quality-assurance,bug-fix,executed test,gateway control,before done,can block,CHK-RTM-COMPLETE CHK-SCHEMA-VALID,define the test; verifier runs it,
~~~

### Edit G4-11 · `kb/tools/kb_check.py`

**Old text**

~~~text
# Checks that rules name and K100 does not have (TASK-ENF-002 proposes what to do). Any other unknown name is an error.
MAP_CHECKS_TO_SETTLE = {'CHK-READONLY-NO-WRITES', 'CHK-DELETION-NAMED-APPROVAL', 'CHK-PROD-EVIDENCE-SOURCE', 'CHK-REVIEWER-NOT-AUTHOR',
                        'CHK-FIX-HAS-REGRESSION-TEST'}
~~~

**New text**

~~~text
# Check names that rules may use before K100 has them. Empty: every unknown name is an error. Adding one needs the owner's decision.
MAP_CHECKS_TO_SETTLE = set()
~~~

### Edit G4-12 · `kb/tools/kb_check.py`

**Old text**

~~~text
def rule_proof_problems(map_text, trigger_text, rules, approved, k100_text):
~~~

**New text**

~~~text
def rule_proof_problems(map_text, trigger_text, rules, approved, k100_text, settle=MAP_CHECKS_TO_SETTLE):
~~~

### Edit G4-13 · `kb/tools/kb_check.py`

**Old text**

~~~text
for n in gone if n not in MAP_CHECKS_TO_SETTLE]
~~~

**New text**

~~~text
for n in gone if n not in settle]
~~~

### Edit G4-14 · `kb/tools/kb_check.py`

**Old text**

~~~text
return rule_proof_problems(h + '\n'.join(rs) + '\n', t, ru, set(ok), k)
~~~

**New text**

~~~text
return rule_proof_problems(h + '\n'.join(rs) + '\n', t, ru, set(ok), k, {'CHK-READONLY-NO-WRITES'})
~~~

### Edit G4-15 · `kb/07-checks/check-catalog.md` (CHK-KB-RULE-PROOF)

**Old text**

~~~text
It fails on a check name missing from this catalog, except five known names, and WARNs about those five and about rules that name other checks than this catalog links to them.
~~~

**New text**

~~~text
It fails on a check name missing from this catalog, and WARNs about rules that name other checks than this catalog links to them.
~~~

## 7. Versions, evidence and side effects

### Version steps (K001 §2.1)

The "Now" column is the state of `main` at 693f0ce. MAJOR: an obligation changes, or a mandatory playbook step is added or widened (D-88). MINOR: a new section. PATCH: wording, references and corrections.

| Document | Groups | Now | Becomes | Step and reason |
|---|---|---|---|---|
| K014 Definition of Done | G1, G2 | 1.0.1 | 2.0.0 | MAJOR: two new MUST rules |
| K058 Pass conditions | G1 | — | 1.0.0 | New, approved with this pack |
| K082 Implementation | G1 | 5.0.0 | 6.0.0 | MAJOR: the verifier's step is widened |
| K001 Conventions | G1 | 1.1.2 | 1.2.0 | MINOR: a new section 3.1, and a pointer |
| K032 Security baseline | G1 | 2.0.1 | 2.0.2 | PATCH: pointers. The obligation is in GOV-DOD-007 |
| K013 Vocabularies | G2 | 3.3.0 | 3.4.0 | MINOR: a new section with two vocabularies |
| K100 Check catalog | G2, G4 | 2.19.0 | 2.20.0 | MINOR: a new section and two planned checks; no mode changes |
| K099 Report templates | G2 | 1.7.1 | 1.7.2 | PATCH: names the place for a duty that GOV-DOD-008 creates |
| K084 Work routing | G1, G3 | 5.0.0 | 6.0.0 | MAJOR: a new mandatory step, and LIGHT is widened |
| K011 Authority | G4 | 3.0.0 | 3.0.1 | PATCH: two references |
| K045 Testing | G4 | 6.0.0 | 6.0.1 | PATCH: one reference |

The 43 rules keep their text, and their home documents (except K032) keep their versions. The catalog, `vocabularies.json` and the schemas have no version of their own. If another change is merged first, take the next free number.

In each document, also update `last_reviewed` and add the new decision to `sources`. In `vocabularies.json`, also update `last_reviewed`.

### Evidence basis (AI-INSTR-004)

| Group | Basis | Meaning |
|---|---|---|
| G1 | `observed` for the wording, read in the 43 rules; `reported` for the harm | No recorded session was found in which an agent used the literal reading |
| G2 | `observed` for the missing proofs: the design counted 302 mandatory rules without a linked check | That a visible list changes behaviour is unproven |
| G3 | `observed`: K084 names a missing profile only in the report | That the question helps is unproven |
| G4 | `observed`: rules, K100, schemas and check code were read | — |

No trial with agents ran, so there is no `edit_effect` to report.

**Mechanical test.** All edits, versions and README counts of this pack were applied to a temporary copy of this branch, which holds `main` at 693f0ce, outside the repository. `kb_check.py` gave 28 pass, 0 fail and 2 warnings: CHK-KB-DPREF, about entries this pack does not touch, and CHK-KB-RULE-PROOF, which lists rules whose Checks field and K100 differ. The five missing names are no longer among its notes. This shows that the edits fit together. It does not show that the wording is good.

### Side effects

| Item | Effect |
|---|---|
| Root `README.md` counts | See the table below. CHK-KB-README-COUNTS fails without them |
| `README.md` "Domain coverage" | Optional: add K058 to the Testing row |
| `dist/adapters/` | No change expected. The adapters contain rules of K010, K011, K024, K025, K053 and K054, and only the statements. G4 changes "Checks" lines, which are left out. The mechanical test above confirmed it |
| Agents that see only `AGENTS.md` | They do not see GOV-DOD-007 and GOV-DOD-008, because K014 is not in the adapters |
| Rule map | Two new rows (G1-16), two rows move to the analysis group (G1-14, G1-15) and six rows follow G4 (G4-5 to G4-10) |
| Design document | Its counts (439 rules, 43 and 20) describe the state at its approval. They stay as history |
| `depends_on` | No existing document changes. K058 depends on K012, K013 and K014 |
| Catalog | One entry, K058 |
| Order | TASK-ENF-001 is merged. This pack is written for its version of K100, the map and `kb_check.py` |
| `kb/tools/build/` | These historical generators hold old text and stay as they are |

README counts:

| Place | Now | Becomes |
|---|---|---|
| Catalogued artifacts | 89 | 90 |
| Approved rules, MUST, SHOULD | 501, 439, 62 | 503, 441, 62 |
| `01-governance`, rules | 84 | 86 |
| `03-standards`, artifacts | 28 | 29 |
| `E-STRUCT` | 207 | 208 |
| `E-JUDG` | 157 | 158 |
| "Known limits" | "Of the 501" | "Of the 503" |

**A check worth adding.** K058 and the rule map both name the "result must pass" rules. The map owns the choice, and K058 owns the condition. When the edits are applied, CHK-KB-RULE-PROOF (TASK-ENF-001) should also fail when the two sets of IDs differ. That needs its own approval, because it changes a check.

**Start.** The new rules apply to tasks approved after the change is merged. The decision log records this. Tasks already approved finish under the old text (question 5).

## 8. Conflict check

| Document | What was checked | Found |
|---|---|---|
| K011 | Approval gates, stages, read-only tiers, dynamic tests, review by another person | No contradiction. GOV-DOD-007 leaves read-only work as it is, and K058 sends tests to GOV-AUTH-003. The question in K084 is a choice, not an approval, so it creates no approval record and authorizes no work. Every gate stays |
| K012 | Verdicts, minimum evidence, NOT_APPLICABLE, coverage | **One conflict found and resolved.** 14 of the 43 rules are proven mainly by review, but GOV-EVID-016 and K095 never accept code reading alone as PASS. K058 therefore asks every PASSED result for a run, an output, a runtime capture or a human attestation. `rule_result` stays separate from `verdict` (GOV-EVID-012). One effect: LEGAL-SALE-001 allows a check in code when no environment is authorized. The result is then PROOF_NOT_AVAILABLE |
| K015 | Waivers, expiry, what cannot be waived | No contradiction. A breach still needs a waiver, and `PROOF_NOT_AVAILABLE` is not one. GOV-DOD-007 says "where K015 allows one", because GOV-EXC-005 forbids waivers for exposed secrets and skipped authorization |
| K084 | Steps, tracks, facets, LIGHT | **One conflict found and resolved.** The step after the route line allowed a stop only at the gates in the Tracks table. Edit G3-1 names the new stop. **A second conflict:** LIGHT has no verifier session and no tests of behaviour, while GOV-DOD-007 asks for results. Edits G1-18 to G1-22 carry over the design's answer. LIGHT keeps its single question |
| K100 | Modes, how a check starts to block, permanent report-only checks | No contradiction. Area states change no mode. CICD-PIPE-005 (report first, block later) is followed. A permanently report-only check is not counted as a working proof, as in the design |
| K001 and K032 | D-25: assessment or requirement; every obligation is a rule | **Two conflicts found and resolved.** Both described these rules only as assessments (G1-5 to G1-7). K001 §3 puts every obligation in a rule, while K058 holds conditions in a table (G1-17) |
| K014 | Checklist and its status values | No contradiction. The checklist statuses do not change. U12 can be MET while its note lists rules that are not proven; the note must say so |
| K043 | UX-UI-013: scored rounds | **One conflict found and resolved.** UX-UI-013 asks for no scored round when only static text changes. UX-UI-003 and UX-UI-004 now follow it |
| K013 | Existing vocabularies | `rule_result` repeats values of `test_result`. This is intended, and section 4 gives the reason |
| K061 | When a profile may be written | GOV-PROF-001 allows a profile only for a technology that is used and needs its own guidance. Where it needs none, the owner chooses to continue, and the status stays "partly enforced" |

**Differences from the design.** The approved design decides, unless the owner accepts these with this pack:

| Design | This pack |
|---|---|
| All mandatory rules get a result (section 6) | At first only the assessment rules do (question 3) |
| Each proof is due at the moment the map names (section 5) | The same. No playbook edit in this pack adds the check at release: until one exists, the list in the task and the pull request is the only reminder |
| Results use the K013 test results (section 5) | A separate vocabulary with the same values and two more (section 4) |
| In a reporting area, the result of an existing proof is only shown (section 6) | The same for most rules. For the rules of GOV-DOD-007, NOT_RUN, BLOCKED and INCONCLUSIVE stop the task, because E1 says that their result must pass. The analysis group follows the same table |
| A review answer counts with a file and line (section 8) | A PASSED result of a marked rule also needs a run, an output, a capture or a human attestation, because of GOV-EVID-016 |
| LIGHT: automatic proofs run, and the owner's review answers the review rows. Tests are not mentioned (section 4) | A rule that only a test can show is NOT_APPLICABLE in LIGHT, because behaviour does not change. Otherwise the work becomes STANDARD |
| The gateway lists rules and triggers (section 4) | Until it exists, the agent lists them and the reviewer confirms them. An agent can still ignore this |

## 9. Questions for the owner

Approving a group accepts the recommendations that belong to it, unless you answer otherwise.

| # | Group | Question | Recommendation |
|---|---|---|---|
| 1 | G1 | In an existing app, must the result pass for the whole app or for what the change touches? | **What the change adds, alters or newly exposes, or whose behaviour, protection or truth it can affect**, and the whole app when it is new. Otherwise an old defect blocks every small fix. A defect seen outside the change is still recorded as a finding |
| 2 | G1 | May SEC-BASE-011 and SEC-BASE-016 move to the analysis group? | **Yes.** No yes-or-no condition is possible. GOV-DOD-007 still asks for a complete analysis with settled findings, and the parts that can fail are covered by other rules |
| 3 | G2 | From when are missing proofs listed for all mandatory rules, and not only for the assessment rules? | **When the report of TASK-ENF-003 exists.** Until then an agent would have to list more than 100 rules by hand for one change, with many mistakes |
| 4 | G3 | Does one answer about a technology without a profile hold for the whole project? | **Yes, until you change it.** Every report still names the technology. The alternative is a question for each task |
| 5 | G1 | Are tasks that are already approved exempt? | **Yes.** They finish under the old text, because their approval did not include this work. A known breach is still handled as today |
| 6 | G2 | Is the state of an area the same for all projects? | **Yes, to begin with.** One list in K100 is simple to check. In an enforced area, a project without a proof stops until it has one |
| 7 | G3 | Which technologies count as one that needs a profile? | **The list in edit G3-2:** languages, frameworks, platforms, databases and storage, sign-in providers, hosting and CI. Libraries, outside services and file formats do not count. A longer list means more questions |
| 8 | G1 | Does "application" include scripts, jobs, workflows and configuration, and not only apps with users? | **Yes.** Otherwise an agent can avoid the rules by calling its work a script. Rules that do not apply are still left out with a reason. The cost is a longer list for small technical changes, also in this repository |

## 10. Not verified

- **No agent has used the new text.** Its effect is unproven.
- **The pass conditions were not tried on a real app.** Some will need corrections after the first use. They were written from the rule texts, by one session.
- **Completeness against the external standards.** The conditions follow the KB rules. They were not compared line by line with ASVS, WSTG or WCAG.
- **Cost.** The extra work for reviewers and the number of values the owner must set were not measured.
- **Test environments.** Many conditions need a running app. The design does not name an authorized environment yet, so those rules start as `PROOF_NOT_AVAILABLE`, with the reviewer's answer.
- **CHK-READONLY-NO-WRITES and CHK-DELETION-NAMED-APPROVAL:** "no implementation" means that none was found by searching the repository for their names and reading the output checks.
- **Later versions of `main`.** The edits were tested on `main` at 693f0ce only.

## 11. After approval

A new task applies the approved groups on its own branch. It runs `kb_check.py` and the self-tests, and a separate session reviews the change (CQ-REVIEW-007). Merging needs its own approval.

**Approval requested:** groups G1 to G4, or a subset as section 1 allows, with an expiry date, and an answer to the eight questions.

**Decision G1 (results must pass):** ☒ Approve ☐ Reject — *Notes:*

**Decision G2 (missing proofs and area states):** ☒ Approve ☐ Reject — *Notes:*

**Decision G3 (technology without a profile):** ☒ Approve ☐ Reject — *Notes:*

**Decision G4 (check names):** ☒ Approve ☐ Reject — *Notes:*
