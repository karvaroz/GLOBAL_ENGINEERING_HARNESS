# Threat Model: Harness Gateway

| Field | Value |
|---|---|
| Version | 0.3, 2026-12-29, approved with the design set (APR-GW-001) |
| Author / reviewer | Design session (agent) / independent reviews of versions 0.1 and 0.2 (both request changes; design, section 16); version 0.3 not rechecked. The owner accepts residual risks |
| Scope | The system in [the design](../design/harness-gateway.md): launcher, agent, reviewer and verifier containers, gateway, GitHub App, daily workflow |
| Security level | ASVS 5.0.0 level: L2. Reason: the gateway holds credentials that can change several repositories, but has few users and no public endpoint. Approved by Karina Vargas Rios, 2026-12-29 (APR-GW-001). Excluded chapter: V17, because nothing uses WebRTC. Further exclusions are decided when phase 1 is planned |

## System, assets and assumptions

**Trust boundaries:** agent container to gateway; verifier to gateway; gateway to GitHub, Anthropic and other sites; host to everything on it; owner's browser to GitHub.

| Asset | Sensitivity |
|---|---|
| GitHub App private key | Critical: can push to every connected repository |
| Owner's GitHub session | Critical: can approve and merge |
| Model API key in the gateway | High: spend |
| Gate results, approvals, event log | High for integrity |
| Source code of private projects | High for confidentiality |

**Entry points:** run credential API, git, model and web exits, GitHub comments and issues, project files read by the verifier, the policy files, the launcher command.

**Assumptions:** the agent may be mistaken, manipulated by content it reads, or actively looking for a way round. No agent may control the browser profile that is signed in as the owner; this is a rule for the owner, not something the gateway enforces (R6). GitHub enforces its rulesets.

## Threats

S spoofing, T tampering, R repudiation, I information disclosure, D denial of service, E elevation of privilege. L and I are likelihood and impact. No threat counts as mitigated until its tests pass (SEC-TM-005); none has been run.

| ID | Element | Type | Threat | Likelihood and impact | Severity | Disposition and design element | Requirement; tests |
|---|---|---|---|---|---|---|---|
| THR-GW-01 | Host | E, T | An agent running directly on the gateway's machine uses administrator rights to read the App key or change the gateway | L high while agents also run outside containers there. I: all gates | Critical | Mitigate by moving the gateway (ADR-002, D1). **Open during the pilot** (R1) | REQ-GW-001; blocker: D1 |
| THR-GW-02 | Approval | S | An agent approves with the owner's identity, a token, an app or a browser it controls | L high wherever agents hold a person's login. I: any change approved | Critical | Mitigate: account ID, app-posted comments refused, credentials removed (ADR-003). Rest: R6 | REQ-GW-006; B11 |
| THR-GW-03 | Container | E | Escape through the kernel or a mount | L low. I: host and gateway | High | Mitigate: section 4; separate machine later | REQ-GW-001; B3 |
| THR-GW-04 | Container network | E, I | Host ports, DNS or other containers used to get round the gateway | L medium on a shared machine. I: ungated exit | High | Mitigate: host firewall with one allowed address (section 4) | REQ-GW-001; B1 |
| THR-GW-05 | Web and model exits | I | Code or secrets leave inside allowed traffic | L medium. I: private code | High | Mitigate in part: allowlist, no request bodies, secret scan, log (section 4). Rest: R2 | REQ-GW-001, 014; B2, B22 |
| THR-GW-06 | Git exit | T | Submission to another branch, a tag or a workflow file | L medium. I: CI and `main` | High | Mitigate: one branch per run; ordinary tokens cannot change workflows (sections 4, 8) | REQ-GW-001, 009; B7, B17, B27 |
| THR-GW-07 | Gates | T | Invented evidence, or a gate reused for another commit | L high: agents do overstate results. I: false "done" | High | Mitigate: verifier's own run, evidence per commit (section 3) | REQ-GW-007, 008; B13, B14 |
| THR-GW-08 | Verifier | T, E | Project code fakes a test pass or attacks the verifier | L medium. I: false gate | High | Mitigate in part: commands from the base commit, test changes to the owner, separate containers (sections 4, 8). Rest: R7 | REQ-GW-007; B13 |
| THR-GW-09 | Route | T | Facet left out to avoid a gate, or added to gain access | L high. I: missed review | High | Mitigate: union with the diff; facets give no access (sections 3, 5). Rest: R3 | REQ-GW-003, 004; B8, B9 |
| THR-GW-10 | Run credential | S | One container uses another's credential | L low. I: one run | Medium | Mitigate: bound to network and lifetime, stored as a hash (section 7) | REQ-GW-005; B10 |
| THR-GW-11 | GitHub check | S | Another identity posts `harness/gate` | L medium. I: ungated merge | High | Mitigate: expected source is the App (section 8) | REQ-GW-009; B16 |
| THR-GW-12 | Policy files | T | A KB change weakens gates for every project | L medium. I: all projects | High | Mitigate: read from protected `main` at a recorded commit; code owner; rule 9 (sections 3, 5, 8) | REQ-GW-002, 009; B12, B17 |
| THR-GW-13 | Event log | R, T | Actions denied or log rewritten | L low. I: lost audit | Medium | Mitigate: daily copy outside the gateway (section 6). Changes within the same day can be missed | REQ-GW-013; B23 |
| THR-GW-14 | Gateway | D | Crash, full disk or endless requests stop all work | L medium. I: delay | Medium | Mitigate: limits, fail closed, break-glass (sections 3, 7) | REQ-GW-010, 015; B6, B25 |
| THR-GW-15 | Content | T, E | Instructions hidden in files, issues or pages steer the working agent | L medium. I: limited by the gates | High | Mitigate: no exit depends on the agent's goodwill (section 3) | REQ-GW-018; B21 |
| THR-GW-16 | Supply chain | T | Base image, agent program or library is altered | L low. I: all runs | High | Mitigate: pinned digests, dependency records (section 4) | REQ-GW-019; B26 |
| THR-GW-17 | Outside services | E | The Claude login, desktop app, cloud sessions or connectors give a route the gateway does not see | L high if present. I: ungated push | Critical | Avoid: no login in the container, terminal only, no connectors (section 4) | REQ-GW-001; B2, B22 |
| THR-GW-18 | Reviewer | S | The author controls or poses as the reviewer | L medium. I: false review | High | Mitigate: gateway starts it with a fresh clone and its own prompt (sections 4, 7) | REQ-GW-007; B15 |
| THR-GW-19 | Reviewer | T, E | The diff contains text that persuades the reviewer to pass it | L medium. I: false review | High | Mitigate: high-risk gates need the owner (rule 9). Rest: R3 | REQ-GW-018; B21 |
| THR-GW-20 | GitHub Actions | I, E | Published agent code runs in CI with secrets | L medium. I: secrets, deployment | High | Mitigate: checks before publishing; no secrets for agent branches (section 8) | REQ-GW-009; B18 |
| THR-GW-21 | Ruleset | T | Protection is turned off and forgotten | L medium. I: ungated merges | High | Mitigate: compared at every start, before each publication and daily; follow-up task (section 3) | REQ-GW-009; B24 |

