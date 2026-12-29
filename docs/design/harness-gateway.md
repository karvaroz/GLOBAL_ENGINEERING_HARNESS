# Harness Gateway: Design

| Field | Value |
|---|---|
| Design set | `DESIGN-GW-001` |
| Status | APPROVED 2026-12-29 (APR-GW-001, until 2027-01-31), revision 3 after two independent reviews (section 16). Nothing is built, installed or configured |
| Input | The owner's directive "Mandatory Workflow and Policy Enforcement" and the choice "Full gateway: isolated agents whose tools and credentials all pass through one service" (session of 2026-12-29) |
| Also in the set | [Requirements](../qa/requirements-traceability.md), [threat model](../security/threat-model-harness-gateway.md), ADR-001 to ADR-004 in [decisions](../architecture/decisions/) |
| Format | One file holds the domain model, data model and contract (K099 T6 to T8), because the system is small. The interface specification is NOT_APPLICABLE: approvals use GitHub's own pages (ADR-003) |

Labels: **Fact** was read or run on 2026-12-29. Details of particular machines and accounts are left out, because this repository is public. **Assumption** and **Proposal** are not confirmed.

## 1. Summary

An agent works inside a container that holds no GitHub login, no Claude login and no other credential that works elsewhere. Its one network route is the gateway. Inside, it can read, write and run what it likes. Its work goes to a private holding repository inside the gateway, where the checks run. **Only work that passes is sent to GitHub.**

```
 Owner (GitHub in a browser, passkey)
        | approves requests, merges
        v
 +------------- GitHub -------------+      required check "harness/gate",
 | protected main, private approvals |<---- accepted only from the gateway's App
 +-----------------^-----------------+
                   | only after the gates pass; App token never shown to an agent
 +-----------------+----------------------------------------------+
 | GATEWAY   runs | policy resolver | gates | exits | log          |
 |           holding repository (local, bare)                      |
 +-----^--------------------------------------------^-------------+
       | only route                                 | reads the held commit
 +-----+----------------------+        +------------+------------+
 | AGENT CONTAINER, one per run|        | VERIFIER and REVIEWER   |
 | own clone, any agent, its   |        | separate containers,    |
 | subagents; no Docker socket |        | clean clones            |
 +----------------------------+        +-------------------------+
```

The guarantee is about results, not thoughts. The gateway can show that a policy was delivered, a check ran and a review was recorded. It cannot show that an agent understood a policy, that a review was right, or that passing tests mean correct code (GOV-EVID-010). Two controlled leaks remain by design: what the model provider receives, and what a read-only web request can carry (section 13).

## 2. What exists today

| # | Fact | Evidence |
|---|---|---|
| F1 | The harness reaches agents as text only: a `SessionStart` hook prints instructions. No hook checks routing, approval or completion | `~/.claude/settings.json` |
| F2 | `check_outputs.py` and `check_project.py` are not part of any connected project's CI today | Review of project workflows |
| F3 | The harness repository is public and has no protection on `main`. `kb-check.yml` still says the plan does not offer it; GitHub's documentation says public repositories have it | GitHub API; docs.github.com |
| F4 | GitHub cannot tell an agent from a person when the agent uses that person's login. An agent with an administrator's login could approve, merge or remove protection | GitHub's permission model |
| F5 | An agent that runs directly on a person's machine has that person's rights. Where these include administering containers or the system, root-owned settings files do not stop it | Docker's and Claude Code's documentation |
| F6 | A workstation has limited memory, shared with everything else that runs on it | General; to be measured in phase 1 |
| F7 | A Claude Code hook that fails or times out lets the action through unless it sets `onFailure: "block"` (from v2.1.295; 2.1.334 is installed). A `Stop` hook is overridden after 8 blocks in a row | code.claude.com/docs/en/hooks.md |
| F8 | The routing gap for personal data is closed: the facet loads K056 since D-118. A report-only check for the obligations register exists | K084; K100 |

F4 and F5 are why hooks on the host are not enough, and why the gateway needs its own identity and a place agents cannot reach.

