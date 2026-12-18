# UX design gates: scored evaluation, visual regression, machine-readable tokens, Approval Pack

**Prepared:** 2026-12-18 · **Applies to:** branch `ux-design-workflow-d72` (D-72 applied, not yet merged) · **Decision ID if approved:** D-73 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-18 as D-73 ("Approve D-73 as proposed")

The owner asked (2026-12-18) to add to the harness an expansion proposal pasted from another
assistant: "add more skills. Add an independent evaluator, deterministic QA gates, plugin
packaging, and a machine-readable design system layer". This pack keeps what fits the KB, rejects
what conflicts with it, and checks every named tool.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

**How this was checked (2026-12-18):** a separate research session read the npm and PyPI
registries, the GitHub READMEs and the official docs of each tool (no installs). Sources are listed
in §F. Read in this session: K043, K079 (D-72 version), K100 row CHK-A11Y-AUTO, K111 rows for
axe-core, Pa11y and Lighthouse, GAP-UXSPEC.

## F. Verified facts

| # | Fact | Source |
|---|---|---|
| F1 | Playwright Test has built-in visual comparison: `expect(page).toHaveScreenshot()`. The first run writes the baseline; `--update-snapshots` regenerates it; `maxDiffPixels`, `maxDiffPixelRatio` and per-pixel `threshold` (default 0.2) set tolerance; animations are disabled by default; `mask` hides dynamic areas. Baselines differ by OS, so they must be produced in the environment that compares them. `@playwright/test` 1.66.1, Apache-2.0 | playwright.dev/docs/test-snapshots; playwright.dev/docs/api/class-pageassertions; npm |
| F2 | DESIGN.md (Google Labs) is a format "at version `alpha`": YAML tokens (colors, typography, rounded, spacing, motion, components; `{path}` references) plus prose. CLI `@google/design.md` 0.5.0 (2026-12-10): `lint` (11 rules, including broken references and a 4.5:1 contrast check; exit 1 on errors), `diff` (exit 1 on regressions), `export` (tailwind, dtcg). Apache-2.0 per GitHub (npm licence field empty) | github.com/google-labs-code/design.md; npm |
| F3 | Impeccable (`impeccable`, Apache-2.0): `npx impeccable detect <path or url>` runs 63 deterministic rules, no model and no API key; reads a local DESIGN.md to flag fonts, colours, radii and type sizes outside it; outputs JSON or SARIF; exit 0 clean, 2 findings, 1 error. Latest tag 4.13.16. The detect engine downloads once into `~/.impeccable/bin/`; the separate skill fetches from impeccable.style and has opt-out telemetry | github.com/pbakaus/impeccable; impeccable.style/docs/detector |
| F4 | Lighthouse CI `@lhci/cli` 0.18.0, Apache-2.0, asserts category scores (e.g. `"categories:accessibility": ["error", {"minScore": 0.9}]`). Upload target `temporary-public-storage` makes reports public to anyone with the link; `filesystem` stays local | github.com/GoogleChrome/lighthouse-ci docs/configuration.md |
| F5 | `mcp-accessibility-scanner` 6.1.3 (MIT): axe-core plus Playwright as MCP tools (`scan_page`, `audit_keyboard`, `audit_site`…); local; telemetry off by default; very active | github.com/JustasMonkev/mcp-accessibility-scanner; npm |
| F6 | `axe-devtools-mcp` is **not from Deque**: single maintainer, no source repository on npm, two releases on one day (2026-07-01). Deque's own axe MCP Server is proprietary, needs an Axe account and API key, free plan since 2026-11-16; whether page data reaches Deque is unverified | npm; deque.com blog; hub.docker.com/r/dequesystems/axe-mcp-server |
| F7 | Chromatic MCP is "Beta", hosted, needs a Chromatic account; data on Chromatic's servers; free tier 5,000 snapshots/month, then $179/$399 per month | chromatic.com/docs/mcp; chromatic.com/pricing |
| F8 | `frontend-design-loop-mcp` 1.0.0 (MIT): one PyPI release (2026-03-09), 2 stars, one author; the result fields claimed in the proposal are in that release's README but not in current main | PyPI; GitHub |
| F9 | Argus is `argusqa-os` 10.0.0 (MIT), not the npm `argus-mcp`; needs Chrome on a debug port; optional paid cloud | github.com/ironclawdevs27/Argus |
| F10 | `watchr-mcp` 0.40.0 is on PyPI (MIT), no source repository listed, telemetry policy not found; iOS needs macOS | PyPI |
| F11 | No skill named `design-md-drift-check` was found; `@google/design.md diff` and `impeccable detect` cover drift | searches 2026-12-18 |

## What the KB already covers (no change)

| Proposal item | Already covered by |
|---|---|
| "The implementation agent never declares done" | GOV-AUTH-011, AI-VERIFY-001, CQ-REVIEW-007; K079 Roles section (D-72) |
| Accessibility gate with axe-core | UX-A11Y-001/002, CHK-A11Y-AUTO (report-only, permanently: covers 17 of 55 criteria partially) |
| Bounded fix-and-retry loop | AI-ORCH-006, AI-LLMSEC-009 |
| `handoff.md` between stages | AI-ORCH-001 assignment records and AI-CONDUCT-003 T3 reports |

## Not adopted

