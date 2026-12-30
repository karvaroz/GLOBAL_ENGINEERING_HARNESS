# Browser JavaScript Profile (Approval Pack)

**Prepared:** 2026-12-30 · **Applies to:** `main` at 072346c (D-125) · **Decision ID if approved:** assigned at merge (GOV-TRC-007) · **Approver:** the KB maintainer · **Outcome:** approved in full on 2026-12-30, until 2027-01-31 (APR-JS-001); corrections after the first review approved the same day (APR-JS-002)

When this pack was written, nothing in the repository had changed.

## 1. Why

A bug fix in the volunteer application (TASK-VSES-03) stopped because the harness has no profile for plain browser JavaScript. Asked whether to write one or continue without, the owner answered «Write a profile first» on 2026-12-30.

## 2. What is proposed

A new profile, **K066** (`kb/04-profiles/browser-javascript.md`), for JavaScript that browsers run as written: no framework and no build step. It has 15 rules, 14 of them mandatory. The exact wording is in the profile file; this table is only a summary.

| Rule | Level | In short |
|---|---|---|
| CQ-JS-001 | MUST | ESLint runs locally and in CI; old findings are recorded and may only shrink |
| FE-JS-001 | MUST | One shared request function; every failure reaches the user; success only after the server confirms it |
| FE-JS-002 | SHOULD | Requests have a time limit; after an unanswered change, check before sending again |
| FE-JS-003 | MUST | No global name declared twice; files load in the right order |
| FE-JS-004 | MUST | Record the oldest supported browsers and use only what works in them |
| SEC-JS-001 | MUST | Data enters the page as text or through one escape function |
| SEC-JS-002 | MUST | Check addresses that come from data before using them |
| SEC-JS-003 | MUST | An enforced Content-Security-Policy without inline or generated code |
| SEC-JS-004 | MUST | A record for each copied library; fixed versions and hashes for scripts from other sites |
| SEC-JS-005 | MUST | Requests that change data carry the proof against forged requests |
| SEC-JS-006 | MUST | No credentials in browser storage; personal data only with a recorded decision |
| SEC-JS-007 | MUST | Say "signed out" only when the server confirmed it; clear the user's data when the session ends |
| UX-JS-001 | MUST | Windows use `<dialog>`, with correct focus and Escape |
| UX-JS-002 | MUST | Focus and messages survive when a script redraws the screen |
| QA-JS-001 | MUST | Browser tests with real headers, including failures and hostile text |

All 15 are new rules (`origin: new`). They tighten universal rules and relax none.

## 3. Files

The exact edits to existing files are in the pull request of TASK-JS-001; the approver saw them as `changes-to-existing-files.diff`.

| File | Change |
|---|---|
| `kb/04-profiles/browser-javascript.md` | New: the profile, version 1.0.0 |
| `kb/policy/trigger-patterns.json`, `kb/policy/rule-triggers.csv` | A project with browser JavaScript gets this profile |
| `kb/policy/rule-proof-map.csv` | One row for each mandatory rule |
| `kb/tools/rule_report.py` | A technology can be covered by more than one profile; new self-test cases |
| `kb/05-playbooks/work-routing.md` | `stack` row, 7.0.0 to 7.0.1 |
| `kb/04-profiles/_profile-template.md` | List of profiles, 1.0.2 to 1.0.3 |
| `kb/08-references/tooling-catalog.md` | Tools, 1.10.1 to 1.10.2 |
| `kb/08-references/external-standards-map.md` | OWASP sheets used, 1.3.0 to 1.3.1 |
| `kb/00-meta/catalog.json`, `kb/00-meta/README.md`, `README.md`, `discovery/gap-register.md` | Index, counts and gap status |

Records of the work are added too: this pack, the decision-log entry, the task, the approval, the report of applicable rules with its results, and one requirement line in `docs/qa/requirements-traceability.md`.

## 4. What this means for projects

- **New work.** A project with browser JavaScript and no ESLint must add it. For the volunteer application, that is a development dependency and a separate change; the waiting fix needs it first, or a waiver.
- **Recorded decisions.** Such a project must record its oldest supported browsers.
- **The waiting fix.** With this profile, the report no longer lists browser JavaScript as unknown there. It still lists TypeScript (only its browser tests and their configuration were seen), Python, Shell, MySQL, Docker and Apache.

## 5. Not included

- TypeScript, Node.js and frameworks.
- New automatic checks. The rules use checks that exist; seven of the 15 depend on review.

## 6. Limits

- A project that commits built files, such as a static Next.js site or a `dist` folder, or whose page loads a bundle, can be recognised as browser JavaScript by mistake. One such project was found in the trial. Component files of Vue, Svelte and Astro, and data blocks that contain words such as `document.`, can cause the same; the report still names those frameworks as without a profile. The agent then marks the profile as not applicable, with that reason.
- Some pages are missed. A page that loads its files from `/src/` looks like a page of a build tool; the report then asks about JavaScript without a profile. The same happens with a page that has only an import map, or an inline module that starts with a comment or uses only `import()`. A page whose only code is in event attributes, or in an inline script that uses none of the common browser names, is not noticed at all. The agent then declares `stack:browser-js` from the "Not raised" table.
- Node.js has no pattern of its own. Beside a page with plain scripts, the report shows server JavaScript as "covered by `stack:browser-js`; confirm". The agent has to answer that it is not.
- The check for suppressions does not know ESLint's suppressions file, so a reviewer looks at it (CQ-JS-001, Verification).
- Test files that contain script tags as hostile text can also raise the trigger by mistake.
- Not verified, so no rule demands it: whether a test tool reports unhandled promise failures by itself, and how each browser treats `no-store` with the Back button.
- A warning of the KB check that never blocks, on rules whose checks K100 does not list back, grows from 79 to 87 rules. The other profiles have the same difference, so K100 is not changed here.
- Two other sessions have open work in this repository. One edits `rule_report.py`, so a small merge conflict is possible.

## 7. Evidence basis (AI-INSTR-004)

`observed`: the task stopped at the missing profile. A trial of the report was run on that task and on this repository. That the profile improves the code agents write is unproven.