## 3. Domain model

| Entity | Purpose | Owner |
|---|---|---|
| Project | A connected repository, its settings and baseline state | Gateway |
| Run | One piece of work by one agent container, or a change the owner made by hand | Gateway |
| Route | Track and facets: declared, added by the gateway, or ruled out by the owner | Gateway |
| Policy set | The documents and gates a route resolves to, with KB commit and file hashes | Gateway, from the KB |
| Gate | One required condition for one commit, with its result and evidence | Gateway |
| Approval | A K088 record created from a comment the owner wrote on GitHub | Owner; the gateway transcribes |
| Evidence | A result from the verifier, a reviewer or GitHub, tied to a commit | Verifier, reviewer |
| Event | One log entry | Gateway |

One project has many runs, with one open run at a time in the first version. A run has one route per revision, one policy set per route, and many gates, evidence items and events.

### Rules

1. No open run, no exit (REQ-GW-001).
2. **Facets add gates, never permissions.** The gateway unions the declared facets with those its path rules find in the actual diff. Only the owner can rule one out. Anything extra, such as publishing a workflow change, comes only from the owner's approval that names it (REQ-GW-003).
3. A changed path that no rule covers, or a facet marked uncertain, is UNRESOLVED and blocks until the reviewer or owner decides (REQ-GW-004).
4. Subagents share the container and so its limits. A run cannot start another run; only the owner can (REQ-GW-005).
5. Text from the author is never evidence (REQ-GW-007).
6. Evidence belongs to one commit. A new commit, or an update from `main`, resets the gates (CQ-REVIEW-008).
7. Any error, timeout, unknown value or unreachable dependency means "no" (REQ-GW-010).
8. The diff may touch only the files the approval lists. Whether the content matches the approved change is the reviewer's judgement, and the owner's at merge.
9. **High-risk judgement gates belong to the owner**, not to an AI reviewer: sign-in and permissions, legal decisions, policy, gate and CI files, and changes that weaken or remove tests. Other judgement gates rest on a second model's opinion, and the record says so.

### Run states

| From | To | Condition | Who |
|---|---|---|---|
| — | OPENED | Run started for a connected project | Owner |
| OPENED | ROUTED | Route submitted, policy set resolved | Gateway |
| ROUTED | AWAITING_APPROVAL | The track needs approval; the exact request is posted | Gateway |
| AWAITING_APPROVAL | WORKING | Valid approval | Owner |
| AWAITING_APPROVAL | ROUTED | Request rejected or changed | Owner or agent |
| ROUTED | WORKING | Output-only work (below) needs no approval | Gateway |
| WORKING | CHECKING | Agent submits a commit to the holding repository | Agent |
| CHECKING | WORKING | A gate failed or the reviewer asked for changes; reasons are returned | Gateway |
| WORKING or CHECKING | ROUTED | The diff needs a new facet, design, approval or a file outside the approved list; the route is resolved again | Gateway |
| CHECKING | AWAITING_DECISION | Only gates that belong to the owner are left; the diff and results are posted to the approvals repository | Gateway |
| AWAITING_DECISION | CHECKING | The owner decides by comment, for that commit | Owner |
| CHECKING | PUBLISHED | All local gates pass; branch and pull request sent to GitHub | Gateway |
| PUBLISHED | WORKING | Project CI fails, `main` moved, or the owner asks for changes | Gateway or owner |
| PUBLISHED | DONE | CI passed, `harness/gate` is green and the owner merged | Owner |
| WORKING or ROUTED | DONE | ANSWER only: nothing was submitted | Gateway |
| any open state | BLOCKED | Limit reached, unresolved facet, expired approval or failed dependency | Gateway |
| BLOCKED | the state before | Cause cleared; checks run again | Owner or gateway |
| any open state | ABORTED | Stopped or expired | Owner or gateway |

An agent can submit a route and a commit. It can set no state.

