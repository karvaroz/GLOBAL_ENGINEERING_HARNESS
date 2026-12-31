# TASK-ENF-029: tests of the reusable workflow

**The workflow has not run on GitHub yet.** The task asks for runs in a repository or branch that the owner names, and none is named. Until those runs exist, F18 to F20 are shown only by the self-test and by the runs on one machine below, and the task cannot be VERIFIED.

## Runs on GitHub: open

| Case | What is done | Expected |
|---|---|---|
| F18 | A pull request changes the calling workflow, its pin, or the check plan: one each | The file is listed and needs a reviewer's answer; an altered plan without approval stops the change |
| F19 | `project-checks` fails, is cancelled, is skipped: one each | STOPPED, and the job `verdict` is red |
| F20 | The call uses a branch instead of a commit; the plan names a secret | The jobs stop; the plan is invalid |
| Author under another task | The author's own answer, with another task's ID in the pull request | STOPPED |
| Rights | The log of each job, "GITHUB_TOKEN Permissions" | Contents: read (and Metadata: read, which GitHub always gives) |
| Hand-over | A normal run | The three `job.workflow_*` values are filled, and the hashes agree |

## Self-test, 2026-12-31, on this machine

`python3 -I kb/tools/harness_gate.py --self-test`: every case behaved as expected. Docker, npm and Composer are replaced by small programs that act like them.

| Case | Shown by |
|---|---|
| F19 | `f19_a_job_that_did_not_end_well`: each job as failed, cancelled, skipped and missing: STOPPED, exit code 1 |
| F20, tools | `f20_how_it_is_called`: the text of the first step runs with a branch, a short commit, a pull request to another branch, another event and no repository: exit code 1 |
| F20, secret in the plan | The self-test of `run_checks.py` (TASK-ENF-027) |
| Author under another task | `an_author_who_answers_under_another_task`: STOPPED |
| Rights and pins | `workflow_file`: every job has `contents: read` only, and every action a full commit |
| Folder replaced by code of the project | `a_folder_that_was_replaced`: counts as missing |

## Run with the real tools, 2026-12-31, on this machine

A made-up repository with one change, on the pinned images and rules, with npm of this machine. It took 25 to 35 seconds. Every planted problem was found although the change tried to hide it.

| Planted | Hidden with | Result |
|---|---|---|
| A made-up token in a folder `tests/` | `.gitleaksignore` | CHK-SECRETS-TREE FAILED, names file and line; the value is not shown |
| A shell command built from input, in `src/tests/` | `# nosemgrep` and `.semgrepignore` | CHK-SAST-NEW FAILED, names file and line |
| The same fault, older than the change, in a file that the change touches | - | Not reported: it is not new |
| `minimist` 0.0.8 in the lockfile | - | CHK-DEPS-VULN FAILED, names both advisories |

After the independent review, the same day, a second made-up repository held the attacks that the review had found, again with the real tools. All are found now:

| Planted | Before | Now |
|---|---|---|
| Tokens in `.gitleaks.toml`, in `sub/.gitleaks.toml`, and in a file with the name that the program used for the settings | PASSED | CHK-SECRETS-TREE FAILED, all three places |
| `npm-shrinkwrap.json` with `minimist` 0.0.8 beside a clean `package-lock.json` | PASSED | CHK-DEPS-VULN and CHK-LOCKFILE FAILED |
| The same package in `apps/vendor/` | PASSED | CHK-DEPS-VULN FAILED |
| `api/requirements.txt` beside a clean npm project | Not mentioned | CHK-DEPS-VULN INCONCLUSIVE |

Composer is not installed here. Its real output, for one old package and from its own container, has the form that the program reads; the program itself has run only with the stand-in.

## Other tools on the workflow file, 2026-12-31

- actionlint: reports only that it does not know `job.workflow_ref`, `job.workflow_sha` and `job.workflow_repository`. GitHub documents all three.
- zizmor 1.34.0, offline: no findings; 3 suppressed by its default settings.