| Item | Why |
|---|---|
| Two Claude Code plugins (`core`, `gates`) | D-72 chose to keep the design workflow in the KB, and AI-INSTR-001 generates only AGENTS.md and CLAUDE.md. Reopen only by a new decision |
| "Originality / AI slop" as a hard gate | A style judgment is not a defect (GOV-PRIN-018). Kept as an advisory criterion and an advisory tool (P3) |
| Install lines with `@latest` or unpinned packages | AI-LLMSEC-005; every tool below is pinned when used |
| `axe-devtools-mcp`, `frontend-design-loop-mcp`, `watchr-mcp` as recommended tools | F6, F8, F10: no source repository or single-release projects. Listed as "Rejected" or "Candidate" in K111 so the reason is on record |
| A visual-regression hook on file writes | F1 does the same deterministically in the project's own test suite, with no new dependency beyond Playwright Test |

## P1. K043: 2.0.0 → 3.0.0 (MAJOR: new MUST)

### UX-UI-013 · MUST *(proposed, Origin: new)*

The verifier of a UI change (AI-VERIFY-001) scores it against the project's design criteria: each
criterion has a written scale and a pass threshold, and each score cites rendered evidence
(UX-UI-011). A criterion below its threshold fails the round, and the task goes back to
implementation within the retry limit (AI-ORCH-006). Criteria that express taste rather than user
impact are advisory and never fail a round (GOV-PRIN-018).

- **Verification:** the verification record lists each criterion, its score, threshold and evidence, and the round outcome.
- **Enforceability:** E-JUDG · **Checks:** —

### UX-DS-003 · SHOULD *(proposed, Origin: new)*

Keep the design system's token values in one machine-readable source that both people and agents
read: the project's existing token source where it has one (GOV-SSOT-002), otherwise a DESIGN.md
in the Google Labs format. UI code resolves colours, type, spacing, radii and motion from it; a
value that is missing is added to the source first, not hard-coded. Validate the source with a
linter where one exists.

- **Verification:** the token source exists and lints; review finds no hard-coded values where a token exists.
- **Enforceability:** E-TOOL · **Checks:** CHK-DESIGN-TOKENS (P4)
- **Note:** SHOULD because the DESIGN.md format is still `alpha` (F2). Narrows GAP-UXSPEC's "design-token specification" item.

## P2. K079: 1.1.0 → 1.2.0 (MINOR: new sections)

1. Discovery reads the token source (UX-DS-003) and the design criteria if they exist.
2. New INFO section **"Design criteria (default rubric)"**, used when a project has none; each 1–5, pass at 3 unless the project sets otherwise:
   visual hierarchy; typography and readability; spacing from the scale; colour and token use;
   component consistency; information density for the task; states complete (loading, empty, error,
   success); responsive at each supported size; accessibility (failures cite WCAG criteria and
   always fail the round, UX-A11Y-002). **Advisory, never failing:** distinctiveness, and generic
   generated-design patterns (gradient text, nested cards, decoration without purpose) found by a
   detector such as Impeccable (K111).
3. Roles section: the verifier applies UX-UI-013 and returns a per-criterion table and a round
   outcome; the visual-regression and token checks (P4) are attached as evidence.
4. Governing-rules table and skill block gain UX-UI-013 and UX-DS-003.

## P3. K111: 1.4.0 → 1.5.0 (MINOR: rows)

New group **"Design quality gates (D-73)"**:

| Need | Rule | Tool | Status | Licence and cost | Note |
|---|---|---|---|---|---|
| Visual regression | UX-UI-009 | Playwright Test `toHaveScreenshot()` | Researched | Apache-2.0, free | Default. Baselines per OS (F1) |
| Token lint and drift | UX-DS-003 | `@google/design.md` CLI (`lint`, `diff`) | Researched | Apache-2.0 (GitHub), free | Format `alpha`; pin the version |
| Generic-pattern detector | UX-UI-013 (advisory) | Impeccable `detect` | Researched | Apache-2.0, free | Advisory only; downloads its engine once; use `detect`, not the telemetry-enabled skill |
| Accessibility score assertion | UX-A11Y-001 | Lighthouse CI `@lhci/cli` | Researched | Apache-2.0, free | `filesystem` upload only, never `temporary-public-storage` (F4) |
| Accessibility via MCP | UX-A11Y-001 | `mcp-accessibility-scanner` | Candidate | MIT, free | Same partial coverage as CHK-A11Y-AUTO |
| Hosted visual and a11y review | UX-UI-009 | Chromatic MCP | Candidate (only for projects already on Chromatic) | Paid SaaS, free tier (F7) | Data leaves the machine |
| Responsive and hover QA | UX-UI-003 | Argus (`argusqa-os`) | Candidate | MIT; optional paid cloud | Single maintainer |
| Mobile device QA | UX-UI-003 | `watchr-mcp` | Candidate (mobile apps only) | MIT | No source repository (F10) |
| — | — | `axe-devtools-mcp` | Rejected | MIT | Not Deque despite its name; no source repository (F6) |
| — | — | `frontend-design-loop-mcp` | Rejected | MIT | One release; API drift (F8) |

## P4. K100: 2.4.0 → 2.5.0 (MINOR: checks added), both report-only

| Check | Rule | Mode | What it runs |
|---|---|---|---|
| CHK-UI-VISUAL-REGRESSION | UX-UI-009 | Report-only | The project's Playwright visual tests (`toHaveScreenshot`) where they exist; a diff is a review item, not an automatic failure, until the project marks its baselines stable |
| CHK-DESIGN-TOKENS | UX-DS-003 | Report-only | `design.md lint` on DESIGN.md where it exists (exit 1 = finding) |

No checker code is written in this pack; the rows describe project checks the K082 verifier runs.

## Decisions for you

- **D1:** approve P1–P4 (or name the parts to drop).
- **U1:** UX-UI-013 as MUST (proposed) or SHOULD.
- **U2:** the default rubric scale: 1–5 with pass at 3 (proposed), or 1–10 with thresholds per criterion as in the pasted proposal.