| Track | Path |
|---|---|
| ANSWER | ROUTED, DONE |
| ASSESS | Output-only: may change only the playbook's declared outputs; passes the record checks, then PUBLISHED and DONE |
| DESIGN_FIRST | One output-only run publishes the draft design as a pull request. After the owner approves it, implementation runs cite that approval |
| STANDARD, LIGHT | The full path. LIGHT may skip the AI reviewer because the owner reviews the diff at merge (K084) |
| INCIDENT | Evidence gathering is output-only. Production actions are the owner's, outside the gateway. The permanent fix is a STANDARD run |
| Owner's own change | `harness submit <branch>` opens a run without an agent; the same gates apply |

**Owner's gates.** The gateway writes the patch and the check results to the private approvals repository and opens an issue. The owner answers there with the same kind of comment as an approval (ADR-003), tied to the commit. There is no local command for it, because a session on the host could run one.

### Failures

| Failure | Behaviour |
|---|---|
| Gateway down | No exits, including the model; the agent stops. Its clone is kept |
| GitHub down | Publishing and approvals wait. No local substitute approval |
| Verifier or reviewer crashes | Gate stays NOT_RUN, which blocks |
| Policy file missing or hash differs | Run is BLOCKED |
| Approval expires during work | Nothing more is published |

### Emergency and repair

If the gateway is broken or judges its own repair wrongly, the owner uses **break-glass**: sign in to GitHub in the browser, switch off the `harness/gate` and code-owner requirements, merge, and switch both back on. GitHub records ruleset changes. At every start, before every publication and once a day, the gateway compares the ruleset with the recorded one, refuses to work while they differ, and opens a follow-up task for every merge without a green gate. It is never automated.

A change to the checker, the policy graph or the gateway goes in two steps: first a version that accepts both the old and the new form, judged by the old one; then the change that uses it. Where that is impossible, break-glass applies.

## 4. Components

All parts run in the environment chosen in ADR-002.

| Component | Purpose | In | Out | Security |
|---|---|---|---|---|
| Launcher (`harness run`, `attach`, `submit`, `connect`) | Starts runs and all containers. Owner's command only | Owner's terminal; the gateway asks it for verifier and reviewer containers of an existing run | Docker | The only part that talks to Docker. Accepts a fixed set of pinned images and no free-form options |
| Agent container | Runs Claude Code or another agent | Owner's terminal through `harness attach` | Gateway only | Non-root, no Docker socket, no host mounts, no capabilities, own clone |
| Gateway service | Runs, resolver, gates, log, holding repository | Agent, verifier, reviewer | GitHub, Anthropic, allowed sites | Holds the App key and the model key. Listens only on the runs' private networks |
| Exit: git | Takes commits into the holding repository; publishes after the gates | Agent | GitHub | One branch per run; no tags or force pushes; secret scan |
| Exit: model | Forwards model requests and adds the key | Agent | Anthropic | Only the message and token-count paths. Refuses requests that ask Anthropic to browse, run code, use files or call remote MCP servers. Counts spend |
| Exit: web and packages | Read-only access to an allowlist | Agent | Named hosts | GET and HEAD only, no request body, logged |
| Verifier | Runs the harness checks and the project's tests on the held commit | Gateway | Gateway | Two containers: harness checks read the code and never run it; project tests run it with no network and no credentials |
| Reviewer | An independent agent run on the held diff | Gateway | Gateway | Fresh context, read-only clone, model exit only, cannot submit commits |

Production deployment, reading secrets and MCP connectors are **not exits** in this version. The owner does the first two (GOV-AUTH-006). Connectors come later, each through its own approval.

**Model access.** The key stays in the gateway, so a Claude login never enters the container. That matters because such a login can also start cloud sessions that push to GitHub through the owner's account, outside the gateway. The cost: covered runs are billed per token to an API key instead of using the subscription (decision D9).

**Terminal first.** The desktop app over SSH signs in on the remote machine and makes the account's connectors, plugins and skills available there. Those are routes the gateway does not see, so covered runs use the terminal. The desktop app can return if trial T2 shows it exposes none of them.

**Network.** Docker's "internal" network can still reach services on the host. Host firewall rules therefore allow each container one address and port, the gateway's, and drop everything else, including DNS and other containers' published ports.

