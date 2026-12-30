# ADR-005: Where the verdict is computed, and when it counts

| Field | Value |
|---|---|
| ID | ADR-005 |
| Status | ACCEPTED |
| Date | 2026-12-30 |
| Deciders | Karina Vargas Rios (approver, APR-ENF-014); design session (author) |
| Supersedes / superseded by | — |
| Related | DESIGN-ENF-002; ADR-001, ADR-003; REQ-ENF-016, 023; THR-ENF-01, 02 |

## Context
The verdict must be computed where the author cannot change it. Facts from docs.github.com, read on 2026-12-30 (sources below):

- A `pull_request` workflow runs from the pull request's merge commit, so a pull request can change the workflow that checks it. [1]
- A `pull_request_target` workflow comes from the default branch, but must not run code from the pull request while it has secrets. A default policy now blocks it in public repositories. [2]
- Rulesets that require a specific workflow are configured by an organization or enterprise, not by a personal account. [3]
- A required check can name an app as its source. All workflows report as the same app, GitHub Actions. That two workflows cannot be told apart this way is an inference; the documentation does not say it outright. [4]
- Protected branches in private repositories are listed as a paid (Pro) feature. [5] The gateway design (section 8) records as a fact that a free private repository cannot have a ruleset. The pages read this time did not state it, so it is checked again before the first application is connected.

Agents also use the owner's login today, so they can merge or change the settings themselves (gateway design, F4).

Sources: [1] https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows · [2] https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target · [3] https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets · [4] https://docs.github.com/en/pull-requests/reference/status-checks · [5] https://docs.github.com/en/get-started/learning-about-github/githubs-plans

## Options considered
1. **Normal workflow in the project.** Free and simple; an agent can change it in its own pull request.
2. **`pull_request_target`.** The workflow cannot be changed by the pull request. Tests cannot run safely in it, it is blocked by default in public repositories, and the owner's login still gets round it.
3. **Only the gateway.** Not bypassable by design; nothing is checked until it is built.
4. **Option 1 now, and the same command inside the gateway later.**

## Decision
Option 4. One command, pinned to a harness commit, gives the same result in both places. In a project's workflow it is called **detection**: changes to the workflow, the pinned version, the baseline or the conventions are pointed out. Only the gateway's own check, `harness/gate`, is called **enforcement against bypass**.

## Consequences
- Value comes early, and nothing is thrown away when the gateway arrives.
- Until then, no report may say that agents cannot bypass the harness, and no project is "fully verified".
- A project whose plan cannot require checks is reported as "partly enforced".
- Rollback: remove the workflow step. Projects keep their records.

## Status history
| Date | Status | By |
|---|---|---|
| 2026-12-30 | PROPOSED | Design session |
| 2026-12-30 | ACCEPTED | Karina Vargas Rios (APR-ENF-014) |
