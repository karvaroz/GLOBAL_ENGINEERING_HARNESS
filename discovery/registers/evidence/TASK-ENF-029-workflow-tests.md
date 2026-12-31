# TASK-ENF-029: tests of the reusable workflow

**The workflow has run on GitHub**, in a private test repository that the owner approved on 2026-12-31 ("New test repository", "I create a small private repository, run F18 to F20 there, and don't merge"). It holds a made-up project: a list of words, one test, a check plan and the answers of made-up persons. No pull request there is merged.

## Runs on GitHub, 2026-12-31

The workflow was pinned to `4388cad`, except where a case says something else. For each run, the results of the jobs and the stored verdict were read, not only the colour.

| Case | Run | What was done | What happened |
|---|---|---|---|
| A normal change | 53036600618 | Everything is answered, the test passes | All jobs green, MAY_MERGE, no reasons. About 30 seconds |
| The same, title edited | 53037140028, attempt 1 | The task is named again | All jobs green |
| Main branch | 53036591891 | A push | Green, a status |
| F18, call | 53036864062 | The calling workflow is changed | STOPPED. The file is listed as watched, and a reviewer has to answer |
| F18, pin | 53036868030 | The pin points to another commit | The same |
| F18, plan | 53036872544 | The check plan is changed without an approval | STOPPED: "no valid approval of the owner names it" |
| F19, failed | 53036876476 | The test kills the runner | `project-checks` failed (137); `verdict` red: the job handed over nothing |
| F19, cancelled | 53037140028, attempt 2 | The normal change, cancelled at the start | Both jobs cancelled; `verdict` still ran and is red, only because the run folder is missing |
| F19, cancelled, first try | 53036882207 | A change with a test that sleeps, cancelled | Both jobs cancelled, `verdict` red, but also for other reasons. That is why 53037140028 was done |
| F19, skipped | 53036886671 | A copy of the workflow in which `project-checks` is skipped | `project-checks` skipped; `verdict` red |
| F20, tools | 53036890350 | The call names a branch | All three jobs stop: "Pin this workflow to a full commit hash" |
| F20, secret | 53036893751 | The approved plan names `API_TOKEN` | The plan is not valid: "it names or holds a credential". Nothing of it runs; STOPPED |
| Author under another task | 53036898024 | The author's answers stand under TASK-002, which the pull request names | STOPPED |
| Another branch (THR-RUN-18) | 53036906485 | The commit of the normal change, to another branch | All three jobs stop |
| No task named | 53036945028 | The title of the normal change is edited | A new run starts, and `verdict` is red |
| Failed jobs run again | 53037140028, attempt 3 | After the cancelled run | All jobs green |
| Only `verdict` runs again | 53036945028, attempt 2 | After the run without a task | It finds the folders of attempt 1. The job is red, but its stored `verdict.json` says MAY_MERGE: the second defect below |
| Shell and HTML files, pin `df665a6` | 53038641820 | After the first fix | No false INCONCLUSIVE; STOPPED, because nobody has answered for the new files |
| A Python fault and no task, pin `df665a6` | 53038646273 | After the second fix | CHK-SAST-NEW names file and line; the file is called `not-a-verdict.json` |
| An old base, pin `4388cad` | 53038647297 | The default branch had moved on before the run started | **Green, which is wrong:** the third defect below |
| A normal change, pin `4060775` | 53041912312 | After all four fixes | All jobs green, MAY_MERGE, no reasons |
| The same, the default branch has moved on, pin `4060775` | 53042041147 | A commit on the default branch, then only the title is edited. GitHub still names the old base | All jobs use the new commit. STOPPED, only because "the branch does not have the last commits of the base" |
| A normal change, pin `ccd35c5` | 53046154782 | After the fifth review | All jobs green, MAY_MERGE, no reasons |
| A fault in a `.vue` file, hidden by a script in a comment, pin `ccd35c5` | 53046159083 | After the fifth review | CHK-SAST-NEW FAILED, names `lib/a.vue:3`. STOPPED, also because nobody has answered for the new file |
| Default branch merged into the branch after the review, pin `4060775` | 53041654341 | The merge brings another file | STOPPED: the review does not cover the files as they are now |

**Rights:** the logs of the first attempts were read. Each job that ran says `Contents: read` and `Metadata: read`, which GitHub always gives, and nothing else. A skipped job has no log.

In F18 (call, pin), F19 (failed, skipped) and "Author under another task", the change also has other open answers, because its files are new. Which reason counts there was read from the stored verdict; the self-test has each of these cases without the others.

**Four defects were found with these runs and are fixed.** The independent reviewer found the last two:

- Shell and HTML files made CHK-SAST-NEW INCONCLUSIVE in every change, because the pinned rules have no rule of severity ERROR for them. `.erb` had the same problem.
- In a run that is not complete, the stored `verdict.json` could still say MAY_MERGE although the job was red. The file is now called `not-a-verdict.json`.
- GitHub can give a new run an older commit of the default branch as the base of a pull request. The change was then judged against old approvals and rules. The base now comes from the clone.
- Semgrep lists `.mts`, `.cts` and `.vue` files as read but finds nothing in them, so CHK-SAST-NEW could say PASSED. They are now handed over in a form that it reads. The first fix joined the scripts of a `.vue` file, so that an open comment in one could hide the next (found by the fifth review); each script is now a file of its own, and a file whose scripts cannot be told apart is INCONCLUSIVE. The sixth review found an end tag that Vue does not take as one (`</script/`), so now every script tag has to be of the plain kind. Twenty made-up `.vue` files, seventeen of them with a fault behind a trick or an unusual form, were tried with the real scanner: no fault gave PASSED. Each extension in the list was then tried with the examples of the pinned rules, and each gives results.

Not tried on GitHub: a pull request from a fork, and code of the project that tries to replace the folder of another job.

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