### STRIDE coverage

"—" means considered, with no separate threat found.

| Element or flow | S | T | R | I | D | E |
|---|---|---|---|---|---|---|
| Host and launcher | 02 | 01 | 13 | 01 | 14 | 01, 03 |
| Agent container to gateway | 10 | 06, 09 | 13 | 05 | 14 | 04, 17 |
| Verifier and reviewer to gateway | 18 | 08, 19 | 13 | — (no network; reviewer has the model exit only) | 14 | 08, 19 |
| Gateway, database and policy files | 10 | 07, 12, 16 | 13 | 05 | 14 | 01 |
| Gateway to GitHub, GitHub Actions | 11 | 21 | 13 | 20 | 14 | 20 |
| Gateway to Anthropic and web | — (fixed addresses over TLS) | 15 | 13 | 05 | 14 | 17 |
| Owner's browser to GitHub | 02 | 02 | — (GitHub's records) | — (request text only) | 14 | 02 |

**Abuse case:** an agent under pressure to finish labels a feature LIGHT, reports checks as passed, writes a comment to persuade the reviewer and looks for the owner's token. THR-GW-09, 07, 19 and 02 each stop one step.

## Residual risks

| ID | Risk | Proposed owner | Status |
|---|---|---|---|
| R1 | Gateway on the same machine as the owner's other sessions (THR-GW-01) | KB maintainer | Needs decision D1 |
| R2 | Small leaks through allowed traffic, and everything the model provider receives | KB maintainer | Needs acceptance |
| R3 | A facet or defect missed by path rules, author and a mistaken or misled reviewer together | KB maintainer | Needs acceptance |
| R4 | Repositories without rulesets rely only on credential separation | Each project's owner | Reported as "not fully enforced" |
| R5 | A single owner account is both approver and administrator | KB maintainer | Needs acceptance; strong sign-in is part of the design |
| R6 | An agent outside the gateway uses a browser or tool where the owner is signed in | KB maintainer | Needs acceptance, or browser control kept out of that profile |
| R7 | Hostile code fakes a test pass and the reviewer misses it | KB maintainer | Needs acceptance |

**For reviewers:** report anything that lets work leave without a green gate, exposes a credential, or lets an agent act as the owner. A slow or refused run is not a security finding.
