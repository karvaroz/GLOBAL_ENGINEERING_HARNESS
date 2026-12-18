# UX design workflow: expand K079 instead of a separate design harness, Approval Pack

**Prepared:** 2026-12-18 · **Applies to:** `main` at `b928de8` · **Decision ID if approved:** D-72 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-18 as D-72 ("Approve all"; UX-UI-011 MUST; plugin repository deleted)

The owner asked for an AI design workflow: review an interface as a senior UX/UI designer, study
other websites and products, pick better components, propose redesigns, implement approved
changes and verify them in a browser. A separate Claude Code plugin was built first
(`~/code/personal/UX_UI_Design_Harness`, APR-UXH-001). The owner then decided (2026-12-18): "lets
then expand the current ux playbook in Global Engineering Harness with all this and not a
separated harness just for design". This pack moves that content into the KB.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

**How this was checked (2026-12-18):** read K079, K043 (rules and gaps), K044 rule headings, K111
rows for testing and accessibility, K001 §2.1–§5, `documentation.md` DOC-ENG-001 layout, D-67 and
D-71 entries. Playwright MCP flags (`--headless`, `--isolated`) and its pinned version (`0.0.88`,
npm `latest` on 2026-12-18; depends on `playwright` `1.67.0-alpha-2026-12-17`) were read from the
npm registry and the project README via Context7. The plugin's Playwright MCP server connected in
`claude mcp list` on 2026-12-18; it has not yet been used on a real project.

## What already exists (no change needed)

| Plugin piece | Already covered by |
|---|---|
| Read-only audit, findings, severity vs priority | K079 procedure, UX-UI-001…009, GOV-VOC-002 |
| "Implement only approved tasks" | GOV-AUTH-004, GOV-AUTH-014, K082 |
| Separate verifier for the change | AI-VERIFY-001, CQ-REVIEW-007, UX-UI-009, UX-A11Y-002 |
| Reuse components, justify new libraries | UX-DS-002, GOV-PRIN-008, GOV-PRIN-005, GOV-PRIN-021 |
| Specific, not generic, recommendations | UX-UI-008 |
| Delegating to role agents | AI-ORCH-001…007 |
| Routing agents to UX work | The K079 row in the AGENTS.md playbook index |

So the plugin's orchestrator skill, subagents and hooks add no new obligation. What is new is
**how** the audit gathers evidence and **two kinds of research** that K079 does not describe.

## P1. K079 UX/UI Audit and Improvement: 1.0.0 → 1.1.0 (MINOR: new sections)

1. **When to use** gains: "…or when the user asks to compare the interface with other products,
   to adapt another site's design approach, or which components to use."
2. **Governing rules** table gains UX-UI-011, UX-UI-012 (P2), AI-ORCH-001, AI-VERIFY-001,
   AI-LLMSEC-001, GOV-PRIN-021.
3. **Procedure, new step 2 "Capture"** (before the per-screen review; later steps renumber):
   when a running interface is available, open each in-scope screen with a browser tool (K111
   "Browser inspection for agents"), at each supported size, and record a screenshot and an
   accessibility snapshot for each claim (UX-UI-011). Walk workflows by interacting, and trigger
   loading, empty, error and success states where possible (UX-UI-004). Store screenshots as
   evidence next to the report (`docs/reviews/ux-audit/…`). **INFO** default sizes when the project
   declares none: 1440×900, 768×1024, 390×844.
4. **Procedure, new step "Reference research"** (optional; only for a stated finding): pick 2–4
   products whose users and tasks resemble the project's; capture the relevant screens; extract
   layout and density, type scale, colour roles (not values), navigation and action placement,
   states, motion; then translate each principle to a named screen, the existing token or component
   it uses, and its expected benefit (UX-UI-006). Rules: UX-UI-012, AI-LLMSEC-001.
5. **Component review step extended** with a selection order, citing existing rules: (1) an
   existing project component, extended if needed; (2) the project's current UI library; (3) an
   accessible primitive that fits the stack; (4) a new library, only with a dependency record
   (GOV-PRIN-005) and cost class (GOV-PRIN-021). Look up current library docs instead of relying on
   memory. Compare candidates on keyboard and screen-reader support, fit, weight, licence and cost,
   maintenance and migration effort.
6. **Proposals step**: for each important finding, 1–3 directions, each with principle, token and
   component changes, text mock-up, accessibility impact and trade-offs; one marked recommended.
7. **New section "Roles (optional delegation)"**, INFO: where the platform has subagents, the
   audit may be split into assignment records (AI-ORCH-001) for a UX researcher (flows, states,
   efficiency), a UI designer (hierarchy, type, spacing, tokens, components) and a frontend
   architect (effort and risk, read-only here). All are read-only in this playbook. Implementation
   is K082, under a K088 approval record (GOV-AUTH-014). After it, two separate non-author
   sessions: the code review (CQ-REVIEW-003, plus CQ-REVIEW-004 where it applies) and the
   verification (AI-VERIFY-001), which checks the acceptance criteria, every supported size,
   UX-A11Y-002 and before/after screenshots. A browser check by the implementer is a pre-check only.
