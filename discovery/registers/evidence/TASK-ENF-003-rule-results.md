# TASK-ENF-003: results of the marked rules (GOV-DOD-007, GOV-DOD-008)

The change is one command-line program, `kb/tools/rule_report.py`, and its pattern file. It has no users, sign-in, database, network access or screen. The results are the author's proposal. A reviewer who is not the author confirms them, and the task record names that review.

## Result must pass

| Rule | Proposed result | Evidence |
|---|---|---|
| SEC-INPUT-001 | PASSED | Inputs: repository folder, `--base`, `--trigger`, file names, file contents, package manifests, and the three policy files. Self-test cases: missing folder, subfolder, unknown commit, an option in place of a commit, unknown trigger, broken manifest, wrong policy file. Output is Markdown: `show()` removes control characters and backticks from file names (case "odd file name") |
| SEC-INPUT-002 | PASSED | Places: `git` runs with an argument list and no shell, and `--base` follows `--end-of-options`; JSON and TOML are read by the standard library; symbolic links are not followed. Static analysis: semgrep 1.140.0 with its Python and security rules, no findings. Patterns come only from the policy file, and are timed on very long lines |
| SEC-ERR-001 | PASSED | Failing file read, manifest, git command and unexpected error each give exit code 2, and never a clean report (self-test). The message gives the kind of error, not its detail. Transactions and security checks: the program has none |
| SEC-BIZ-001 | PASSED | Abuse cases: a rule is shown as proven, or the status as complete (words checked in every self-test report); a file name forges a line of the report; a trigger loses its patterns (policy check, planted six ways); a file is skipped without a trace. No state, amounts, approvals or repeated requests exist |
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks. The program uses no secret. It does not open files that usually hold secrets, and never prints contents (self-test) |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | One defect: the task text did not say how results of the new rules are recorded. Settled in the task record. REQ-ENF-003, -006, -007 and -009 are covered only in part, as the requirements table says |
| BE-ENG-001 | One process, no cache, queue, retry or network. The temporary index copy is removed when the program ends |

## Left out

| Rules | Reason |
|---|---|
| SEC-AUTHN-001, SEC-AUTHZ-001, -002, -004, -005 | Raised by `backend`. The program has no endpoint, user or role, and runs with the rights of the person who starts it |
| SEC-INPUT-003, SEC-BASE-005 | Raised by `backend`. It makes no request and has no cache |
| All other marked rules | Their triggers do not apply. The command itself raises `ui`, `api`, `data`, `auth`, `personal-data`, `legal`, `integration`, `ai`, `file-upload`, `money` and others for this change, only because the pattern file and the self-test contain the words they look for |

## Not passed, or due later

None of the rules above is due at a later step. No rule has the result PROOF_NOT_AVAILABLE.
