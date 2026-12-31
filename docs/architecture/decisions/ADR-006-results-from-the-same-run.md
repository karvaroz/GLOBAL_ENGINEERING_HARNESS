# ADR-006: A passed check or test counts only from the same workflow run

| Field | Value |
|---|---|
| ID | ADR-006 |
| Status | ACCEPTED |
| Date | 2026-12-30 |
| Deciders | Karina Vargas Rios (approver, APR-ENF-027); design session (author) |
| Supersedes / superseded by | — |
| Related | DESIGN-ENF-003 section 4; ADR-005; REQ-ENF-027, 028; THR-RUN-01, 02 |

## Context
`rule_verdict.py` (TASK-ENF-016, in review when this was written; merged since, D-140) reads result records from the commit. It counts a record of a check when its files, rule texts, versions and hashes fit. Its own decision record says that a made-up stored run gives a false "may merge". The author of a change writes the commit, so the author can write such a record.

The command also runs no project code, on purpose (REQ-ENF-017). Something else has to run the project's tests.

## Options considered
1. **Keep reading check results from the commit.** Works offline. A typed pass counts.
2. **Let the verdict run the tests itself.** One command. Project code would then run beside the program that judges it.
3. **Run the tests in one job, hand the results to the verdict in another job of the same workflow run.** The author cannot type a result. Hostile test code can still fake its own exit code.
4. **Signed results.** The signing key would be in the workflow, which a pull request can change. No gain before the gateway.

## Decision
Option 3. In a workflow, `rule_verdict.py` gets the folder with the outcomes of this run. A stored PASSED of any check or test then counts for nothing. Harness checks and scanners that run no project code have a job of their own. A stored FAILED still counts until it is ended (GOV-DOD-011). Reviews, approvals and waivers are still read from the commit. The status of the project works the same way, from a run on each push to the main branch.

The verdict takes only outcomes from the folder, works out hashes and versions itself, and refuses whatever the approved check plan does not contain.

This needs changed texts of GOV-DOD-010 and 011, which the owner approves separately. The folder is kept as an artifact of the workflow run, with its hash in the results file, so that a reviewer can reproduce the verdict.

Outside a workflow, option 1 stays for a local preview, which is marked as a preview and never as a verdict.

## Consequences
- Project code can still forge every outcome of the first job, not only its own.
- Artifacts are kept for 90 days at most by this design. After that, a verdict can only be repeated with a new run.
- A check that the workflow does not run is NOT_RUN, even when it passed elsewhere.
- Results are always fresh for the commit that is judged, and need no extra commit.
- Checks run again on every push. The time is measured with the first project.
- A pull request can still change the workflow itself (ADR-005). Only the gateway prevents that. The gateway's verifier takes over the first job without a change to the format.
- Rollback: leave the option out.

## Status history
| Date | Status | By |
|---|---|---|
| 2026-12-30 | PROPOSED | Design session |
| 2026-12-30 | ACCEPTED | Karina Vargas Rios (APR-ENF-027); the rule texts need their own approval |
