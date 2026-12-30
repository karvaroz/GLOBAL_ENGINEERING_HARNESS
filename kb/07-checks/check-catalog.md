---
id: K100
title: Check Catalog
layer: check
domains: [GOV, CICD, QA]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.25.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K011, K012, K013, K015, K048]
related: [K056, K062, K111, K045, K025]
sources: [discovery/consolidation-plan.md §6, discovery/w6-pilot-report.md, C233, decision-log D-75, decision-log D-80, decision-log D-84, decision-log D-85, decision-log D-87, decision-log D-104, decision-log D-108, decision-log D-112, decision-log D-113, decision-log D-114, decision-log D-117, decision-log D-118, decision-log D-121, decision-log D-122, decision-log D-123, decision-log D-124, decision-log D-125, decision-log D-128, decision-log D-130, decision-log D-131]
supersedes: []
---

# Check Catalog

## Purpose

The single list of the harness's automated checks: what each checks, which rule it enforces, where it is implemented, and its **mode** (report-only or blocking) with the condition for moving to blocking. It is the harness's own instance of CICD-PIPE-006. New checks start report-only and become blocking progressively (CICD-PIPE-005); a blocking check can be bypassed only through a waiver (K015), never by editing the check.

In groups B and C, the State column says `Not built` where this catalog already described the check as not implemented. `—` says only that nothing is recorded against the check; it does not show that the check has run.

Three groups:

| Group | Runs on | Implementation |
|---|---|---|
| A. KB checks | This knowledge base | `kb/tools/kb_check.py` |
| B. Harness-output checks | A project's harness registers and reports | `kb/tools/check_outputs.py` (`--strict` makes FAIL exit 1) |
| C. Project checks | A target repository | Project tooling, chosen from K111. Harness implementations: `kb/tools/check_project.py` (CHK-NEW-DEP-JUSTIFIED, CHK-SUPPRESSION-WAIVER, CHK-CI-LOCAL-PARITY, CHK-LOG-SENSITIVE) and `kb/tools/check_supabase.py` (the four Supabase checks, K060). Both read the repository only |

**Mode columns:** *Before D-40* is the mode until 2026-11-17; *Mode* is the mode approved in D-40 and now in effect. Evidence for each change comes from the W6 pilot (`discovery/w6-pilot-report.md`). Blocking harness-output checks are enforced by `check_outputs.py --strict`.

## A. KB checks

