---
id: K062
title: GitHub Actions Profile
layer: profile
domains: [CICD]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.2.0
owner: kb-maintainer
last_reviewed: 2026-12-31
depends_on: [K048, K061, K037]
related: [K111, K011, K100, K120]
sources: [D06 §8, D03 §7, decision-log D-14 D-15, decision-log D-127]
supersedes: []
---

# GitHub Actions Profile

## Purpose

This is the first technology profile (D-14). It applies when a project uses GitHub Actions for CI/CD. It implements the platform-neutral CI/CD standard (K048) and the supply-chain standard (K037) for GitHub Actions, following the profile template (K061).

A profile may only make rules stricter. It never relaxes a universal MUST (GOV-PROF-003).

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| CICD-PIPE-002 (CI runs the same checks as local scripts) | CICD-GHA-007 |
| CICD-PIPE-003 (checks by stage) | CICD-GHA-001, CICD-GHA-005 |
| CICD-PIPE-004 (mandatory controls with automated enforcement) | CICD-GHA-006, CICD-GHA-008 |
| GOV-AUTH-006 (no automatic production deployment) | CICD-GHA-002 |
| SEC-SUPPLY-002 (no new critical vulnerability at merge) | CICD-GHA-008 |
| SEC-SUPPLY-003 (CI/CD pipeline integrity) | CICD-GHA-003 |
| SEC-SECRETS-001, SEC-AUTHZ-003 (secrets handling, least privilege) | CICD-GHA-004 |
| GOV-PRIN-006 (prefer free tools) | CICD-GHA-005 |

## Profile sections (K061)

| Section | Content |
|---|---|
| Recommended architecture | NOT_APPLICABLE: a CI platform has no application architecture. |
| Layout and conventions | NOT_APPLICABLE: GitHub fixes the workflow folder, and the rules of this profile cover the content of the files. |
| Coding standards | NOT_APPLICABLE: workflow files follow the project's existing formatting; no GitHub-specific conventions are defined by the sources. |
| Security requirements | CICD-GHA-002, CICD-GHA-003, CICD-GHA-004. |
| Testing strategy | CICD-GHA-001 runs the project's tests (K045) on pull requests; no further GitHub-specific testing rules. |
| Performance considerations | NOT_APPLICABLE: no performance rules for the CI platform itself in the sources. |
| Recommended tooling | CICD-GHA-005; licences and cost classes in K111. |
| Automated checks | CHK-NO-PROD-AUTODEPLOY, CHK-GHA-PINNED-ACTIONS, CHK-CI-LOCAL-PARITY, and the CICD-GHA-008 gate checks. They are planned harness checks (W5): report-only first, blocking from W7 (CICD-PIPE-005). |
| Compatibility requirements | Open: runner types (GitHub-hosted or self-hosted) and version constraints are not covered by the sources. |

## Rules

### CICD-GHA-001 · MUST

Run workflows on pull requests and relevant branches covering:

1. code quality;
2. security scanning;
3. dependency auditing;
4. automated tests;
5. build validation;
6. secret detection.

- **Concepts:** C230
- **Sources:** D05§6; D06§8; D10§4
- **Origin:** source
- **Status:** approved
- **Verification:** Workflow inventory.
- **Enforceability:** E-STRUCT
- **Checks:** —

### CICD-GHA-002 · MUST

No workflow deploys to production automatically. A production deployment job requires a manual human approval step.

- **Concepts:** C234
- **Sources:** D06§8; decision-log D-14
- **Origin:** source
- **Status:** approved
- **Verification:** Parse workflow YAML for production deploy jobs and approval gating.
- **Enforceability:** E-DET
- **Checks:** CHK-NO-PROD-AUTODEPLOY
- **Note:** Mechanism example (origin new; approved by Karina Vargas Rios on 2026-11-17, D-33): a GitHub environment with required reviewers.

### CICD-GHA-003 · MUST

Pin every third-party action to a full commit SHA.

- **Concepts:** —
- **Sources:** decision-log D-14
- **Origin:** decision
- **Status:** approved
- **Verification:** Regex over uses: lines.
- **Enforceability:** E-DET
- **Checks:** CHK-GHA-PINNED-ACTIONS

### CICD-GHA-004 · MUST

