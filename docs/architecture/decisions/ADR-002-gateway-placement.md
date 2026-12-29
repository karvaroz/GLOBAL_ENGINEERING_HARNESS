# ADR-002: Where the gateway runs

| Field | Value |
|---|---|
| ID | ADR-002 |
| Status | PROPOSED |
| Date | 2026-12-29 |
| Deciders | KB maintainer (pending); design session (author) |
| Supersedes / superseded by | — |
| Related | REQ-GW-001, 010; THR-GW-01, 03; R1 |

## Context
Whoever controls the gateway's machine controls the gateway. On a personal workstation, a process that runs as an administrator can read the App key and change gates. A workstation also shares its memory with other work.

## Options considered
1. **The owner's workstation.** Free and quick to build. An agent started directly on it, outside the launcher, could defeat it.
2. **A second WSL distribution.** Free. It looks separate, but WSL distributions share one virtual machine and Windows can start any of them, so it is not a strong barrier (Assumption: not tested here).
3. **A virtual machine on this computer.** Free or included, stronger barrier, but takes a fixed share of memory.
4. **A small separate machine or cloud server for the gateway and the agent containers.** Strongest barrier, does not share a workstation's memory, works when the workstation is off. Recurring cost (paid; price not researched) and one more server to keep updated. The owner reaches it over SSH with a key that agents do not hold.

## Decision
Proposed: option 1 for the pilot, option 4 before any project is reported as fully enforced. The gateway and launcher are built so that moving them is a configuration change. While it runs on this machine, reports say: "enforced for runs started by the launcher; not protected from a session on the host".

## Consequences
- The pilot costs nothing and tests the design before money is spent.
- The strong claim waits for the move. Provider and price need their own comparison (GOV-PRIN-021).
- After the move, a new App key is created and the pilot's key is revoked.

## Status history
| Date | Status | By |
|---|---|---|
| 2026-12-29 | PROPOSED | Design session |