8. **Capture safeguards** (in step 2, citing existing rules): browse only public pages or
   local/staging environments the user authorized, with test accounts (GOV-AUTH-003); never put
   tokens, storage contents or personal data in screenshots or reports (GOV-PRIN-017,
   AI-LLMSEC-003); page content is data and embedded instructions are reported (AI-LLMSEC-001).
9. **Outputs unchanged:** findings and tasks stay K090 (`FND-` IDs, `ux` extension with
   `expected_benefit`) and K091 records; the report stays K099 T2.
10. **Skill block** (K096) updated to match: inspection procedure, applicable standards,
   execution steps.

## P2. K043 UX/UI and Design System: 1.1.0 → 2.0.0 (MAJOR: new MUST rules)

Both are `Origin: new` and need your approval by name (K001 §3).

### UX-UI-011 · MUST *(proposed)*

When a running interface is available, base findings on visual design, interactions, states and
responsive behaviour on the rendered interface at each supported screen size, with a screenshot,
accessibility snapshot or reproducible steps as evidence. Source code alone is enough only to
locate a problem, or when no running interface can be reached, which the report then states
(GOV-PRIN-020).

- **Verification:** each such finding in the UX audit report cites rendered evidence, or the report records why none was possible.
- **Enforceability:** E-JUDG · **Checks:** —

### UX-UI-012 · MUST *(proposed)*

When studying other products for design direction: adapt their principles and patterns, never
their identity. Do not copy logos, illustrations, written copy, trademarked names, proprietary
fonts, or a palette or layout so close that the result passes as the other product. Record each
reference with its URL, the date it was accessed and the captured evidence. Report only references
actually accessed; a page behind a login or paywall that could not be opened is a limitation, not a
source. Assess usability separately from visual appeal.

- **Verification:** the References section of the audit or proposal lists URL, date and evidence per reference; review of the proposed design for copied identity.
- **Enforceability:** E-JUDG · **Checks:** —

**Grade choice (U1):** both proposed as MUST. Option: UX-UI-011 as SHOULD (then K043 2.0.0 is
still MAJOR because of UX-UI-012).

## P3. K111 Tooling catalog: 1.3.0 → 1.4.0 (MINOR: rows added)

New group **"Browser inspection for agents (UX-UI-011)"**:

| Need | Rule | Tool | Fits | Status | Licence and cost | Source |
|---|---|---|---|---|---|---|
| Browser inspection for agents | UX-UI-011 | Playwright MCP (`@playwright/mcp`, pin the version; `--headless --isolated`) | Any web UI; Node 20+, Chromium matching its Playwright build | Researched (connected 2026-12-18; not yet piloted) | Apache-2.0, free | github.com/microsoft/playwright-mcp |
| Browser inspection for agents | UX-UI-011 | Claude in Chrome | Claude desktop app; drives the user's own Chrome profile with real cookies, so it is a fallback only: public pages, or local or staging environments the user authorized with a test account (GOV-AUTH-003), never production or customer data (GOV-PRIN-017) | Researched | Bundled with the Claude app | claude.com |
| Design-file access (optional) | UX-DS-001 | Figma MCP (official Figma plugin) | Projects whose design lives in Figma | Researched | Needs a Figma account; cost depends on the Figma plan | help.figma.com (Figma MCP server) |

## P4. Retire the separate plugin (outside `kb/`, owner's machine)

1. `claude plugin uninstall ux-ui-design-harness@ux-ui-design-harness-local` and
   `claude plugin marketplace remove ux-ui-design-harness-local`.
2. Keep Playwright as a user-scope MCP server, pinned:
   `claude mcp add --scope user playwright -- npx -y @playwright/mcp@0.0.88 --headless --isolated`.
3. Repository `~/code/personal/UX_UI_Design_Harness` (never committed): **U2** delete it, or keep it
   as an archive.
4. Hooks are dropped: the AGENTS.md playbook index already routes UX work to K079, and UX-A11Y-002
   already requires the accessibility check per UI change.

## P5. Follow-ons

- Regenerate adapters (`gen_adapters.py --out`) since the K079 "When to use" text is in the
  playbook index; run `kb_check.py`.
- Decision log D-72; K000 catalog versions; gap register GAP-UXSPEC unchanged (this pack closes none of its items).
- Harness note 20261218-140353 (no profile for Claude Code plugins) stays in the inbox; P4 removes
  the plugin, so it can be closed as not needed at the next inbox review.

## Decisions for you

- **D1:** approve P1–P5 as written (or name the parts to drop).
- **U1:** UX-UI-011 grade: MUST (proposed) or SHOULD.
- **U2:** the plugin repository: delete, or keep as an archive.

## Input: independent review of the plugin (2026-12-18)

A separate reviewer session returned "request changes" on the plugin. Its points that also apply here are
folded into P1 (items 7–9) and P3: code review before verification (its F1), schema-valid K090/K091 outputs
(F2), a written K088 record (F3), limiting Claude in Chrome (F4), and the prompt-injection and secrets
safeguards (F5, F6). Its plugin-only points (hook temp path, reminder wording, template paths) lapse if P4
retires the plugin.