Provide secrets through GitHub encrypted secrets or environments, scoped to the jobs that need them (logging: SEC-LOG-001). Declare least-privilege `permissions` for the workflow token in every workflow.

- **Concepts:** C125
- **Sources:** D03§3; D06§6; D08§3A03; D11§5; D12§3B; decision-log D-14 (secret scoping)
- **Origin:** new
- **Status:** approved
- **Verification:** Workflow review.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** Least-privilege token permissions are new in W2 (derived from SEC-AUTHZ-003). Approved by Karina Vargas Rios on 2026-11-17 (D-33, W2 approval pack).

### CICD-GHA-005 · SHOULD

Use the free default toolchain (D-15 revised). Existing equivalent tooling satisfies this rule (D-28):

- Gitleaks for secrets (organization accounts need a free licence key for gitleaks-action);
- Semgrep CE for SAST (rules licensed for internal, non-SaaS use);
- Dependabot plus the stack's native audit for dependencies;
- CodeQL optionally, on public repositories only.

- **Concepts:** C017, C142
- **Sources:** D03§1.11; D05§6; D06§2.9; D06§8; D08§8; D10§4; D03§7; D06§6; D09§5; decision-log D-15 (revised); decision-log D-28; outdated-content.md §6.2
- **Origin:** decision
- **Status:** approved
- **Verification:** Workflow inventory vs. tooling catalog (K111).
- **Enforceability:** E-STRUCT
- **Checks:** —

### CICD-GHA-006 · MUST

Protect the default branch: merging requires the CICD-GHA-001 checks to pass as required status checks.

- **Concepts:** C230
- **Sources:** D05§6; D06§8; D10§4; decision-log D-14 (required checks); D11 §4
- **Origin:** decision
- **Status:** approved
- **Verification:** Repository branch-protection settings.
- **Enforceability:** E-DET
- **Checks:** —

### CICD-GHA-007 · MUST

CI workflows run the same checks as the project's local check scripts, with clear output and meaningful exit codes.

- **Concepts:** C232
- **Sources:** D05§6; decision-log D-14
- **Origin:** source
- **Status:** approved
- **Verification:** Compare workflow steps with local script.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-CI-LOCAL-PARITY

### CICD-GHA-008 · MUST

Quality gates block a merge when any of these is true:

- a new lint, format or type violation compared with the default branch;
- a new SAST finding at blocking severity;
- a suppression added without a waiver;
- a new critical dependency vulnerability;
- an exposed secret;
- a failing critical test;
- a failing build.

Existing violations are baselined, not hidden (GOV-PRIN-010).

- **Concepts:** C230, C233
- **Sources:** D05§6; D06§8; D10§4; D05§13; D10§3; decision-log D-15 (revised)
- **Origin:** decision
- **Status:** approved
- **Verification:** Workflow inspection; gate run results.
- **Enforceability:** E-DET
- **Checks:** CHK-LINT-FORMAT-TYPES, CHK-SAST-NEW, CHK-SUPPRESSION-WAIVER, CHK-DEPS-VULN, CHK-SECRETS-TREE, CHK-TESTS-CRITICAL, CHK-BUILD

## Harness gate

The reusable workflow `.github/workflows/harness-gate.yml` of the harness repository runs the harness checks and the tests of a project, and gives the verdict of GOV-DOD-010 on that run (D-NEXT). It adds no rule. **It is report-only:** the job `verdict` is red when a change is stopped, and that blocks a merge only when the project makes it a required check, which K100 and the owner decide. Connecting a project needs its own approval ("Connect" in K080).

### How a project calls it

```yaml
name: Harness
on:
  pull_request:
    branches: [main]
    types: [opened, synchronize, reopened, edited] # edited: the title or text names the task
  push:
    branches: [main] # gives the status of the project
permissions:
  contents: read
jobs:
  harness:
    uses: karvaroz/GLOBAL_ENGINEERING_HARNESS/.github/workflows/harness-gate.yml@<full commit hash>
```

- The hash pins the workflow and all its tools. A branch or tag instead of a hash stops every job.
- Only pull requests to the default branch are judged; others stop every job. The result belongs to the commit, so a pull request with the same commit to another branch would otherwise count for the default branch too.
- Hand over no secret: write no `secrets:` line.
- The pull request names its task, in the title or in a line of its text that starts with `Task:`. Without that, the change is stopped.
- Commands of the check plan (K120) run on a fresh machine, in their order, so the first one installs the packages from the lockfile.

