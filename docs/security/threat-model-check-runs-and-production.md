# Threat Model: Check Runs, Session Limits and Production Assurance

| Field | Value |
|---|---|
| Version | 0.4, 2026-12-31: THR-RUN-17 to 19 added while TASK-ENF-029 was built. Before that 0.3, 2026-12-30, approved with the design (APR-ENF-027) |
| Author / reviewer | Design session (agent) / independent review recorded with the design |
| Scope | The runner, check plan, reusable workflow, session roles and release record of [DESIGN-ENF-003](../design/check-runs-and-production-assurance.md). The [verdict](threat-model-standards-enforcement.md) and the [gateway](threat-model-harness-gateway.md) have their own models |
| Security level | ASVS 5.0.0 level: L2. Reason: the same as the two models above, whose parts it joins. Approved by Karina Vargas Rios, 2026-12-30 (APR-ENF-027) |

**Assets:** the integrity of results, check plan and release record; the owner's machine. Production is not reached by this design. THR-RUN-12 to 15 are kept for package 5, whose own design completes them.

**Trust boundaries:** project code to the runner; runner to verdict; harness repository to a connected project; pull request to default branch; agent shell to the machine.

**Assumption:** the author may be mistaken, in a hurry, or looking for the easiest way to a pass.

## Threats

S spoofing, T tampering, R repudiation, I information disclosure, D denial of service, E elevation of privilege. No threat counts as mitigated until its tests pass (SEC-TM-005). None has been run.

| ID | Type | Threat | Severity | Treatment | Requirement; tests |
|---|---|---|---|---|---|
| THR-RUN-01 | S, T | A passed result is typed by hand or taken from an earlier run | High | Only outcomes of the same workflow run count as passed; a stored FAILED still counts (ADR-006) | REQ-ENF-028; F8, F9, F26 |
| THR-RUN-02 | T | Code of the pull request fakes any outcome of the job that it runs in | High | Only entries and pairs of the approved plan are accepted; hashes worked out again; changed tests, scripts and configuration need a reviewer's answer. **The rest stays open** | REQ-ENF-027, 028; F15 to F17 |
| THR-RUN-03 | T | A test is said to show a rule that it does not show | High | Named test cases, owner's approval of the plan's hash, reviewer's confirmation of each pair; an unapproved plan stops the change. **Open until the gateway:** the approval file can be made up | REQ-ENF-027; F10, F11, F25 |
| THR-RUN-04 | E | Shell characters in a command, file name or variable run something else | High | List of arguments, no shell, named variables only | REQ-ENF-027; F14 |
| THR-RUN-05 | E, I | Project code in a pull request reaches secrets or a token that can write | Critical | Job without secrets, read-only token, normal `pull_request` event, no credential in the plan | REQ-ENF-033; F13, F20, inspection |
| THR-RUN-06 | T | The reusable workflow or its tools change under a connected project | High | One pin to a full commit hash for both; moved only by a pull request | REQ-ENF-033; F18, F20 |
| THR-RUN-07 | T | A pull request removes the workflow call, changes its pin, or a job is skipped | High | The verdict always runs and counts anything but success as missing; changes are listed. **Open until the gateway** | REQ-ENF-033; F18, F19 |
| THR-RUN-08 | D | A command hangs or uses all memory | Medium | Time limit for each entry; result INCONCLUSIVE | REQ-ENF-027; F13 |
| THR-RUN-09 | E | An agent leaves its role: another tool, an excluded command, a session started without the runner | High | Sandbox required at start, no unsandboxed retry, denied tools. **Open until the gateway:** the sandbox is not a security boundary | REQ-ENF-032; F6, F7 |
| THR-RUN-10 | T, R | A read-only run changes files, or its snapshot is altered | Medium | The hash of the snapshot stays with the program that started the session | REQ-ENF-029; F1, F2 |
| THR-RUN-11 | T | Functionality is removed without being named | High | Files fail; other objects are listed for the reviewer. Rest: patterns miss some | REQ-ENF-030; F3, F4 |
| THR-RUN-12 | E, T | A check changes production | Critical | Not possible in this design: the plan allows no production entry. Package 5: the credential's rights, not a marker, must prevent it | REQ-ENF-036; F20 |
| THR-RUN-13 | I | An agent obtains a production credential, by merging a command that reads it or changing the settings | Critical | No such credential exists in this design. **Would be open until the gateway**, which is why package 5 waits | Package 5 |
| THR-RUN-14 | I | Production results or issues contain customer data | High | Numbers, IDs and times only | Package 5 |
| THR-RUN-15 | T | Missing or old telemetry is read as healthy | High | NOT_RUN or INCONCLUSIVE; results expire | Package 5 |
| THR-RUN-16 | R | Nobody can show who approved a release or confirmed it afterwards | Medium | Release record with approval, person and time | REQ-ENF-034, 037; F21, F24 |
| THR-RUN-17 | T | Code of the project replaces the folder that another job of the same run handed over, because all jobs share one store | High | Each job gives the name and hash of its folder as an output; the verdict counts a folder with another hash as missing | REQ-ENF-033; self-test `a_folder_that_was_replaced` |
| THR-RUN-18 | E, T | A pull request with the same commit to another branch, whose records and rules are weaker, gives a green verdict that GitHub shows for the commit | High | The workflow stops for a pull request to any branch but the default one. Found by the independent review of TASK-ENF-029 | REQ-ENF-033; self-test `f20_how_it_is_called` |
| THR-RUN-19 | T | A pull request is judged against an old commit of the default branch, before an approval was withdrawn or a rule was added, because GitHub names that commit in the event | High | The base is the newest commit of the default branch in the clone; a branch without it is stopped. A green result from before stays until a new run. Found by the independent review of TASK-ENF-029 | REQ-ENF-033; self-test `f20_how_it_is_called`; a run on GitHub |

## Residual risks

| ID | Risk | Proposed owner | Status |
|---|---|---|---|
| R4 | THR-RUN-02: code of the pull request can fake any outcome of the first job | KB maintainer | Accepted until 2027-01-31 (APR-ENF-027) |
| R5 | THR-RUN-03, 07 and 09 stay open until the gateway works | KB maintainer | Accepted until 2027-01-31 (APR-ENF-027); reports must say it |
| R6 | THR-RUN-11: a removed function is not noticed by the patterns or the reviewer | KB maintainer | Accepted until 2027-01-31 (APR-ENF-027); measured with planted faults |
