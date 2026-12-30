# TASK-ENF-007: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

The change is one shared list of evidence file types, one new read-only option of `gen_adapters.py`, one corrected message, tests and texts. The answers are the author's proposal. An independent reviewer confirmed them at `7a4a453` (second review), except that nobody but the author ran Gitleaks (SEC-SECRETS-002). The records of the merge decision came later. "Self-test" means the self-tests of `check_outputs.py`, `rule_report.py` and `gen_adapters.py`, which `kb-check` runs on every commit.

## Report of applicable rules

[The report](TASK-ENF-007-rule-report.md) was made at commit `1fa5e8b80022c735e8e89e0a5a44859510bf498e`, with no uncommitted files, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger harness --trigger delegation --trigger new-behaviour --trigger ai

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | Records, approvals, and descriptions of the change. They need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `ai` (the new line is read by agents at session start), `delegation` (the reviewer is a separate agent). The corrected message is part of the approved change, not a separate `bug-fix` |

An earlier report, made at `a47e293`, was replaced after the first review, because the programs changed.

## Result must pass

| Rule | Result | Evidence |
|---|---|---|
| SEC-INPUT-001 | PASSED | New input: the `AGENTS.md` of another project. Self-test: no file, no block, a cut block, an empty block, two blocks, rules outside the block, Windows line endings, another encoding, a file that is too large, a device in place of the file, a control character in a path. The printed line contains only counts and fixed words, so text of a project cannot reach the session as an instruction (self-test: "text of the project") |
| SEC-INPUT-002 | PASSED | File names from the block are only tested for existence, never opened or printed. git runs with an argument list and no shell, through the existing helper |
| SEC-ERR-001 | PASSED | Self-test: a file that is cut, cannot be read or raises an error, and a generator that refuses, each give a line that says so, not silence, and exit code 0. A folder that does not exist does not stop a session start. When git cannot read a worktree, relative paths are not judged; the rules and full paths still are |
| SEC-BIZ-001 | PASSED | The wider list of documents could hide an application file. Self-test: programs, `.html`, `.yml`, `.json`, `.css`, `.xml`, `requirements*.txt`, `constraints*.txt` and `CMakeLists.txt` under `docs/`, evidence types outside the top-level `docs/`, and folders with a similar name still need a task. What stays open is stated in K100: a picture or text file under `docs/` that a website publishes or a program reads |
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | One defect found while building: in a linked worktree every relative path looked missing. Fixed and recorded in the decision log. REQ-ENF-010 stays covered only in part |
| BE-ENG-001 | One process, with no cache, queue, retry or network. `--stale` took under a second on four projects |

## Left out

| Rules | Result | Reason |
|---|---|---|
| SEC-INPUT-003, SEC-BASE-005 | NOT_APPLICABLE | Raised by `backend`. The change makes no request and has no cache |
| AI-LLMSEC-011 | NOT_APPLICABLE | Raised by `ai`. The change adds no language-model feature to an application |
| PLAN-007 | NOT_APPLICABLE | Raised by two new rows in an existing plan. The change makes no new plan |
| SEC-TM-003 | NOT_APPLICABLE | Raised by words and the decision log. The one new input, the `AGENTS.md` of a project, is already read by the agent itself, and `--stale` passes on only counts. What is new is that a program reads it at each session start; SEC-INPUT-001 and SEC-ERR-001 cover that (size limit, regular files only, no crash) |
| SEC-INTEG-001, SEC-INTEG-002 | NOT_APPLICABLE | Raised because a program starts git. git is a local command, not a connected service |
| UX-A11Y-001, DB-ENG-001, DB-ENG-002, FE-ENG-001, LEGAL-DOC-001, LEGAL-SALE-001, PRIV-DATA-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-003, SEC-BASE-004, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, UX-UI-002, UX-UI-003, UX-UI-004 | NOT_APPLICABLE | Raised only by words in program text, test data, the plan and the list of planted faults. The change adds no screen, database, personal data, payment, legal text, upload, sign-in or permission |
| REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003 | NOT_APPLICABLE | Their triggers were not raised |

For `auth`, only the owner can rule out the facet (GOV-DOD-007). The owner did so with the merge (APR-ENF-018).

## Warning explained

CHK-REPORT-ATTACHED warns that TASK-ENF-008 has no report. That task is only planned in this change (READY); its files overlap with the changed ones. The check does not tell a planned task from a submitted one. Not changed here, because it is not in the approved fixes.

No rule has the result PROOF_NOT_AVAILABLE, and none is due at a later step.