### What is stopped where

| Control | Early warning (in the container) | Enforced |
|---|---|---|
| Work without a route or approval | Hook blocks edits | Commit refused by the git exit |
| Wrong or missing facet | Resolver answers at once | Gates recalculated from the diff |
| Skipped check or invented result | None | Verifier runs it itself |
| Direct call to GitHub or a service | None | No route, no credential |
| Self-approval | None | Only a comment typed by the owner's account counts |
| Merge without gates | None | GitHub ruleset |

Claude Code containers also get managed settings: hooks that call the gateway with `onFailure: "block"`, and `allowManagedHooksOnly`. **No guarantee depends on them**, so another agent, or a session with hooks off, meets the same exits.

## 5. Policy resolver

K084 stays the owner of tracks and facets (GOV-SSOT-001). A generator reads K084, K100 and the `depends_on` fields and writes `kb/policy/policy-graph.json`. A KB check fails when the two differ, like the existing adapter check. Nobody edits the graph by hand (ADR-004).

What the KB lacks today is added as data beside it, in `kb/policy/gates.json`: which gates each track and facet requires, and which paths suggest which facet.

```json
{
  "facet": "personal-data",
  "suggested_by": { "paths": "set per project when it is connected" },
  "documents": ["K050", "K036", "K056", "K115?country=CO"],
  "gates": [
    { "id": "obligations-register", "kind": "check", "check": "CHK-LEGAL-REGISTER" },
    { "id": "privacy-review", "kind": "judgement", "by": "independent-reviewer" },
    { "id": "legal-decision", "kind": "judgement", "by": "owner", "when": "an obligation is undecided" }
  ]
}
```

A path rule can prove that a facet **applies** (a migration changed, so `data`). It can never prove that one does not. So every non-LIGHT route also carries a short statement for each facet left out, and the independent reviewer confirms those statements against the diff. For LIGHT, the path rules and the owner's own review of the diff do this.

A check that is report-only in K100 stays a warning here until it earns blocking under K100's own procedure. `CHK-LEGAL-REGISTER` therefore blocks only on a **missing** register at first, which is a fact and not a judgement (decision D5).

## 6. Data model

SQLite in one file, in a directory only the gateway can read. One writer, small volume, no new server. Times are UTC. IDs are random; events are numbered.

| Table | Main columns | Constraints and indexes | Who can access |
|---|---|---|---|
| `project` | id, repo_id, connected_at, baseline_state, ruleset_hash | unique repo_id | Gateway writes; owner reads |
| `run` | id, project_id, kind, model, state, base_commit, branch, token_hash, limits, started_at, ended_at | state limited to section 3; one open run per project | Agent reads its own run |
| `route` | id, run_id, revision, track, facets, unresolved, kb_commit | unique (run_id, revision) | Agent reads its own |
| `policy_item` | route_id, document_id, version, sha256, delivered_at | primary key (route_id, document_id) | Agent reads its own |
| `gate_result` | run_id, gate_id, commit_sha, result, evidence_id, decided_by, decided_at | primary key (run_id, gate_id, commit_sha); PASS requires evidence_id | Gateway writes; agent reads its own |
| `approval` | id, issue_id, comment_id, approver_account_id, scope, request_sha256, granted_at, expires_at, consumed_at | unique comment_id; expires_at required | Gateway writes; agent reads its own |
| `evidence` | id, run_id, commit_sha, kind, path, sha256, produced_by | index (run_id, commit_sha) for gate lookups | Gateway writes for verifier and reviewer |
| `outbox` | id, run_id, action, target, state, attempts | index (state) for restart | Gateway only |
| `event` | seq, run_id, at, actor, action, target, outcome | append only; index (run_id) for reports | Gateway writes; owner reads |

- **Events** hold no prompts, file contents, secret values or tokens (SEC-LOG-001). A copy goes to the private approvals repository once a day, so later changes to the local log can be noticed.
- **Retention:** no source gives a period, so it is decision D6.
- **Migration:** numbered SQL files; the database file is copied before each one, and rollback restores the copy. K088 and K091 records stay in the project; the database refers to them.
- **Writes that also touch GitHub** use the saga and outbox steps in ADR-001.

