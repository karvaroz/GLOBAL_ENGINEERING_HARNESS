# ADR-001: Enforce the harness at the exits of an isolated environment

| Field | Value |
|---|---|
| ID | ADR-001 |
| Status | ACCEPTED |
| Date | 2026-12-29 |
| Deciders | Karina Vargas Rios (approver, APR-GW-001); design session (author) |
| Supersedes / superseded by | — |
| Related | REQ-GW-001, 003, 007, 009, 010, 016 |

## Context
Agents receive the harness as text and nothing checks that they follow it. The owner asked for enforcement that no agent, of any model, can skip, and chose a full gateway. Hooks on the host can be switched off for a run, fail open by default, exist only in some agents, and run with the same rights as the person who started the agent (design, F4, F5, F7).

## Options considered
1. **Keep instructions only.** Free; does not meet the requirement.
2. **Hooks and CI on the host.** Cheap and fast. Stops mistakes, not bypasses; the owner did not choose it.
3. **Approve every tool call in a central service.** Each file read and command waits for the service. Slow, needs an adapter per agent, and a shell command can hide what it does.
4. **Isolate the agent and control what leaves.** The agent is free inside a disposable container. A few exits are controlled, the same for every agent. Costs: build and upkeep of a service, memory per container, and wasted work when an exit refuses late.
5. **Buy a gateway product.** Covers model traffic or connectors, not the harness's own routes, approvals and gates. Anthropic's reference container, Envoy and mitmproxy are compared for the model and web exits before any are written (phase 1).

## Decision
Option 4, with hooks from option 2 as early warnings only. No guarantee may depend on code that runs inside the agent's container. The gateway is one Python process with SQLite, matching the existing harness tools. Work is checked in a holding repository inside the gateway and published afterwards.

**Consistency (ARC-DES-012): a saga with an outbox.** Each step is written to `outbox` before it runs. The key is the run and commit, so repeating a step is harmless.

| Step | If it fails or the gateway stops | Compensation |
|---|---|---|
| 1. Record the gates and the planned publication | Nothing outside has changed | None needed: one local transaction |
| 2. Push the branch to GitHub | On restart, read the branch and push only if it is missing | If the run is aborted, close the pull request. The branch stays for the owner to delete |
| 3. Open or update the pull request | On restart, find it by branch | Close it |
| 4. Post `harness/gate` for the commit | On restart, read the check and post it if missing | Post a failing result if a gate was reset |
| 5. Record the merge | Read from GitHub at the next check | None: GitHub is the truth for merges |

Until step 4 succeeds, the owner sees a pull request that cannot be merged.

## Consequences
- One place to enforce, log and test, for any agent.
- The owner maintains a security-critical service. If it is down, covered work cannot be published.
- Edits made without approval can happen inside a container; they cannot leave it.
- Software cost: free. Machine cost: see ADR-002. Model use through an API key is billed per token (paid, recurring; D9); the amount is not estimated.
- Rollback: turn off the ruleset's check and return to today's way of working. Projects are not changed by the gateway itself.

## Status history
| Date | Status | By |
|---|---|---|
| 2026-12-29 | PROPOSED | Design session |
| 2026-12-29 | ACCEPTED | Karina Vargas Rios (APR-GW-001) |
