# TASK-ENF-003: results of the marked rules (GOV-DOD-007, GOV-DOD-008)

**Commit:** the head of pull request 15. The results are the author's proposal. An independent reviewer confirmed every row, including the left-out rules, at `0b9cab12250ddfb2583913d75e734b44c8e3220f` (sixth review of 2026-12-29).

The change is one command-line program, `kb/tools/rule_report.py`, and its pattern file. It has no users, sign-in, database, network access or screen. "Self-test" means `python3 -I kb/tools/rule_report.py --self-test`, which `kb-check` runs on every commit.

## Result must pass

| Rule | Result | Evidence |
|---|---|---|
| SEC-INPUT-001 | PASSED | Inputs: the arguments; file names and contents; package manifests; the project's git settings, attributes, hooks, index flags and stored objects; `GIT_` variables; the policy files. Self-test cases refuse or neutralise each: missing folder, subfolder, bare repository, unknown, empty, option-like or ambiguous commit name, unknown trigger, broken manifest, wrong policy file, hostile settings, hidden edits, a hook's `GIT_DIR`, and git data made by hand (false parents in a grafts file or a commit graph, paths outside the project, a stored version whose content does not match its ID). Output is Markdown: `show()` replaces control characters and backticks in file names |
| SEC-INPUT-002 | PASSED | Commands: git runs with an argument list and no shell, only to list files and read stored versions. The self-test plants a filter, hook, file monitor, diff program and fetch program, and none starts. Paths: links are not followed, also when a parent folder is the link. An index or tree with an absolute path or a `..` part ends in exit code 2 (self-test for each). Parsers: JSON and TOML of the standard library. Static analysis: semgrep 1.140.0 with its Python and security rules gives 3 findings, all false positives in the self-test: two owner-only permissions on its own temporary folder and hook, and one SHA-1 that git's index format requires |
| SEC-ERR-001 | PASSED | Operations that can fail: opening a file or folder, listing files, reading a stored version, reading a manifest or policy file, starting git, running too long. Self-test: each of these ends in exit code 2, marked INCOMPLETE or without a report. A pipe in the project is not waited for, and a git that waits for one is stopped at the time limit. Messages give the kind of error, not its detail. The program has no transactions or security checks |
| SEC-BIZ-001 | PASSED | Abuse cases, each in the self-test: a rule is shown as proven, or the status as complete; a file name forges a line; a trigger loses its patterns; a file is left out without a trace (unreadable, staged and undone, hidden by a git flag, by false history, by a tag named like the base branch, by a submodule setting, by an edit of the same size and time, by a link). No state, amounts, approvals or repeated requests exist |
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks. The program uses no secret. Files whose names are on its list of secret files are compared, not searched, and contents are never printed (self-test). A secret file with another name is searched like any file |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | No requirement defect found. REQ-ENF-003, -006, -007, -009 and -010 are covered only in part, as [the requirements table](../../../docs/qa/requirements-traceability.md) says |
| BE-ENG-001 | One process, with no cache, queue, retry or network. A time limit of 10 minutes ends a run that a project keeps busy, also while git is waiting (self-test, with a shorter limit) |

## Left out

| Rules | Reason |
|---|---|
| SEC-AUTHN-001, SEC-AUTHZ-001, -002, -004, -005 | Raised by `backend`. The program has no endpoint, user or role, and runs with the rights of the person who starts it |
| SEC-INPUT-003, SEC-BASE-005 | Raised by `backend`. It makes no request (self-test: a missing object is not fetched) and has no cache |
| PLAN-007 | `planning` is raised by paths. The change corrects two sentences of a plan and makes no new plan |
| SEC-TM-003 | `significant-decision` is raised by the decision log. The change adds no trust boundary, and the design it follows was approved in APR-ENF-001 |
| Other marked rules whose trigger was raised: UX-A11Y-001, AI-LLMSEC-011, DB-ENG-001, DB-ENG-002, FE-ENG-001, LEGAL-DOC-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PRIV-DATA-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-LOG-002, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-CRYPTO-001, SEC-BASE-002, SEC-BASE-003, SEC-BASE-004, SEC-BASE-011, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-BASE-016, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 | For this change the command also raises `ui`, `api`, `data`, `auth`, `personal-data`, `legal`, `integration`, `ai`, `file-upload`, `money`, `delivery`, `new-infrastructure`, `exception` and `dynamic-test`. Only the pattern file, the self-test and the texts about them contain the words it looks for. The change adds nothing of these kinds. For `auth` and `legal`, the owner confirmed this reading with the merge (APR-ENF-008) |
| ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, REL-DEPLOY-003, SEC-SUPPLY-001 | Their triggers were not raised: `assessment`, `new-system-or-module`, `performance`, `dependency` and `release`. The change is no audit, new module, performance work or release, and adds no package |

## Not passed, or due later

None. No rule has the result PROOF_NOT_AVAILABLE, and none is due at a later step.