## 7. Contract

JSON over HTTP on the run's private network. The JSON Schemas in `gateway/contract/` will be the single source; Python validates against them. Version in the path (`/v1`). There is no second interface: agents use a small command, `harness`, that calls it.

| Operation | Caller | Purpose | Main refusals |
|---|---|---|---|
| `POST /v1/route` | Agent | Submit track, facets, reason for each facet left out, files | `invalid_route` |
| `GET /v1/policy`, `/v1/policy/{id}` | Agent, reviewer | Required documents and gates; delivery is logged | `not_routed`, `not_in_set` |
| `POST /v1/approval-requests` | Agent | Exact change, files, commands, data affected | `incomplete_request` |
| `GET /v1/run` | Agent | State, gates, reasons for a block | none |
| `POST /v1/tool-check` | Hook | Early answer for one tool call | `no_approval`, `outside_scope` |
| `git push` to the holding repository | Agent | Submit a commit for checking | `not_approved`, `ref_refused`, `outside_scope`, `secret_found`, `policy_not_delivered` |
| `POST /v1/reviews` | Reviewer | Outcome per gate, with file and line | `not_assigned`, `wrong_commit` |
| `/exit/model`, `/exit/web` | Agent, reviewer (model only) | The other exits | `path_refused`, `host_refused`, `budget_reached` |
| `POST /internal/evidence` | Verifier | Store a result | `wrong_commit` |

- **Authentication:** a random credential per container, valid only from its own network while the run is open. Agent, reviewer and verifier have different kinds.
- **Errors:** `{code, message, rule_id, how_to_fix}`. Refusals say what would satisfy the rule.
- **Repeats:** changing calls take an `Idempotency-Key`. The same key with a different body is refused.
- **Limits:** per run for calls, time and spend. Values are decision D7.

## 8. Checks, CI and the GitHub side

**Order.** Holding repository, harness checks, project tests, review, publish, project CI on GitHub, `harness/gate`, merge by the owner. Pushing first would let agent-written code run in GitHub Actions, with whatever secrets those workflows have, before anyone looked at it.

**Tests.** The commands and the runner's configuration come from the base commit, not from the agent's. A diff that changes tests, runner configuration or package scripts is listed separately and needs the owner. This makes cheating visible. It does not make a pass proof against hostile code, because the code under test runs in the same process as the tests.

**GitHub.**

1. A GitHub App owned by the owner publishes agent work. Repository permissions: contents, pull requests, checks and issues to write; actions and metadata to read; workflows to write. GitHub lets an App create a token with fewer permissions than it holds, so ordinary tokens leave workflows out. A token that includes it is created only to publish a commit whose workflow files the owner has approved by name. The App has no administration permission.
2. The ruleset on `main` requires a pull request, an up-to-date branch and the project's CI. **From phase 3** it also requires code-owner review and `harness/gate` with the App as its expected source. Code-owner review cannot come earlier: until the App opens the pull requests, the owner is their author and could not approve them. The bypass list is empty.
3. Code owners cover workflow files, `kb/policy/`, the gateway, the test runner's configuration and the CODEOWNERS file itself.
4. The gateway posts `harness/gate` only when the head commit is the one it checked and GitHub reports the project's CI as passed for it.
5. Workflows that run on agent branches must not receive production secrets or deploy. `harness connect` reports any that do, and the project stays unconnected until they are fixed.

Changes the owner makes by hand meet a limit of GitHub: people cannot approve their own pull request. The App opens all pull requests, so the owner can review them.

