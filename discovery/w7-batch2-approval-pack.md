# W7 Batch 2 (technical debt, supply chain, dependency updates) Approval Pack

**Prepared:** 2026-11-17 · **Applies to:** working tree on top of commit `8af177e` · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17 (decision-log D-41)

Rule text is copied verbatim from `kb/` by script. Same format as the earlier packs: new content first, then rules from your decisions, then rules from your source prompts.

## Summary

| Part | What | Count | Effort |
|---|---|---|---|
| A | **New content** — not in your source prompts | 10 | Read each |
| B | **Decision rules** | 0 | Check each matches your decision |
| C | **Source rules** | 0 | Skim; bulk approve |
| | **Total** | **10** | 5 MUST, 5 SHOULD, 0 MAY |

| K-ID | Document | Rules |
|---|---|---|
| K031 | [Code Quality and Maintainability](../kb/03-standards/code-quality-and-maintainability.md) | 4 |
| K037 | [Supply-Chain Security](../kb/03-standards/security/supply-chain-security.md) | 5 |
| K026 | [Release, Deployment and Rollback](../kb/02-lifecycle/release-deployment-and-rollback.md) | 1 |

These rules fill three gaps you chose to close in W7: **GAP-DEBT**, **GAP-SUPPLY** and **GAP-DEPS**. All 10 rules are `origin: new`; none comes from your prompts. They are added to approved documents (K031, K037, K026) as new draft rules; no existing rule text changes.

## Choices worth your attention

| # | Choice | Where |
|---|---|---|
| 1 | Debt has a fixed set of fields, including **impact** ("what it slows down or puts at risk") and an owner | CQ-DEBT-001 |
| 2 | Recording debt **never** substitutes for a waiver when a MUST rule is broken | CQ-DEBT-002 |
| 3 | Pinning is **MUST**: lockfiles installed without updating in CI; actions and base images pinned to SHA or digest | SEC-SUPPLY-005 |
| 4 | The new-dependency justification lists alternatives, licence, maintenance status and known vulnerabilities, and code review checks it | SEC-SUPPLY-006 |
| 5 | SBOM, provenance and signing are **SHOULD**, because they depend on tooling many projects don't have yet | SEC-SUPPLY-007, -008 |
| 6 | Update policy is **MUST**, but the deadlines and cadence are the project's numbers; the KB sets none | SEC-SUPPLY-009 |
| 7 | Semantic versioning is the default (SHOULD) | REL-DEPLOY-007 |

## Also changed

- K037's "Known gap" section now says the gap content was added in W7, with the rule numbers.
- K100: CHK-LOCKFILE points to SEC-SUPPLY-005; CHK-NEW-DEP-JUSTIFIED also cites SEC-SUPPLY-006.
- Gap register: GAP-DEBT, GAP-SUPPLY and GAP-DEPS move to closed (pending this approval). Now 18 closed, 7 partly open, 4 open.


## How approvals are applied

Approved rules get `Status: approved` in `kb/`; origin-new rules also name the approver in their Note. The approval is logged as D-41. Or reply in chat, e.g. "approve everything".

---
## Part A — New content

### K031 — [Code Quality and Maintainability](../kb/03-standards/code-quality-and-maintainability.md)

#### CQ-DEBT-001 · MUST

> Record each known piece of technical debt in the debt register (DOC-ENG-003) with: a description and location; a category (code, design or architecture, dependency or end-of-life, test, documentation, infrastructure); whether it was taken on deliberately or arose unnoticed; its impact, meaning what it slows down or puts at risk; the estimated effort to remove it (GOV-VOC-004); and an owner.

- **Based on:** D05§4; missing-coverage.md GAP-DEBT
- **Note:** GAP-DEBT (W7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### CQ-DEBT-002 · MUST

> When debt is taken on deliberately, record it when the shortcut is made, with the reason and the condition for paying it back. Recording debt never covers a breach of a MUST rule: that needs a waiver (K015).

- **Based on:** missing-coverage.md GAP-DEBT
- **Note:** GAP-DEBT (W7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### CQ-DEBT-003 · SHOULD

> Prioritize debt by its impact (the cost of keeping it) against the effort to remove it. Debt that creates a security, data or reliability risk is also recorded as a finding with a severity (K090), so it is ranked with other risks.

- **Based on:** missing-coverage.md GAP-DEBT
- **Note:** GAP-DEBT (W7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### CQ-DEBT-004 · SHOULD

> Review the debt register on a cadence the project records (for example at each milestone), and plan capacity for paying debt back alongside new work (PLAN-008).

- **Based on:** missing-coverage.md GAP-DEBT
- **Note:** GAP-DEBT (W7). The cadence is set by the project.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K037 — [Supply-Chain Security](../kb/03-standards/security/supply-chain-security.md)

#### SEC-SUPPLY-005 · MUST

> Pin what the build uses. Commit a lockfile for every package manager in use, and install from it without updating it in CI. Pin CI actions, reusable workflows and container base images to an immutable reference (a commit SHA or an image digest).

- **Based on:** D08 A03; missing-coverage.md GAP-SUPPLY
- **Note:** CICD-GHA-003 is the GitHub Actions implementation of the second sentence.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### SEC-SUPPLY-006 · MUST

> The justification that GOV-PRIN-005 requires for a new dependency records: why it is needed and the alternatives considered (including writing it in-house or using an existing dependency, GOV-PRIN-008); its licence (SEC-SUPPLY-004); its maintenance status (recent releases, number of maintainers); and its known vulnerabilities (SEC-SUPPLY-002). Code review checks the record (CQ-REVIEW-003).

- **Based on:** D06§12; missing-coverage.md GAP-SUPPLY
- **Note:** GAP-SUPPLY (W7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### SEC-SUPPLY-007 · SHOULD

> Produce a software bill of materials (SBOM) for each release artifact, in a standard machine-readable format (for example CycloneDX or SPDX), and keep it with the release record (REL-DEPLOY-002).

- **Based on:** missing-coverage.md GAP-SUPPLY
- **Note:** GAP-SUPPLY (W7). Format names are examples, not requirements (GOV-PROF-004).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### SEC-SUPPLY-008 · SHOULD

> Build release artifacts in CI from version control, not on a developer machine. Record their provenance (source commit, build workflow and run), and publish checksums or signatures that the deployment verifies before installing.

- **Based on:** D08 A08; missing-coverage.md GAP-SUPPLY
- **Note:** GAP-SUPPLY (W7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### SEC-SUPPLY-009 · MUST

> Keep a dependency update policy and follow it: apply security updates for vulnerable dependencies within deadlines the project sets per severity; apply routine updates on a recorded cadence; make each major-version upgrade its own task with tests; and record runtimes, frameworks and libraries that are at or near end of life in the debt register (CQ-DEBT-001) with a plan to replace them.

- **Based on:** D06§6; D10§14; missing-coverage.md GAP-DEPS
- **Note:** GAP-DEPS (W7). The deadlines and cadence are set by the project.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K026 — [Release, Deployment and Rollback](../kb/02-lifecycle/release-deployment-and-rollback.md)

#### REL-DEPLOY-007 · SHOULD

> Version releases with a documented scheme. By default use semantic versioning, so that a version number shows whether a release breaks compatibility for its consumers.

- **Based on:** D10§14; missing-coverage.md GAP-DEPS
- **Note:** GAP-DEPS (W7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---
## Part B — Rules derived from your decisions

---
## Part C — Rules restated from the source prompts

**Bulk decision:** ☐ Approve all Part C rules except: ______________________

---
## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| Parts A–C decided | ☑ |
