# ADR-003: Separate agent identity, and approvals written by the owner on GitHub

| Field | Value |
|---|---|
| ID | ADR-003 |
| Status | PROPOSED |
| Date | 2026-12-29 |
| Deciders | KB maintainer (pending); design session (author) |
| Supersedes / superseded by | — |
| Related | REQ-GW-006, 009, 014; THR-GW-02, 11; harness notes N29, N52 (deferred in D-71) |

## Context
When an agent acts with a person's GitHub login, GitHub cannot tell them apart. Today an agent also transcribes the owner's approval from the chat (GOV-AUTH-014), which an agent could invent. D-71 left the single-identity problem open. A gateway does not work without solving it.

## Options considered
1. **Keep one identity and accept the risk.** No effort; self-approval stays possible.
2. **A second GitHub user for agents.** Simple; long-lived token, and one more account to protect.
3. **A GitHub App for agents.** Its installation tokens are short-lived, limited to chosen repositories and permissions, and a required check can be tied to it. Needs a key kept in the gateway.
4. **For approvals: a page in the gateway with passkey sign-in.** Independent of GitHub, but a new screen and login to build and secure.
5. **For approvals: comments on GitHub by the owner.** Nothing to build, works from a phone, protected by the owner's passkey. Depends on GitHub being available.

## Decision
Options 3 and 5.

- Agents have no GitHub credential. The gateway uses the App's token for them.
- The gateway posts each approval request as an issue in a private approvals repository, with the exact change. The owner replies in that issue: `approve until <date>`, `approve single use` or `reject`.
- The gateway stores the full SHA-256 of the request and the issue it posted. It reads the comment back and checks the numeric account ID, that it was not posted through an app (`performed_via_github_app` is empty) or edited, that the issue text still has the stored hash, and the date. It then writes the K088 record. A changed request gets a new issue.
- A token of the owner can still post a comment that looks typed. So the owner's credentials must leave the reach of agents: command-line logins, tokens, SSH keys, operating-system credential stores, connections from cloud services, and browser profiles that agents may control. Phase 0 lists them privately, by name, without opening them. The owner removes them after phase 3 works, one repository or account at a time.
- In connected projects an approval given only in chat does not count.

## Consequences
- An approval takes one more step than answering in chat.
- `gh` and `git push` as the owner stop on this machine for connected repositories. A login that also serves unconnected projects is replaced by one limited to those projects.
- Until those credentials are gone, approvals are only as trustworthy as they are today, and reports say so.
- A single account is still both approver and administrator (R5).
- Cost: free. Rollback: sign in again and remove the App.

## Status history
| Date | Status | By |
|---|---|---|
| 2026-12-29 | PROPOSED | Design session |