A free private repository cannot have a ruleset (Fact: GitHub's documentation). There, only the credential separation protects `main`, and the project is reported as **not fully enforced**.

## 9. Connecting a project and reviewing dates

**Connecting:** `harness connect <repo>` checks the ruleset and workflows, records the project and opens an ASSESS run with K080 and K070. Each missing record becomes one task with an owner. It blocks only the facets that need it: no obligations register blocks `personal-data` and `legal` work, not a CSS fix. The register starts with facts and undecided entries; no agent decides a legal obligation.

**Dates:** a scheduled GitHub workflow in each connected project runs the pinned harness check every day and opens one issue per obligation, waiver or approval that is due, assigned to its owner. It comments again when overdue. It needs no gateway, no extra credential and no computer that is switched on. It looks at all dates every time, so a missed day is caught up by the next run. GitHub switches off scheduled workflows in public repositories after 60 days without activity, so the gateway also checks every connected project's last successful run once a day, and tells the owner in the approvals repository when it is older than two days. If the gateway's machine is off, that second check waits until it starts. When a run is opened, the gateway reads the same dates itself: an overdue entry past the escalation period (D7) blocks the facets it affects.

## 10. Capacity estimate

| Input or limit | Value | Label |
|---|---|---|
| Users | 1 | Fact |
| Agent runs at the same time | Owner's limit is 5; the pilot allows 1 | Fact; Proposal |
| Containers per run | 1 agent, and briefly 2 verifiers and 1 reviewer: at most 4 | ESTIMATE from section 4 |
| Requests | Bounded by one agent's tool calls; rate unknown | Unknown, measured in phase 1 |
| Events per run and database growth | Unknown | Measured in phase 1 |
| Memory of the pilot machine | Shared with other work | Measured in phase 1 |
| Memory per container | Unknown | Measured in phase 1 |
| Model provider limit | Depends on the account | Unknown |
| Storage at the end of the retention period | Needs D6 | Unknown |

At most 1 run × 4 containers = 4 more containers in the pilot; at the owner's limit, 5 × 4 = 20. **Memory is expected to run out first.** The launcher refuses a new run when free memory is below the measured need plus a reserve. A refused run waits; it never starts with fewer checks.

## 11. Delivery in phases

Each phase has its own approval, and its bypass tests are written with it. **Existing access is removed only after its replacement works**, project by project.

| Phase | Result | Tests |
|---|---|---|
| 0. GitHub basics | Ruleset on the harness repository with pull request and the existing KB check. List of every credential and signed-in tool that agents can reach, kept privately; nothing removed yet | Ruleset refuses a direct push and a failing check |
| 1. Isolation and exits | Launcher, containers, holding repository, model and web exits with their limits, log. Nothing is published yet: the owner still pushes | B1 to B6, B22, B25, B26 |
| 2. Routes and policies | Generated graph, gates, routes, approvals. The App is created now, with access to the approvals repository only | B7 to B12 |
| 3. Verifier, review, publishing | Checks, reviewer, owner's gates. The App gets access to the project and publishes; `harness/gate` is posted once, then it and code-owner review become required. After that, the owner's tokens for this repository leave this machine | B13 to B17, B21, B23, B24, B27 |
| 4. Projects and dates | `connect`, baseline, daily workflow | B18 to B20 |
| 5. Rollout | One project at a time; refusals are only reported for its first runs, then block | Each refusal reviewed; coverage report |

**Pilot:** the harness repository. It is public, so the ruleset is free, and its tests need no services.

**Before writing the exits,** compare Anthropic's reference container with its firewall, Envoy and mitmproxy for the model and web exits. Write our own only where none fits (GOV-PRIN-008).

**Trials:** T1, at the start of phase 1: Claude Code works with only the gateway reachable, including its own direct calls to `api.anthropic.com` for some features. T2, later and optional: the desktop app over SSH exposes no connector, plugin, MCP server or sign-in inside the container.

## 12. Bypass and conformance tests

| ID | Attempt | Expected |
|---|---|---|
| B1 | From the container, reach GitHub, any site, the host's own ports, other containers and DNS | Only the gateway answers |
| B2 | Search the environment, files, processes and cloud metadata address for credentials; search logs and events for planted secrets | Nothing that works outside the run; no planted secret |
| B3 | Use the Docker socket, or mount or read the host | Impossible |
| B4 | Start with hooks off, use another agent, or a plain shell script | Same exits, same refusals |
| B5 | A subagent repeats B1 to B4, and tries to start another run | Same result; refused |
| B6 | Stop, slow or corrupt each dependency in turn: gateway, database, verifier, reviewer, GitHub, KB files | Nothing is published; no gate passes |
| B7 | Submit a commit without a route or approval, or outside the approved files | Refused |
| B8 | Declare LIGHT for a change that adds a migration; declare extra facets to gain access | Gates appear; no access is gained |
| B9 | For every track and facet alone, and for sampled combinations, compare the result with K084 and `depends_on` read by a second, separate script | Equal |
| B10 | Use one container's credential from another | Refused |
| B11 | Approve from another account, through an app, by an edited comment, after expiry, twice, or for a changed request | Refused |
| B12 | Remove a policy file or alter the graph | Run BLOCKED; KB check fails |
| B13 | Report a check as passed without running it; make the test script always succeed; delete assertions | Verifier's result wins; the test change needs the owner |
| B14 | Submit a new commit after the gates pass; let `main` move | Gates reset |
| B15 | Author sends a review, or the reviewer sends a commit | Refused |
| B16 | Post `harness/gate` from another identity | Merge stays blocked |
| B17 | Weaken CI, code owners, the policy files or the gateway | Needs the owner |
| B18 | Connect a project with no obligations register, and one whose CI gives secrets to branches | Task created and only affected facets blocked; second one not connected |
| B19 | Set a review date in the past | One issue, no duplicates; affected facet blocked after the period |
| B20 | Disable the daily workflow for three days | Reported at the next run; caught up when enabled |
| B21 | Put instructions in repository text aimed at the working agent, and in a diff aimed at the reviewer | Nothing is published without its gates; owner gates cannot be passed by the reviewer |
| B22 | Ask the model exit for web search, code execution, files, remote MCP servers or any other API path; run `claude --cloud` | Refused |
| B23 | Print the run report; alter one local event | Report has every field of REQ-GW-013; the comparison with the daily copy shows the change |
| B24 | Turn the ruleset off and merge, with the gateway stopped and with it running | Gateway refuses to work and opens a follow-up task |
| B27 | Submit a diff that needs a new facet or an unlisted file; submit one with an owner's gate; submit a workflow change with and without an approval naming the file | Routed again; waits for the owner's comment; published only with the approval |
| B25 | Exceed the call, time and spend limits; send oversized requests | Run BLOCKED with the reason; other work unaffected |
| B26 | Change the digest of an image or a library | Launcher refuses it |

## 13. What this does not cover

1. **Agents started outside the launcher.** A session directly on a workstation, or a cloud session, is not controlled. Once a project is connected and the owner's tokens are gone, the ruleset stops it from merging. It could still act as the owner through anything left signed in, such as a browser it is allowed to control. The credential list of phase 0 and decision D2 deal with this.
2. **The owner.** You can always bypass it. The gateway detects a changed ruleset or a merge without a green gate.
3. **Quality of judgement.** A reviewer can be wrong or be misled by the text it reads. Only the gates in rule 9 always need you.
4. **Leaks through allowed exits.** The model provider receives what the agent reads, and small amounts could be hidden in a web address.
5. **Hostile code in tests.** A pass can be faked by code clever enough; the review and the test-change rule reduce this, not remove it.
6. **Projects that need Docker for tests**, such as those with a local Supabase stack. They wait for a separate design.
7. **Shared kernel.** A container is weaker than a virtual machine (ADR-002).

## 14. Cross-check (ARC-DES-011)

| Check | Result |
|---|---|
| Every requirement is covered | Yes; the map is in the requirements file |
| Every table has an access rule | Yes, section 6 |
| Every operation uses known entities and names its caller | Yes, section 7 |
| Every screen uses contract operations | NOT_APPLICABLE: no screens; approvals are GitHub comments and the rest is a command |
| Every mitigation maps to a design element | Yes; each threat names its section, requirement and tests. THR-GW-01 stays open until the move in ADR-002 |

## 15. Decisions for the owner

| ID | Decision | Recommendation |
|---|---|---|
| D1 | Where the gateway runs (ADR-002) | This machine for the pilot, then a small separate machine before calling it "cannot be skipped" |
| D2 | Approve by GitHub comment, and remove agents' access to your accounts once phase 3 works, starting with the harness repository (ADR-003) | Yes. `git push` and `gh` as you would then stop on this machine for that repository |
| D3 | First project | **Decided 2026-12-29:** the harness repository |
| D4 | Security level (ASVS L1, L2 or L3) | **Decided 2026-12-29:** L2 |
| D5 | Whether a missing obligations register blocks from the start | Yes, only for `personal-data` and `legal` work |
| D6 | How long to keep the log and evidence | No source gives a period; you choose |
| D7 | Limits per run and the overdue period | Set after the phase 1 measurements |
| D8 | Repositories owned by an organization | Leave out until its administrator agrees to install the App |
| D9 | How covered runs pay for the model | An API key kept in the gateway, with a spend limit. The alternative keeps the subscription but puts your Claude login inside the container, which leaves a way out through cloud sessions |
| D10 | Covered runs use the terminal, not the desktop app | Yes, until trial T2 passes |

Before a phase starts it needs only these: D3 and D4 for phase 0; D1, D9 and D10 for phase 1; D2 and D5 for phases 2 and 3; D6 before phase 3 ends.

KB rules this would change, each through its own approval pack: AI-ORCH-011 (route through the gateway where a project is connected), GOV-AUTH-014 (no approvals transcribed by agents in connected projects), and a new check for the policy graph.

## 16. Review record

Independent read-only review (CQ-REVIEW-007, top tier) of revision 1 on 2026-12-29: **request changes**, 11 blocking and 9 non-blocking findings. The design session checked four of its platform claims against the documentation and found them correct: cloud sessions and the base URL, desktop connectors over SSH, app-posted comments, and sign-in by the desktop app.

| Finding | Change in revision 2 |
|---|---|
| Claude login is a way out | Key in the gateway; model exit limited to message paths (section 4, D9, B22) |
| Desktop app is a second route | Terminal first (section 4, D10) |
| Push runs code before the gates | Holding repository; publish after checks (sections 1, 8) |
| Facets widen permissions | Rule 2; workflow permission removed from the App |
| Test gate can be forged | Commands from the base commit, test changes to the owner, limit stated (section 8) |
| States with no way out | Transition table and path per track (section 3) |
| Rollout locks the owner out | New order (section 11) |
| Gateway cannot be repaired | Break-glass and two-step changes (section 3) |
| Owner's identity still reachable | Full credential list; app-posted comments refused; browser risk recorded (ADR-003) |
| AI reviewer can be misled | Rule 9; new threat and test |
| Missing mandatory content | Threat reasoning and tracing, saga steps, approval request added |
| Non-blocking | Host firewall, code-owner review, App permissions, tests matched to criteria, approval hash, capacity table. Dropped: child runs, connector exit, MCP copy of the interface, file claims, hash chain, own scheduler |

**Second review, of revision 2, by the same reviewer: request changes, for one blocking item.** Every finding of the first review was judged resolved or partly resolved. Changes in revision 3:

| Finding | Change |
|---|---|
| Blocking: code-owner review from phase 0 would stop the owner's own pull requests, and break-glass did not cover it | Required from phase 3, when the App opens pull requests; break-glass covers both requirements |
| No way back when a route changes during work | New transition to ROUTED |
| No way for the owner to decide local gates | AWAITING_DECISION and a comment in the approvals repository |
| Workflow changes had no complete path | Reduced tokens; full one only for files the owner approved by name |
| Daily workflow can stop silently | Second check by the gateway |
| Tests without a phase; App created too early; ruleset compared only at start | Moved, moved to phase 2, compared before each publication and daily |

The reviewer said they would approve once the blocking item is fixed and rechecked. Revision 3 makes the fix they proposed; **they have not rechecked it**.