### Jobs

| Job | Does | May |
|---|---|---|
| `records` | Gitleaks, `npm audit` and `composer audit` on the lockfiles, the lockfile check, Semgrep, and the checks of `check_project.py` and `check_supabase.py`. Runs no code of the project | Read the repository |
| `project-checks` | `run_checks.py`: the commands of the approved check plan | Read the repository; no secret |
| `verdict` | `rule_verdict.py` on what both handed over. Always runs. A job that failed, was cancelled or was skipped counts as missing, and the change is stopped | Read the repository |

Each job gives the hash of its folder as an output, and `verdict` compares it. Code of the project can replace a folder of the run, but not the output of another job. The folders are kept for 90 days.

### Marked rules that no check in the workflow shows

A marked rule (K010 to K119, "marked") whose proof includes a check stays NOT_RUN for that part, unless a reviewer who is not the author confirms PROOF_NOT_AVAILABLE for it, with a reason and a file and line or a captured result. That lets a change be merged while the area is REPORTING, and is never counted as passed. The other parts of the proof, a test or a review, are still needed.

| Rule | Why | How the part is answered |
|---|---|---|
| SEC-BASE-003 (CHK-CORS-POLICY, CHK-SEC-HEADERS) | Needs the running application | A named test in the check plan; PROOF_NOT_AVAILABLE for the check |
| CQ-QUAL-003 (CHK-DUPLICATION, CHK-COMPLEXITY) | Not built; uses the project's own tool | PROOF_NOT_AVAILABLE for the check. Due before a report is accepted, so it stops no merge |
| SEC-BASE-002, SEC-AUTHN-001, SEC-AUTHZ-006, SEC-ENV-002, SEC-CRYPTO-001, SEC-SUPPLY-003, DB-ENG-002 | No check exists for the part "automatic check" | PROOF_NOT_AVAILABLE for the check |
| PLAN-007, SEC-BASE-011, AI-LLMSEC-011 | No check exists for the part "validated record" | PROOF_NOT_AVAILABLE for the record |

UX-A11Y-001 is not in the list: its proof is a test and a review, and CHK-A11Y-AUTO runs as an entry of the check plan.

### Limits

- Until the gateway works, a pull request can change the call, its pin and the plan. These files are listed and need a reviewer's answer, but nothing prevents the change (ADR-005). Code of the project can fake every outcome of `project-checks`.
- Only commits are read, not the history: a secret that was added and removed again in one pull request is not found.
- Gitleaks leaves out some files by its own rules, and a PASSED says nothing about them: lockfiles and files such as `go.mod` and `gradlew`, `node_modules/`, some library folders and files such as `jquery*.js`, fonts, images, office and PDF files, `*.bin` and `*.exe`, and any file whose content looks like a binary, an archive or UTF-16. The project cannot add to this list. Submodules and the content of files kept with Git LFS are not read.
- Semgrep reads only languages for which its pinned rules have a security rule of severity ERROR. Other files, for example shell, HTML and `.erb` files and a `Dockerfile.prod`, are not read; the stored output names them, and a change with only such files has no result for CHK-SAST-NEW. Of a `.vue` file only the scripts are read, each on its own; when they cannot be told apart with certainty, for example with `<script src="..." />`, the check is INCONCLUSIVE.
- Every lockfile of npm and Composer is looked up, also a second one beside the first. Other lockfiles, and manifests such as `requirements.txt`, are INCONCLUSIVE for known vulnerabilities; the list of such manifests is made by hand and not complete. An address in npm's lockfile is compared with the name and version only when it has the form that the registry uses. Copied packages in `node_modules/`, and in `vendor/` without a lockfile, are only named in the stored output. Names and versions of the locked packages go to registry.npmjs.org and packagist.org.
- Each run compares with the newest commit of the default branch at its start, and stops a branch that does not have it. A green result says nothing about commits that came to the default branch later. Whether a branch has to be up to date before a merge is a setting of the project on GitHub.
- The status of the project ends after 7 days without a push to the main branch (K100).
- It runs on machines of GitHub with Linux only. Each run takes minutes of the owner of the project.