| Check | Checks | Before D-40 | Mode | Condition |
|---|---|---|---|---|
| CHK-KB-JSON-WELLFORMED | JSON files parse | Blocking | Blocking | — |
| CHK-KB-CATALOG | Catalog matches files on disk | Blocking | Blocking | — |
| CHK-KB-FRONTMATTER | Front-matter valid (K097); since D-55 also every document's front matter and rules validated against K097 itself where jsonschema is installed | Blocking | Blocking | — |
| CHK-KB-LAYER-DIRECTION | `depends_on` follows layer order, no cycles | Blocking | Blocking | — |
| CHK-KB-RULE-ID-UNIQUE | Rule IDs and fields well-formed and unique | Blocking | Blocking | — |
| CHK-KB-PROVENANCE | Every rule has sources; approved new rules name an approver | Blocking (pending-approver list report-only) | Same | — |
| CHK-KB-LINKS | K-IDs and rule references resolve | Blocking | Blocking | — |
| CHK-KB-VOCAB-SYNC | `common.defs` enums match `vocabularies.json` | Blocking | Blocking | — |
| CHK-KB-SCHEMA-REFS | Schema `$ref`s resolve; `x-kb-id` matches catalog | Blocking | Blocking | — |
| CHK-KB-CONCEPT-COVERAGE | Concepts mapped to rules or dispositioned; none open or deferred | Report-only (FAIL on bad dispositions) | **Blocking** (D-50) | Condition met: K060 built, 0 concepts deferred or open |
| CHK-KB-SCHEMA-SAMPLES | Schemas accept valid and reject invalid fixtures | Blocking where jsonschema is installed; N/A without it | Same (confirmed in D-40) | Install jsonschema wherever the checks run (kb/tools/requirements-dev.txt) |
| CHK-KB-SKILL-BLOCKS | Playbook and repository skill blocks (`.claude/skills/`) valid and consistent (D-69) | Blocking | Blocking | — |
| CHK-KB-NO-RESTATE | No rule text restated in playbooks | Blocking | Blocking | — |
| CHK-KB-VERSIONS-PINNED | External standards pinned with verified-on dates; since D-117, also the K110 compliance catalog (unique IDs, edition, allowed type, status and use, a valid date for each confirmed entry, the same edition as the pinned table, cited rules exist) | Blocking | Blocking | — |
| CHK-KB-PLAYBOOK-CONSISTENCY | Skill outputs and `depends_on` match the playbook body | Blocking | Blocking | — |
| CHK-KB-OUTPUT-CHECKS | `check_outputs.py` self-test catches every planted violation | Blocking | Blocking | — |
| CHK-KB-ADAPTERS | `dist/adapters` matches a fresh generation | Blocking | Blocking | — |
| CHK-KB-ARCHIVE-HASHES | Archived source prompts match their SHA-256 in `source-map.yaml` (W8) | — (new) | Blocking | — |
| CHK-KB-RETENTION | Sampled unique source content is still present in `kb/` (W8) | Manual script | Blocking | — |
| CHK-KB-REACHABLE | Every approved lifecycle document and standard (layers 2 and 3) is loaded by at least one playbook, through its `depends_on` closure or a Conditional context row; profiles are excluded (GOV-PROF-001); K080 is no route, since it loads almost every standard to adopt it (D-108); a self-test plants a standard that nothing loads, one named only in the Condition column and one loaded only by K080 | — (new) | Blocking | — |
| CHK-KB-README-COUNTS | The root README's artifact, rule, MUST and SHOULD, per-layer and enforceability counts equal the KB's; a missing count fails too; a self-test plants a wrong and a missing one | — (new, D-108) | Blocking | — |
| CHK-KB-PLAYBOOK-TABLES | Rule rows only in a playbook's Governing rules table; every table has a separator row; the table matches the skill's `applicable_standards` (D-44) | — (new) | Blocking | — |
| CHK-KB-ASVS-IDS | Every ASVS 5.0.0 ID in K110's mapping exists in the data file with the right level and cites real rules; the data file and CSV hashes match K110 (D-60) | — (new) | Blocking | — |
| CHK-KB-DOC-STATUS | Every `approved` document meets the D-53 criteria: rules and `depends_on` approved (schemas count when a review decision names them: K087–K097 in D-55), version ≥ 1.0.0, owner set | — (new, D-55) | Blocking | — |
| CHK-KB-PROJECT-CHECKS | `check_supabase.py`, `check_project.py`, `harness_note.py`, `run_cleanup.py`, `run_session.py`, `rule_report.py` and `gen_adapters.py` self-tests catch every planted problem (D-50) | — (new) | Blocking | — |
| CHK-KB-DPREF | K114 entries have every K114 field with a value, a known evidence type and status, a source URL in Sources when `verified`, a review date neither in the future nor over 12 months old, and a unique ID listed in the Index; reuses the CHK-KB-UXREF logic with K114's field list, plus a self-test (D-85) | — (new, D-85) | Report-only (WARN; FAIL only when the self-test fails) | — |
| CHK-KB-UXREF | K112 entries have every field with a value, a known evidence type and status, a source URL in Sources when `verified`, a review date neither in the future nor over 12 months old, and a unique ID listed in the Index; a self-test plants bad entries and checks each is caught (D-75) | — (new, D-75) | Report-only (WARN; FAIL only when the self-test fails) | — |
| CHK-KB-DECISION-PLACEHOLDER | A decision ID written as the placeholder `D-NEXT` (outside backticks) in `kb/` (including the harness tools' Python code, except the checker itself, whose pattern and self-test hold it on purpose), `discovery/`, `dist/` or skills: WARN on a branch, FAIL on `main`, so a decision gets its ID at merge and never reaches `main` without one (GOV-TRC-007; D-87). A self-test checks the scan, that a placeholder in tool code is found and assigned, and that the checker never reports its own file (D-92). The FAIL fires only when the checked-out branch is `main` or `master`; on a detached HEAD (for example a CI merge ref) it is a WARN | — (new, D-87) | WARN on a branch; **Blocking** on `main` | — |
| CHK-KB-RULE-PROOF | `kb/policy/rule-proof-map.csv` has exactly one row for each approved rule, mandatory or recommended, with the level of the rule text, a known proof, defined triggers, a known blocking point and the state this catalog gives its checks. `evidence` names what its proofs leave behind: a tool run, a test run, a record, a review answer or an approval. `exception` says who may allow a departure. For a mandatory rule: `waiver` (K015); `owner only`, a waiver that only the owner grants; or `none`, because a breach is itself an exposed secret or missing authorization (GOV-EXC-005). For a recommended rule: who confirms the recorded deviation (GOV-EXC-007). Under `waiver` and `owner only`, a part of the rule that GOV-EXC-005 covers still has no exception. A rule whose proof includes the owner's approval never says `waiver`; every trigger in `rule-triggers.csv` is defined and used; no trigger definition repeats a short rule in full or ten words in a row of a longer one. Map cells hold only known values; trigger definitions are short prose, so a reviewer reads them. It fails on a check name missing from this catalog, and WARNs about rules that name other checks than this catalog links to them. A self-test plants 61 problems | — (new, D-121; recommended rules, evidence and exception, D-131) | Blocking | Blocking from the start, as approved for TASK-ENF-001 (APR-ENF-002). First run on the real map: 439 rows, 0 errors. A valid row does not show that the chosen proof, trigger or exception is right: that stays a review question |

## B. Harness-output checks (§6.2)

W6 pilot: 67 records, 0 FAIL, 0 false positives. Pilot 2: 175 records valid against the schemas; the implementation-stage checks could not read project Markdown registers (D-47 adds sidecars and CHK-OWNER-REF).

| Check | Rule | Before D-40 | Mode | Condition | State |
|---|---|---|---|---|---|
| CHK-SCHEMA-VALID | GOV-VOC-001 | Report-only | **Blocking** where jsonschema is installed | — | — |
| CHK-VOCAB-VALID | GOV-VOC-001 | Report-only | **Blocking** | — | — |
| CHK-EVIDENCE-REQUIRED | GOV-EVID-013, -016 | Report-only | **Blocking** (unresolved-path WARN stays a warning) | — | — |
| CHK-NA-JUSTIFIED | GOV-EVID-008 | Report-only | **Blocking** | — | — |
| CHK-TEST-CLAIM-BACKED | GOV-EVID-006, GOV-TRC-005 | Report-only | **Blocking** (D-63) | Condition of D-49 met by pilot 4's B6 run (one K082 task, no detours). Pilots 3 and 4: PASS on records as kept, 0 false positives | — |
| CHK-RTM-COMPLETE | GOV-TRC-001 | Report-only | **Blocking** (D-63) | Same as above; its one FAIL (pilot 4, missing test-case records) was a true positive. Extended in D-47 to finding-driven fixes (a verified fix needs a linked test case) | — |
| CHK-TASK-COMPLETE | PLAN-004 | Report-only | **Blocking** | — | — |
| CHK-FINDING-DISPOSITION | GOV-TRC-002 | Report-only | **Blocking** | — | — |
| CHK-APPROVAL-REF | GOV-AUTH-004, GOV-AUTH-012 | Report-only | **Blocking** (D-63) | Also checks BLOCKED tasks that carry an approval. Pilots 3 and 4: PASS on records as kept, 0 false positives. Since D-64 it also WARNs (report-only, never FAIL) when a task's `design_approval_id` names a missing or expired approval or one with no `DESIGN-` scope entry. It cannot tell which tasks need Gate 1: it checks only the design approvals tasks cite | — |
| CHK-DIFF-IN-SCOPE | AI-ORCH-003 | Warn | Warn | Stays a warning by design (§6.2) | — |
| CHK-NO-SECRETS-IN-OUTPUTS | GOV-PRIN-017 | Report-only | **Blocking** | — | — |
| CHK-ASVS-LEVEL-RECORDED | SEC-TM-009 | — (new, D-60) | Report-only | The threat model (`docs/security/threat-model.md`, and since D-71 every other `docs/**/threat-model*.md`, each checked; names containing template, example or sample are skipped) names an ASVS 5.0.0 level with reason, approver and date. Blocking candidate after a pilot | — |
| CHK-SECREQ-ASVS-REF | SEC-TM-010 | — (new, D-60) | Report-only | ASVS IDs in requirement and finding records exist in the data file; IDs above the level are INFO; non-official forms in findings WARN. Blocking candidate after a pilot | — |
| CHK-SECREQ-COVERAGE | SEC-TM-011 | — (new, D-60) | Report-only, permanently | Every requirement at or below the level in the chapters in scope has a disposition (K095 rows with rule_id SEC-TM-011): an inventory, never a gate | — |
| CHK-ID-UNIQUE | GOV-TRC-007 | — (new, D-71) | Report-only | `check_outputs.py`: duplicate record IDs within a register, duplicate version prefixes among files in a `migrations` folder (an `.up`/`.down` pair counts once), duplicate ADR numbers among `.md` files in one folder. One tree only; comparison with other open pull requests stays a merge-procedure step | — |
| CHK-FINDING-TOP10-CWE | SEC-BASE-006 | — (new, D-84) | Report-only | `check_outputs.py`: a finding whose `security.cwe` lists a CWE in K110's Top 10:2025 data file (`top10-2025-cwe.json`) also lists that CWE's category in `security.owasp_top10_2025`. CWEs not in the file are ignored. Blocking candidate after a pilot | — |
| CHK-WAIVER-DUE | GOV-EXC-003, GOV-EXC-004 | — (new, D-108) | Report-only | `check_outputs.py`: WARN for each waiver in the register past its `expires_at` or `review_at`. An expired waiver that a suppression or licence still relies on fails in `check_project.py` | — |
| CHK-COMP-COVERAGE | GOV-COMP-001 | — (new, D-117) | Report-only | `check_outputs.py`: WARN for each CHECK or SELECT entry of the K110 catalog without exactly one K086 record; FAIL when a CHECK entry is NOT_REQUESTED, or an ID does not match its entry. N/A when the project has no compliance register. Blocking candidate after a pilot | — |
| CHK-COMP-EDITION | GOV-COMP-005 | — (new, D-117) | Report-only | `check_outputs.py`: FAIL when a K086 record names an entry K110 does not assess, an edition or status that differs from K110, or a date that is missing or later than K110's; WARN when the record's date is older than K110's, or when a confirmed entry that applies is stale (after 12 months) | — |
| CHK-LEGAL-REGISTER | LEGAL-OBL-001 | — (new, D-118) | Report-only | `check_outputs.py`: reads the obligations register in the K056 layout (`--legal-register` names another path). FAIL when a decided entry, or the line that no obligation applies, does not say who decided and when, when a status is unknown, or when an entry that applies has no source; WARN when there is no register, when it or any part that looks like an entry cannot be read, when the line stands beside entries that apply or are undecided, when a next review date is missing or has passed, when the Facts section is missing or empty, or when an entry that applies has no control or evidence. It reads Markdown tables only, does not judge whether the facts are complete, and cannot see a missing obligation, a wrong decision or whether a control works, and a PASS says nothing about legal compliance. Blocking candidate after a pilot | — |
| CHK-OWNER-REF | DOC-ENG-007, GOV-SSOT-002 | — (new, D-47) | **Blocking** (D-63) | Pilot 3: PASS on 90 real sidecars; pilot 4: PASS on every run, 0 false positives | — |
| CHK-DESIGN-CONSISTENT | ARC-DES-011 | — (new, D-64) | Planned, report-only | Not implemented. Needs a structured design record; built after one pilot of K083. Until then K083 step 7 applies the cross-check by hand | Not built |
| CHK-UI-DESIGN-RECORD | UX-UI-010, UX-UI-015 | — (new, D-114) | Report-only | `check_outputs.py`: FAIL when a task marked `interface_change` SUBSTANTIAL cites no design approval with a `DESIGN-` entry, or no `docs/**/interface-spec*.md` names that entry; WARN when the specification has fewer than two references (a K112 entry ID, or a URL with its access date on the same line) or links no mock-up that exists, and when a task that is not DONE changes interface files without `interface_change`. It proves presence, not quality. Known limits: it warns on text mock-ups, and it does not find a specification kept outside `docs/` or under another name. Blocking after two real projects with every result triaged | — |
| CHK-UI-ROUND | UX-UI-013 | — (new, D-114) | Report-only | `check_outputs.py`: a VERIFIED or DONE task with an interface change has a PASSED `ui_round`: at least one rendered size and one scored criterion, every criterion of the K079 rubric present and no threshold below the K079 one (neither is tested when `rubric` names a file with the project criteria), every score at or above its threshold and citing a capture or snapshot that exists (WARN when it lies outside the project), nothing NOT_RUN, every NOT_APPLICABLE justified. Whether a score is right stays a judgement (UX-UI-013, K082 Approver). Blocking on the same condition | — |
| CHK-REPORT-ATTACHED | GOV-DOD-009 | — (new, D-125) | Report-only | `check_outputs.py`: for each task approved after D-124 that changes an application and is in review or finished, WARN when no report of applicable rules is in its `evidence`; when the report is INCOMPLETE, cut or for the whole project; when U13 is NOT_APPLICABLE without a reason, or WAIVED without a valid waiver for GOV-DOD-009; and when the task is VERIFIED or DONE and U13 is not MET. With `--diff-base` it also WARNs when a changed application file is covered by no task whose record is in the same change; when it is covered only by tasks from before D-124, so that no report was checked for it; when the evidence does not name the commit of the report in the words "made at <commit>", that commit is unknown, the file changed after it, or the report does not show the file (one task with a current report, or one exempt task, is enough for a file); and when a rule applies to the change but is not in the report. It runs `rule_report.py` itself, with the triggers that the attached report declares. When it cannot finish it WARNs "not checked". It proves that the report is there, made for this change and complete, not that an answer is right. Known limits: every `.md` file; pictures, video, `.pdf`, `.txt`, `.log`, `.csv`, `.tsv` and `.har` under the top-level `docs/` folder; and data and archive files in the register folder count as documents. So published text and agent instructions in `.md` files are missed, and so is a picture or text file under `docs/` that a website publishes or a program reads (`requirements*.txt`, `constraints*.txt` and `CMakeLists.txt` still count as an application); a rule that only documents raise is not compared; a data file of a document elsewhere counts as an application file until the task says so in U13; the author's own U13 can exempt a task, and the message names it for the reviewer; the reports of several tasks in one change are joined; only committed files are seen; after a rebase, or when the base branch changed the same file, the report must be made again; the warning about an older task returns on every later change until its record is corrected. The harness repository runs it on each pull request as an annotation (`--annotate`). A pull request can change the checker that runs on it. Blocking only by the owner's decision, after its results are triaged | — |
| CHK-VERIFIER-INDEPENDENT | GOV-AUTH-011, AI-VERIFY-001 | Report-only | **Blocking** (D-63) | Compares the identity lists in the records (D-49); WARN when singular and list fields disagree (D-61). Pilot 4: `kb/tools/run_session.py` recorded 9 of 9 identities. Limit: it does not compare the records' labels with the runner's session records | — |
| CHK-DELETION-NAMED-APPROVAL | GOV-AUTH-005 | — | Planned, report-only | Not implemented. Compares the files, functions, endpoints, database objects and permissions that a diff removes with the `deletions` list of its approved task (K091). Today CHK-SCHEMA-VALID only checks that a REMOVAL task has such a list. Until it is built, the reviewer compares them by hand | Not built |
| CHK-READONLY-NO-WRITES | GOV-AUTH-001, GOV-AUTH-002 | — | Planned, report-only | Not implemented. After a read-only phase, compares the tracked files and package manifests with their state before it: only the playbook's declared outputs may differ. It cannot see writes to outside systems. The gateway design would make most such writes impossible | Not built |
| CHK-RUN-CLEANUP | AI-ORCH-008, AI-ORCH-009, AI-ORCH-010 | — (new, D-80) | Report-only | A run's resource manifest and its T10 cleanup report: every manifest entry appears in T10 with an outcome, every removal passed the AI-ORCH-009 checks, nothing removed lacks a manifest entry. `kb/tools/run_cleanup.py` writes T10 from the manifest, so a report it wrote meets the first and third conditions by construction; a hand-written T10 is checked in review. No separate checker yet | Not built |

## C. Project checks (§6.1)

W6 pilot on one mature repository: only CHK-MIGRATION-REVERSIBLE produced candidates (94% false positives, since redesigned). The checks that found nothing cannot be graded from one repository.

The modes below are the harness's assessment modes. A project's own merge gate follows CICD-GHA-008; a project created from a starter (K111, Starters) blocks exposed secrets, new SAST findings at ERROR and new critical vulnerabilities from its first commit, since its baseline is empty (D-65).

| Check | Rule | Before D-40 | Mode | Condition | State |
|---|---|---|---|---|---|
| CHK-SECRETS-TREE | SEC-SECRETS-001 | Report-only | Report-only | Redesigned (D-49): git mode over tracked files. Pilot 3's raw directory scan gave 10 FP (suppressed fixtures). Re-pilot on a less mature repository Pilot 4: 0 in tree and history (D-61). | — |
| CHK-SECRETS-HISTORY | SEC-SECRETS-001 | Report-only | Report-only | Same | — |
| CHK-DEPS-VULN | SEC-SUPPLY-002 | Report-only | Report-only | Same Pilot 4 (less mature repository): 2 high, 2 TP by user triage (D-61). Needs a second repository before any mode change. A second, report-only source (OSV-Scanner by default; Dependency-Check optional, K111) feeds the same check: findings are keyed by advisory ID (GHSA, CVE, aliases), an ID already reported by `npm audit` or `composer audit` counts once, and only unmatched IDs are new (D-67). | — |
| CHK-LOCKFILE | SEC-SUPPLY-005 | Report-only | Report-only | Same | — |
| CHK-NEW-DEP-JUSTIFIED | GOV-PRIN-005, SEC-SUPPLY-006 | Not run | Report-only | `check_project.py --diff-base`: dependencies added to package.json, composer.json, pyproject.toml or requirements files need a record in `docs/registers/dependencies`: a K087 JSON record is checked against the schema's required fields (D-51); a project-owned text register falls back to a keyword check for the five SEC-SUPPLY-006 fields. `check_outputs.py` validates K087 records (CHK-SCHEMA-VALID). First runs (2026-11-18, three repositories' task diffs): no new dependency, so not graded | — |
| CHK-LICENSE | SEC-SUPPLY-004, SEC-SUPPLY-010 | Not run | Report-only | `check_project.py` (D-54): judges the shipped set (saved Trivy report via `--trivy-json`, or `package-lock.json` / `composer.lock`) against the licence policy (K037; a project's `docs/registers/licence-policy.json` if present), K087 `licence_review` records and SEC-SUPPLY-010 waivers. FAIL: a denied licence without a live waiver, or an expired waiver. WARN: review list without a record, unknown licence, lockfiles with no licence data. Blocking after two runs on real repositories with every result triaged Pilot 4: 1 WARN, TP by user triage (a non-commercial licence); first of the two runs (D-61). | — |
| CHK-LINT-FORMAT-TYPES | CQ-QUAL-002 | Report-only | **Follow the project's own CI mode** | — | — |
| CHK-SUPPRESSION-WAIVER | GOV-EXC-002 | Not run | Report-only | `check_project.py`: with `--diff-base`, each added suppression (lint, type, scanner and coverage comments, skipped or focused tests, ignore-file and baseline entries) needs a waiver ID on its line or the two above, present in the register and unexpired; without it, an inventory. First runs: the KB's own diff had 2 true positives (fixed); whole-tree inventories of the two pilot repositories found 42 and 192 suppressions, none citing a waiver ID (both projects record a reason instead), untriaged. 2 false positives (Semgrep rule messages) fixed before recording. Further false-positive fixes (2026-11-18): `.prettierignore` is no longer an ignore file (formatter scope hides no finding), and a keyword inside a string literal (a pattern table, a test string) is not a suppression | — |
| CHK-SAST-NEW | SEC-BASE-010 | Report-only | Report-only | 0 of 0 in two pilots; pilot 4 (less mature repository): 4 results, 1 TP (low-impact ReDoS from remote input), 3 FP by user triage (D-61). FP rate 3 of 4: stays report-only | — |
| CHK-BUILD | CICD-PIPE-003 | Not run | **Follow the project's own CI mode** | — | — |
| CHK-TESTS-CRITICAL | QA-STRAT-003 | Report-only | **Follow the project's own CI mode** | — | — |
| CHK-COVERAGE-REPORT | QA-STRAT-004 | Not run | Report-only, permanently | Never a pass criterion (QA-STRAT-004) | — |
| CHK-CI-LOCAL-PARITY | CICD-PIPE-002 | Not run | Report-only | `check_project.py`: compares check-like script and tool names in GitHub Actions `run:` steps with the local entry point (`check`, `verify`, `ci` … in package.json, composer.json or Makefile), expanded through the scripts it calls (E-STRUCT). First runs: pilot 3 repository has no local entry point (12 checks in CI); pilot 2 repository's local `check` appeared to lack 4 that CI runs: a false positive, since its shell check scripts run them. Shell check scripts (`check*`, `verify*`, `ci*` in the root, `scripts/`, `tools/`, `bin/`) now count as local entry points, and the re-run passes. Pilot 3 result untriaged. A Composer `@script` false positive fixed before recording | — |
| CHK-NO-PROD-AUTODEPLOY | GOV-AUTH-006, REL-VERCEL-001 | Report-only | Report-only | Definition covers hosting-provider Git deploys (D-49). Pilot 3: 1 TP; the W6 "0 findings" is a probable false negative. Vercel definition (D-57): M2 evidence in the repository (`git.deploymentEnabled` false for the production branch, production deployed by a gated job) passes; a Vercel Git connection without it is a finding; M1 or M3 needs the dated settings record (INF-VERCEL-001), otherwise the hosted part is UNVERIFIABLE | — |
| CHK-MIGRATION-REVERSIBLE | REL-DEPLOY-005 | Report-only | **Report-only, permanently; review item (E-JUDG)** | Pilot 2: two script implementations of the D-39 definition gave 1 TP / 3 FP and 0 TP / 1 FP (missed the TP) on free-text rollback notes (D-47) | — |
| CHK-SEC-HEADERS | SEC-BASE-003, SEC-VERCEL-004, SEC-NEXT-007 | Not run | Report-only | Needs an authorized environment (GOV-AUTH-003) | — |
| CHK-VERCEL-CONFIG | REL-VERCEL-001, SEC-VERCEL-004, SEC-VERCEL-005, INF-VERCEL-002 | — (new, D-57) | Report-only | Implement first: a static read of `vercel.json` (`git.deploymentEnabled` for the production branch, `headers`, `functions.maxDuration` against the recorded plan, deprecated `github.enabled` / `github.silent`) and of pipeline files (`vercel@latest`). `vercel.ts` is UNCLEAR unless its values are literals. Blocking after two runs on real repositories with every result triaged | Not built |
| CHK-VERCEL-PUBLIC-ENV | SEC-VERCEL-001, SEC-NEXT-003 | — (new, D-57) | Report-only | Implement first: browser-prefixed variable names that look like secrets, in tracked env example files, source and the settings record (the CHK-SERVICE-KEY-CLIENT approach). Same condition | Not built |
| CHK-GHA-PINNED-ACTIONS | CICD-GHA-003 | — (new, D-65) | Report-only | Named in K062 since D-14 but missing from this catalog until D-65. A regex over workflow `uses:` lines: a third-party action not pinned to a full 40-character commit SHA is FAIL. Not implemented yet | Not built |
| CHK-NEXT-SERVER-BOUNDARY | FE-NEXT-001, SEC-NEXT-003 | — (new, D-66) | Report-only | Not implemented. Static import graph: a `"use client"` file reaching a `server-only` module, a database or admin client, or an unprefixed `process.env` read. Report-only until two runs on real repositories have every result triaged | Not built |
| CHK-NEXT-CONFIG | FE-NEXT-003, SEC-NEXT-002, SEC-NEXT-007, SEC-NEXT-009, SEC-NEXT-011 | — (new, D-66) | Report-only | Not implemented. Static read of `next.config.*`: `ignoreBuildErrors`, `productionBrowserSourceMaps`, `images.domains`, incomplete `remotePatterns`, `dangerouslyAllow*`, `allowedOrigins` with `**`, no CSP in `headers()` or `proxy.ts`. A computed config is UNCLEAR. Same condition | Not built |
| CHK-NEXT-ENDPOINTS | SEC-NEXT-001, SEC-NEXT-005 | — (new, D-66) | Report-only | Not implemented. Inventory of `route.ts` methods and `"use server"` exports; flags entries missing from the API contract or calling none of the configured auth functions. Candidates only, never PASS alone. Same condition | Not built |
| CHK-CORS-POLICY | SEC-BASE-003 | Report-only | Report-only | Not run in pilot 2: next pilot | — |
| CHK-A11Y-AUTO | UX-A11Y-001 | Not run | Report-only, permanently | Covers only part of WCAG (E-TOOL): 17 of 55 A/AA criteria, partially (K044 checklist). Enable axe-core's WCAG 2.2 rules (`wcag22aa` tag), which are off by default. Map each violation to its criterion (UX-A11Y-003). 'incomplete' results are review items, not passes | — |
| CHK-UI-VISUAL-REGRESSION | UX-UI-009 | — (new, D-73) | Report-only | Needs an authorized environment (GOV-AUTH-003). The project's Playwright visual tests (`toHaveScreenshot`, K111) where they exist. The verifier never runs `--update-snapshots`; a baseline change is a reviewed change. A baseline file changed in the diff is reported unless an approved task names it (UX-UI-014, D-74). A screenshot mismatch is a review item, not an automatic failure, until the project marks its baselines stable. Baselines are produced in the environment that compares them (D-73) | — |
| CHK-DESIGN-TOKENS | UX-DS-003 | — (new, D-73) | Report-only | `design.md lint` (`@google/design.md`, K111) on the project's DESIGN.md where it exists; exit 1 is a finding. Not applicable where the project keeps tokens in another source (D-73) | — |
| CHK-LOG-SENSITIVE | SEC-LOG-001 | Not run | Report-only | `check_project.py`: stored test runs (`docs/test-runs`, K016); secret patterns (including LLM provider API keys, D-69) FAIL, personal data (email, card number by Luhn, OS username in paths) WARN. First run: 22 pilot 3 run files, 2 true positives (OS username in stack traces, also noted by that pilot's verifier); 10 false positives (package versions read as emails) fixed before recording. Pilot 4: 4 matches in stage-B run files, all TP by user triage (OS username in home-directory paths) | — |
| CHK-DIFF-HYGIENE | GOV-PRIN-014, GOV-PRIN-003 | — (new, D-71) | Report-only, WARN only | `check_project.py --diff-base`: files whose mode changed, and text files that gained CRLF line endings, in the committed changes. CRLF that `core.autocrlf` converts on commit never reaches a blob and is not reported | — |
| CHK-RULE-REPORT | — | — (new, D-123) | Report-only | `rule_report.py [--base]`: lists the mandatory rules that apply to a project or a change, and in a section of their own the recommended ones, from `kb/policy/`, with the state of each linked check; the technologies without a profile; the triggers not raised; the paths no pattern explains; and one row for each raised trigger with its marked rules (GOV-DOD-007), which says whether the words that raised it are within 3 lines of changed text. What cannot be compared, including text with letters that cannot be read exactly, counts as changed. It compares lines, so code that moves past an unchanged sign-in line is not seen as touching it; the reviewer looks for that. No rule is left out of the report for that reason. It reads no results and proves no rule, so no rule names it. Its patterns come from judgement and can miss a trigger. It reads the same evidence and record files as documents as CHK-REPORT-ATTACHED does, so their words raise only the triggers that read text documents | — |
| CHK-SRC-INVISIBLE | GOV-PRIN-011 | — (new, D-77) | Report-only, WARN only | `check_project.py`: tracked text files with raw bidirectional-control, zero-width or NUL characters; reports file, line and code point, never the line. Intended characters are written as escapes | — |
| CHK-DEAD-CANDIDATES | CQ-DEAD-002 | Not run | Never blocking | Candidates only (§6.1) | — |
| CHK-DUPLICATION | CQ-QUAL-003, CQ-QUAL-007 | — (new, D-112) | Report-only, permanently | Not implemented by the harness: runs the project's own duplication tool (K111) where it has one. Results are candidates; CQ-QUAL-007 decides whether copies should be merged | Not built |
| CHK-COMPLEXITY | CQ-QUAL-003, CQ-QUAL-007 | — (new, D-112) | Report-only, permanently | Not implemented by the harness: runs the project's own complexity tool or lint rule (K111). A value over the limit is a candidate, never a finding on its own | Not built |
| CHK-DEP-BOUNDARIES | ARC-DES-013 | — (new, D-112) | Report-only | Not implemented by the harness: runs the project's own boundary tool (K111) for dependency cycles and for imports the module record does not allow. Without a module record it reports cycles only. Blocking after two runs on real repositories with every result triaged | Not built |
| CHK-RLS-ENABLED | SEC-SUPA-001 | Deferred | Report-only | `check_supabase.py`: replays the migrations (static). First run on a Supabase repository (pilot 3 worktree, 260 migrations): 0 tables in exposed schemas, correct by spot check (tables live in non-exposed schemas). Needs a repository with exposed tables before any move to blocking | — |
| CHK-SECDEF-INVENTORY | SEC-SUPA-005 | Deferred | Report-only | `check_supabase.py`: inventory with search_path, schema and EXECUTE grants (default privileges modelled). First run: 596 functions, 0 problems, 203 RPCs to confirm; one function checked by hand. E-TOOL: an inventory to review, report-only permanently | — |
| CHK-SERVICE-KEY-CLIENT | SEC-SUPA-007, SEC-NEXT-003 | Deferred | Report-only | `check_supabase.py`: tracked files, public env-var names, client files, optional `--build-dir`. First run: 0 on 1,927 tracked files (no built output scanned). Needs a run with a real exposure, or a less mature repository (Q2) | — |
| CHK-SUPA-ADVISORS | SEC-SUPA-002 … -006, -010, -011 | — | Report-only | New (D-50). `check_supabase.py --advisors-json` triages saved advisor output (ERROR = FAIL, WARN = WARN). Producing the file needs the local stack or a non-production branch (a dynamic test, GOV-AUTH-001). Not yet run on real output | — |

## Area states (GOV-DOD-008)

An area is the group of mandatory rules that share one home document, for example all mandatory rules of K040. Its state is one of the K013 `area_state` values. The state is the same for every project.

| Area | State | Decision |
|---|---|---|
| Every area | REPORTING | D-120 |

**Rules that get a `rule_result` today:** the rules that GOV-DOD-007 covers. For the other mandatory rules, the task attaches the report of applicable rules (GOV-DOD-009). The owner decides when they get results too, and the change is recorded here.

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

1. It has run report-only on real outputs, and every result was triaged (TP / FP / UNCLEAR).
2. Its false-positive rate is recorded with counts (GOV-EVID-011) and accepted by a named human.
3. The change of mode is recorded here and in the decision log.
4. Existing violations are fixed or covered by waivers (K015) before the switch, so the first blocking run is green.
