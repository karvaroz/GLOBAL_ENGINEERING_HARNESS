# Implementation Plan: Harness Gateway

## Gate 1: design approval

**Granted** on 2026-12-29 for `DESIGN-GW-001`, until 2027-01-31 ([APR-GW-001](../../discovery/registers/approvals/APR-GW-001.json)). It covers [requirements](../qa/requirements-traceability.md) REQ-GW-001 to 019, the [design](../design/harness-gateway.md) revision 3, the [threat model](../security/threat-model-harness-gateway.md) 0.3, and ADR-001 to ADR-004. First project: the harness repository. Security level: ASVS L2.

It does not allow building, installing, changing GitHub settings, creating an App, removing credentials, spending money or changing KB rules.

ADR-002 (where the gateway runs) and ADR-003 (identities and approvals) stay PROPOSED: their decisions D1 and D2 are still the owner's to make, before phases 1 and 2.

## Phase 0

Tasks 1 to 4 were approved on 2026-12-29, until 2027-01-15 ([APR-GW-002](../../discovery/registers/approvals/APR-GW-002.json)). Their current state is in the task records.

**Objective:** changes reach `main` of the harness repository only through a pull request whose KB check passed, and the owner knows what access agents have today. It is useful even if no later phase is built.

| Order | Task | What changes | Kind |
|---|---|---|---|
| 1 | [TASK-GW-001](../../discovery/registers/tasks/TASK-GW-001.json) Publish the design set without machine and account details | Documents, one pull request | Documents |
| 2 | [TASK-GW-002](../../discovery/registers/tasks/TASK-GW-002.json) Correct the merge instructions | README, one skill step, one workflow comment | Documents |
| 3 | [TASK-GW-003](../../discovery/registers/tasks/TASK-GW-003.json) Protect `main` | One GitHub ruleset | Setting |
| any time | [TASK-GW-004](../../discovery/registers/tasks/TASK-GW-004.json) List reachable credentials | Nothing; a private list | Read-only |

Critical path: 1, 2, 3. Task 4 shares no files with the others and can run beside them. Everything is effort S, except task 4 (M). No dates are set.

**What changes for the owner after task 3:** work can no longer be merged on this machine and pushed to `main`. Every change, from any session, goes through a pull request.

**Done when** all acceptance criteria are met with recorded evidence, a session that did not write the change has reviewed it, and the owner has accepted it.

## Open items

| Item | Blocks | Who |
|---|---|---|
| Recheck of design revision 3 by the reviewer | Nothing in phase 0; needed before phase 1 is planned | Reviewer session |
| D1, D9, D10 (place, model payment, terminal) | Phase 1 | Owner |
| D2, D5 (approvals and access, register rule) | Phases 2 and 3 | Owner |
| D6, D7 (retention, limits) | End of phase 3; after phase 1 measurements | Owner |
| ASVS IDs for the security requirements | Planning of phase 1 | Planning session |

## Risks in phase 0

| Risk | Likelihood | Impact | Mitigation | If it happens |
|---|---|---|---|---|
| Machine and account details become public | Medium | High | Task 1 before any push; search of all pushed commits | Treat them as known; bring the credential changes forward |
| GitHub Actions is down and nothing can merge | Low | Medium | None needed beforehand | Owner switches the ruleset off, merges and switches it on |
| Another session still merges to its local `main` | Medium | Low | Task 2 first | Move the commits to a branch and open a pull request |
| A decision placeholder reaches `main`, because pull requests only warn about it | Medium | Low | Instruction in task 2 | The check on `main` fails; assign the ID in a new pull request |
| The ruleset is mistaken for full enforcement | Medium | Medium | Task 3 and the report say that an agent with the owner's login can switch it off | Phase 3 closes it |

GitHub's documentation confirms one assumption that was open when the design was approved: an App can ask for a token with fewer permissions than it holds.
