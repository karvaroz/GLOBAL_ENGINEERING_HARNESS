# UX Design Quality: Design Before Code, and a Verifier Who Can Say No (Approval Pack)

**Prepared:** 2026-12-24 · **Applies to:** `main` at 59dca53 (D-113) · **Input:** the owner's request of 2026-12-24 ("The interfaces I create with agents are ugly and don't give a good user experience") · **Decision ID if approved:** D-114, assigned at merge (GOV-TRC-007) · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** G1 to G5 approved on 2026-12-24 ("Approve all, today"), expires 2026-12-24 23:59 local

Nothing in `kb/`, `dist/` or the root `README.md` had changed when this pack was prepared; the approved edits were applied afterwards under D-114. The request for this pack is not an approval of its edits (GOV-AUTH-014). The exact edits are five patches in `discovery/ux-design-quality-edits/`; section 5 explains them and quotes the new rules.

## 1. Executive summary

**Why the interfaces come out ugly.** The harness already checks interfaces after they are built, but asks for almost nothing before. A request for "a new dashboard" goes straight to code: nobody has to study who uses it, look at a good comparable product, compare layouts, or show a picture first. The owner first sees the design when it is finished.

**The five changes, most useful first:**

1. **A picture before any code (G2).** For a new screen or redesign, the agent studies 2 to 4 comparable products, proposes 2 or 3 different layouts, renders them, and recommends one. The owner picks.
2. **New screens go through design (G1).** Today only new tables, permissions and similar trigger a design approval. A new or redesigned screen will too.
3. **The built screen is compared with the chosen picture (G3).** A mismatch is then a defect, not a matter of taste. The agent fixes its own screen first; a separate agent then scores it and can send it back.
4. **A scale that describes what bad looks like (G3).** Today only the top score is described, and "passes with minor issues" is enough for everything. Boxes inside boxes, competing headings and overcrowding get written descriptions, and three criteria need a higher score on new screens.
5. **Better starting points (G4).** 14 more researched patterns and a list of free templates per screen type, so an agent does not invent each layout.

G5 adds records and two report-only checks that show when these steps were skipped.

**What this does not promise.** No trial has run, so the effect is unproven. Published studies say AI judges are lenient and weak on aesthetics (section 4.3), so the owner's look at the rendered design remains the real quality gate.

| Group | Change | Depends on | Strength | Recommended |
|---|---|---|---|---|
| G1 | Design before code: routing, UX-UI-010, K083 interface path | none | MUST | Approve |
| G2 | Research, directions, mock-ups: UX-UI-015, K083, K079 | G1 | MUST | Approve |
| G3 | Build and verify against the design: UX-UI-013, UX-UI-016, rubric, K082 | G1, G2 | MUST | Approve |
| G4 | Pattern library: 14 entries, starting templates | none | Reference | Approve |
| G5 | Task fields and two report-only checks | G1, G2, G3 | Report-only checks | Approve; can wait |

If only some are wanted, G1 to G3 change how agents work; G4 improves their starting point; G5 can follow later.

## 2. What exists today

### 2.1 A UI request traced through the harness

| Stage | What happens today | Evidence (at 59dca53) |
|---|---|---|
| Adapter | Lists K079 as a playbook; contains no UX rule | `dist/adapters/AGENTS.md:44`; a search for `UX-UI` and `UX-DS` finds 0 lines |
| Routing | A new screen or dashboard matches none of the DESIGN_FIRST examples, so it goes STANDARD | `kb/05-playbooks/work-routing.md:102` |
| Context | The `ui` facet loads K043 and K044, not the pattern library K112 | `work-routing.md:136` |
| Design | One table cell in K083, after data and API. No users' work, research, alternatives, visual direction or mock-up | `kb/05-playbooks/system-design.md:113` |
| Specification | UX-UI-010 asks for journeys and states, as a SHOULD; a text mock-up is enough for a small change | `kb/03-standards/ux-ui-and-design-system.md:170` |
| Implementation | No UI instruction in the implementer's steps | `kb/05-playbooks/implementation-and-verification.md:115-122` |
| Verification | The verifier applies UX-UI-009, UX-A11Y-002 and the scored criteria UX-UI-013 | `implementation-and-verification.md:133` |
| Completion | No completion criterion of K082 mentions UI | `implementation-and-verification.md`, Completion criteria |
| Checks | Three UI checks in the catalog, all report-only, with no harness code | `kb/07-checks/check-catalog.md:126-128` |

### 2.2 The questions in the request

| Question | Answer | Basis |
|---|---|---|
| Does every user-facing feature get UX consideration? | Partly. Verification always; design only as a SHOULD | UX-UI-010, UX-UI-013 |
| Does the agent understand the user's workflow first? | No rule requires it. UX-UI-010 names the journey, not goals, decisions or information needs | UX-UI-010; K099 T9 |
| Is research on comparable products required? | No, nowhere. UX-UI-012 says how to record it, not when to do it | `ux-audit.md:134`; K083 and K082 do not mention it |
| Visual direction and specification before implementation? | Specification partly (SHOULD); visual direction no | `system-design.md:113` |
| One design system? | Yes | UX-DS-001 to UX-DS-003 |
| Visual acceptance criteria and rendered evaluation? | Yes, for the verifier | UX-UI-009, UX-UI-011, UX-UI-013 |
| An independent verifier who can reject? | Yes | AI-VERIFY-001, UX-UI-013, `ux-audit.md:158` |
| Can it detect overcrowding, weak hierarchy, too many cards, uneven spacing, poor density? | Weakly. Criteria exist for hierarchy, spacing and density, but only score 5 is described. Nested cards are advisory only. No criterion covers layout | `ux-audit.md:166-180` |
| Loaded by adapters, enforced by checks? | The playbook index only; no check looks at design records or rounds | as above |

### 2.3 The three leads in the request

| Lead | Status | Correction |
|---|---|---|
| K079 has reference research only as optional | CONFIRMED | `ux-audit.md:134` |
| K083 has no explicit research stage | CONFIRMED | `system-design.md:113` |
| K082 does not make design quality a release gate | PARTIALLY_CONFIRMED | The verifier's gate exists since D-73 and D-74. The implementer's steps, the approver's step and the completion criteria do not carry it |

### 2.4 What the owner's own projects show (observed)

Six repositories with interfaces were read, without changing them. They are not named here.

- Three have an interface specification. In all three, "hierarchy" and "density" appear 0 times and there are no alternative layouts to choose from.
- None of the six has visual-regression baselines, and no document in them cites the pattern library.
- One project has 10 audit or review reports with rubric scores from December 2026:

| Criterion | Scored | Below 3 | Exactly 3 | 4 or 5 |
|---|---|---|---|---|
| Visual hierarchy | 8 | 5 | 3 | 0 |
| Information density | 8 | 3 | 5 | 0 |
| Component consistency | 10 | 3 | 5 | 2 |
| Typography | 8 | 0 | 5 | 3 |
| Spacing | 7 | 0 | 2 | 5 |
| Colour | 7 | 0 | 4 | 3 |
| States | 9 | 3 | 2 | 4 |
| Responsive | 6 | 2 | 1 | 3 |
| Accessibility | 9 | 5 | 1 | 3 |

**Reading.** Hierarchy and density never scored above 3. Those are structural: they are decided by the layout, not by polish, and they were found after the screens were built. In the same reports, labels of 10 to 11 px passed with a 3, and at least two scores were given for something the row itself says was not rendered.

**Limits.** One project's scores, given by agents. Most of the specifications were written before the rules of D-72 to D-75, so they show the result of the old process, not disobedience to the new one.

### 2.5 Gaps, duplication and weak enforcement

| # | Type | Gap | Group |
|---|---|---|---|
| 1 | Gap | A new or redesigned screen does not trigger design | G1 |
| 2 | Gap | Users' goals, decisions and information needs are not asked for | G1 |
| 3 | Gap | No visual direction, and no reason per structural choice | G1 |
| 4 | Gap | Research is never required | G2 |
| 5 | Gap | No alternatives and no rendered design before code | G2 |
| 6 | Gap | The implementer is not told to look at the screen | G3 |
| 7 | Weak enforcement | The rubric describes only the top score; one threshold of 3 for everything | G3 |
| 8 | Weak enforcement | Scores for things nobody saw | G3 |
| 9 | Gap | The built screen is not compared with an approved design | G3 |
| 10 | Gap | Nothing in the pattern library on landing pages, and little on hierarchy, spacing, density, tables or record pages | G4 (not landing pages: section 8) |
| 11 | Weak enforcement | No record says that a task changes an interface, so skipped steps are invisible | G5 |
| 12 | Duplication to avoid | Independence, retry limits, evidence, tokens, rendered checks and licences already have rules | Cited, not repeated |

## 3. The recommended lifecycle

**Substantial interface work** means a new application, module, screen or flow; a major workflow change; a new or restructured dashboard; a significant redesign; or a request to make an interface look or work better that goes beyond named defects.

| Step | Existing application | New application or major feature | Small UI change |
|---|---|---|---|
| 1 | Discovery (K070) | Discovery (K070) | Discovery, targeted (K070) |
| 2 | UX audit of the screens in question (K079) | Requirements (K020, K021) | Task with a text mock-up |
| 3 | Research and findings (K079 step 5) | Users, their work and the journey (K083 step 6, part 1) | Approval |
| 4 | Directions, mock-ups and specification (K083 interface path) | Research (part 2) | Implementation: render, compare, fix (K082) |
| 5 | **Owner picks a direction and approves** | Directions with a visual direction and mock-ups (part 3), specification (part 4) | Independent verification at threshold 3 |
| 6 | Tasks (K077), implementation (K082) | **Owner picks a direction and approves** | Owner accepts |
| 7 | Independent UX verification; owner accepts | Planning (K077), implementation (K082) | |
| 8 | | Independent UX verification; owner accepts | |

A change to static text needs no rendering and no scored round, whether it runs as LIGHT or STANDARD. The accessibility check still applies.

**When one screen is all there is.** If no table, contract or permission changes, K083 runs only four of its steps, and a single task can be approved together with the design. This keeps a single new screen from needing the full design set.

**Where a tool is missing:**

| Missing | What happens |
|---|---|
| Browser, at design time | Text mock-ups, and the approval request says that nobody has seen the design rendered |
| Browser, at verification | The verifier asks the approver for captures. Without them the round is BLOCKED and the task is not VERIFIED |
| Web | K112 entries count as references; a shortage is recorded as a limitation |
| Subagents | Verification runs as a separate session (AI-ORCH-007) |
| Design system | The specification lists the token values; the first task creates the token source |

**Audits do not grow by default.** In an audit where the user did not ask for a better interface, including those run by K071 at any depth, research stays optional.

## 4. Research

All pages accessed 2026-12-24. 46 quotes behind the entries were checked again on 37 live pages, and all 46 were found. Full records, with when each pattern does not fit, are in `g4.patch`.

### 4.1 Products and design systems

| Reference | What was studied | What works, and why | Fits | Does not fit | Adapted as |
|---|---|---|---|---|---|
| [PatternFly cards](https://www.patternfly.org/components/card/design-guidelines), [USWDS card](https://designsystem.digital.gov/components/card/) | Card guidance | No cards for dense, repeated content or just to draw a border: a border then means "one object" | Dashboards, catalogues | Records users compare | `component-patterns/cards-for-single-objects` |
| [GOV.UK button](https://design-system.service.gov.uk/components/button/), [Primer button](https://primer.style/product/components/button/guidelines/) | Button guidance | One main button, so the next step is obvious | Forms, record pages | Tools with equally likely actions | `component-patterns/one-primary-action` |
| [Atlassian typography](https://atlassian.design/foundations/typography), [USWDS typography](https://designsystem.digital.gov/components/typography/) | Type scale | Few sizes with fixed roles | Every screen | none stated | `component-patterns/small-type-scale` |
| [Atlassian spacing](https://atlassian.design/foundations/spacing), Carbon spacing | Spacing scale | More space means less related | Every screen | Marketing-size gaps on work screens | `component-patterns/spacing-shows-grouping` |
| [PatternFly dashboard](https://www.patternfly.org/patterns/dashboard/design-guidelines), [Cloudscape dashboard](https://cloudscape.design/patterns/general/service-dashboard/), Carbon dashboards | Dashboard guidance | The most important item comes first and largest | Monitoring | Working through records | `dashboards/rank-then-size` |
| [NN/g data tables](https://www.nngroup.com/articles/data-tables/), [GOV.UK table](https://design-system.service.gov.uk/components/table/) | Tables | Readable name first, columns by importance, numbers to the right | Finding, comparing, acting | Simple lists | `data-tables/scannable-index`, `data-tables/panel-dialog-or-page` |
| [Cloudscape density](https://cloudscape.design/foundation/visual-foundation/content-density/) | Density modes | Comfortable by default, compact by choice | Long sessions on data | Occasional users | `data-tables/density-by-use` |
| [Shopify details page](https://shopify.dev/docs/api/app-home/patterns/templates/details), [HubSpot records](https://knowledge.hubspot.com/records/work-with-records) | Record page | Main column for the work, side column for facts | Customers, orders, cases | Records with few fields | `record-pages/main-and-side-columns` |
| [Linear boards](https://linear.app/docs/board-layout) | Board and list | Two views of one queue | Few statuses | Long queues | `work-queues/board-and-list` |
| [Primer saving](https://primer.style/product/ui-patterns/saving/), [NN/g forms](https://www.nngroup.com/articles/web-form-design/) | Forms | One way to save per form | Settings, long forms | Single switches | `forms/explicit-save` |
| [NN/g confirmation](https://www.nngroup.com/articles/confirmation-dialog/) | Destructive actions | Undo for routine, confirm for irreversible | Delete, send, bulk | Every save | `component-patterns/undo-or-confirm` |
| [NN/g vertical navigation](https://www.nngroup.com/articles/vertical-nav/), Carbon left panel | Navigation | The number of destinations decides | Application shell | Three or four sections | `navigation/sidebar-or-top-bar` |

These are published guidelines and documentation, not observations of the products in use. Linear, Shopify and HubSpot were read in their documentation; nobody signed in.

### 4.2 Starting templates

Public demos were opened at 1440 px wide. Licences were read from each repository's LICENSE file.

| Template | Seen | Licence, cost | Use it for | Watch out for |
|---|---|---|---|---|
| shadcn/ui blocks | Dashboard example, `sidebar-07` | MIT, free | Projects already on shadcn/ui | Four metrics of equal weight |
| shadcn-admin | Tasks, Settings | MIT, free | Index tables, settings | Vite routing; some components changed |
| Atomic CRM | Contacts, contact page, Deals board | MIT, free | Layout reference for record pages | Tied to react-admin; status by colour alone |
| Tabler | CRM dashboard, datatables, settings | MIT, free; paid extras | Server-rendered HTML | Bootstrap; numbers aligned left |

**Not inspected:** Tailwind Plus, Vercel templates, SAP Fiori and PatternFly extensions (pages could not be read); Kiranism's starter (demo behind a sign-in); every template at phone width.

### 4.3 Can an agent judge design?

| Source | Finding | Effect on this pack |
|---|---|---|
| [Anthropic, harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps) | Agents "reliably skew positive when grading their own work"; a separate judge is "a strong lever" but still "inclined to be generous" | Separate verifier stays; symptoms listed before scoring; the lower score in doubt |
| [Anthropic, frontend design](https://claude.com/blog/improving-frontend-design-through-skills) | Without guidance, models fall back to generic defaults | Direction before code |
| [OpenAI, frontend design](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4) | Reference screenshots or mood boards help | References are required |
| [UICrit](https://arxiv.org/html/2407.08850v3) | Critique quality: humans 0.75, best model 0.48 | The owner looks at the captures |
| [Duan et al.](https://arxiv.org/html/2403.13139v1) | Models are better at alignment, spacing and contrast, weak on aesthetics | Anchors describe visible symptoms |
| [Guerino et al.](https://arxiv.org/html/2506.16345v1), [synthetic heuristic evaluation](https://arxiv.org/html/2507.02306v1) | One found 21.2% of the experts' issues, the other reports 73% and 77% | The evidence conflicts |

These studies used older models than the ones in use now.

## 5. Proposed edits

Each patch holds the exact text, the README counts and the regenerated adapters. `<approval date>` in the rule Notes is filled in when the edits are applied.

**Evidence basis (AI-INSTR-004).** Problem: `observed` where section 2.4 shows it, otherwise `reported` (read in the KB). Effect of every edit: unproven, no trial ran.

### G1. Design before code

| File | Change | Reason | Complements | Basis | Version |
|---|---|---|---|---|---|
| K043 | UX-UI-010 from SHOULD to MUST, with the text below | Gaps 1, 2, 3 | UX-DS-001, GOV-AUTH-012 | observed (3 specifications) | 4.0.1 → 5.0.0 |
| K084 | DESIGN_FIRST also covers a new or redesigned screen; "Interface work" paragraph; audit row; K112 in the `ui` facet | Gap 1 | AI-ORCH-011 | reported | 1.0.1 → 2.0.0 |
| K083 | Interface path: steps 0, 6, 7 and 8 only, when nothing else needs design | Proportion | GOV-AUTH-012 | reported | 3.0.0 → 4.0.0 |
| Adapters, README | Regenerated: every session sees the new trigger | Gap 1 | AI-INSTR-001 | reported | README 2.0.0 → 3.0.0 |

> **UX-UI-010 · MUST.** Substantial interface work has an interface specification that a named human has approved. Its implementation tasks are approved later, or in the same decision when GOV-AUTH-012 asks for no design set, never earlier. The approval record (K088) lists the specification in a `DESIGN-` entry, and each task cites that approval in `design_approval_id` (K091).
>
> Substantial interface work is any of these: a new application, module, screen or flow; a major change to a workflow; a new or restructured dashboard or other data-heavy view; a significant redesign; a request to make an interface look better or work better that goes beyond fixing named defects.
>
> The specification states: **the users and their work** (who they are, their goal, how often they do it and with what experience, the decisions they make, the information each decision needs, and what gets in their way); **the journey** (first use and later use, with the alternative and error paths); **the screens** (for each, its loading, empty, error and success states, validation messages, the differences between roles, and the accessibility checks (K044)); **the visual direction** (what is seen first and second, the primary action, type scale, colour roles, spacing scale and grid, radii and elevation, icons and density, taken from the project's design system where it has one (UX-DS-001)); **the structure** (a reason for each choice the user will feel, such as table or cards, dialog or page, sidebar or top navigation).
>
> Facts about users that neither the project nor the owner can supply are labelled as assumptions (GOV-EVID-002). For any other interface change, a text mock-up in the task is enough, or the exact edit when only static text changes. Tasks approved before <approval date> keep their approval: this rule applies to approvals granted from that date.

(Lists are run together here; `g1.patch` has the exact layout.)

### G2. Research, directions and mock-ups

| File | Change | Reason | Complements | Basis | Version |
|---|---|---|---|---|---|
| K043 | New rule UX-UI-015, below | Gaps 4, 5 | UX-UI-012 (how to record research) | observed (no alternatives in 3 specifications) | → 6.0.0 |
| K083 | "Step 6 in detail": users, research, directions, specification; the owner picks from captures | Gaps 2, 4, 5 | K079 step 5, UX-DS-003 | reported | → 5.0.0 |
| K079 | Step 5 required when the user asked for a better interface; 2 or 3 directions then | Gap 4 | UX-UI-012 | reported | 1.4.1 → 2.0.0 |
| K099 T9 | Sections for users, references, directions, visual direction | Carries the rule | UX-UI-010 | reported | 1.4.1 → 1.5.0 |
| K051 | `docs/design/mockups/` in the layout | Place for files | DOC-ENG-001 | reported | 2.0.0 → 2.1.0 |

> **UX-UI-015 · MUST.** Substantial interface work (UX-UI-010) rests on reference research and on a choice between directions, made before its specification is approved:
>
> - **References.** Study 2 to 4 comparable products, design systems or templates whose users and tasks resemble the project's, and record them as UX-UI-012 asks. For each, name the screen or component studied, what works and why, when it fits and when it does not, and what is adapted. A `verified` K112 entry within its review window counts as a reference.
> - **Directions.** Propose 2 or 3 directions that differ in structure (layout, navigation or main component), not only in colour or type, and recommend one with its reasons. One direction is enough when the project's design system or an approved design already settles the structure; the specification names it.
> - **Mock-ups.** Render each direction with realistic content, and the recommended one at every supported size. Without a browser tool, use text mock-ups and say in the approval request that nobody has seen the design rendered.
>
> When fewer than 2 references can be reached, record the limitation (GOV-PRIN-020); never fill the gap from memory.

### G3. Build and verify against the design

| File | Change | Reason | Complements | Basis | Version |
|---|---|---|---|---|---|
| K043 | UX-UI-013 extended; new rule UX-UI-016, below | Gaps 6, 8, 9 | AI-VERIFY-001, AI-ORCH-006 | observed (scores for unseen items) | → 7.0.0 |
| K079 | The same rubric, with 13 criteria and written anchors for 2, 3 and 5. Threshold 3, and 4 for Task clarity, Visual hierarchy, and Layout and grouping on substantial work. No average | Gap 7 | UX-UI-013 | observed (hierarchy and density never above 3; tiny labels passing) | → 3.0.0 |
| K082 | Implementer: capture before, build from the design, render, compare, fix, at most three rounds. Verifier: own captures; the third failed round is escalated instead of sent back. Approver: names where to render, and looks at the captures. Two completion criteria | Gaps 6, 9 | AI-LLMSEC-009, UX-UI-009 | reported | 3.0.0 → 4.0.0 |
| K099 T3 | Captures, deviations and the design-round table | Carries the rule | AI-CONDUCT-003 | reported | → 1.6.0 |

> **Added to UX-UI-013:** Score what was seen: the changed screens at each supported size and in each state the change affects, beside the approved design where there is one and a capture from before the change where the screen existed. A criterion nobody saw rendered is NOT_RUN, never scored from the code; only the use of tokens is read from the code or from CHK-DESIGN-TOKENS. A difference from the approved design that the implementation report does not list is a defect, not a matter of taste, and it fails the round. A change to static text only needs no scored round.

> **UX-UI-016 · MUST.**
>
> Build an interface change from its approved specification or task mock-up, with the project's tokens and shared components. Before the task goes to review, its author:
>
> - renders the changed screens at each supported size and in each state the change affects;
> - compares them with the approved design and the project's design criteria, and fixes what falls short;
> - lists every deviation that remains in the implementation report, with its reason. A deviation that changes the structure, the primary action or the visual direction needs a new design approval first.
>
> A screen that could not be rendered is recorded as NOT_RUN with the reason. This check never replaces the independent verification (AI-VERIFY-001). An edit to static text only needs no rendering.

**The rubric covers all 13 subjects requested:**

| Requested | Criterion | Status |
|---|---|---|
| Hierarchy, typography, spacing, colour, density, components, states, responsiveness, accessibility | The nine existing criteria | Kept; anchors for 2 and 3 added |
| Layout | Layout and grouping | New |
| Usability | Task clarity | New |
| Navigation | Navigation and orientation | New |
| Interaction | Interaction and feedback | New |

**Taste and defects stay apart.** A finding must name the screen, the element and the user impact; without an impact it is advisory and fails nothing (GOV-PRIN-018). This changes one point of D-73: nested cards were advisory only, and now count under Layout and grouping when they hide the structure of the screen. A detector's flag alone never sets a score.

### G4. Pattern library

K112 1.0.0 → 1.1.0. 14 new entries (13 becomes 27), two new surfaces (record pages, work queues) and a "Starting templates" section. Reason: gap 10. Complements UX-UI-012 and the entry format of D-75. Basis: `reported`. Reference content only: it has no rules. Statements that no source makes are marked *(guidance)* in each entry.

### G5. Records and checks

| File | Change | Reason | Version |
|---|---|---|---|
| K091 task schema | Two optional fields: `interface_change` (NONE, SMALL, SUBSTANTIAL) and `ui_round` (rubric, outcome, sizes, scores with evidence); one valid and two invalid fixtures | Gap 11 | Schema: optional fields only |
| `check_outputs.py` | CHK-UI-DESIGN-RECORD and CHK-UI-ROUND, with 32 self-test cases | Gap 11 | none |
| K100 | Two rows | Catalog | 2.15.1 → 2.16.0 |
| K084, K077, K082 | Say when the fields are set, on every track | Otherwise nobody fills them in | K084 → 3.0.0, K077 1.0.2 → 2.0.0, K082 → 5.0.0 |
| K043 | Names the checks | Traceability | → 7.0.1 |

Complements GOV-TRC-003 and CHK-APPROVAL-REF. Basis: `reported`.

| Check | What it can show | What stays a judgement |
|---|---|---|
| CHK-UI-DESIGN-RECORD | A substantial task has an approved design, whose specification names 2 references and an existing mock-up | Whether the references fit and the design is good |
| CHK-UI-ROUND | A verified task has a passed round: every criterion present and no lowered threshold when the K079 rubric is used, scores at or above the threshold, files that exist, nothing NOT_RUN | Whether the scores are right, and whether a criterion marked NOT_APPLICABLE really is |

Both can fail: the self-test plants each violation on its own and requires that violation's message. Both start report-only (CICD-PIPE-005). A malformed record is named as a finding, and the other tasks are still checked.

**Known limits.** CHK-UI-DESIGN-RECORD warns on text mock-ups, even where they are allowed. It does not find a specification kept outside `docs/` or under another name, and it recognises interface files by their extension.

## 6. Worked example (hypothetical)

**Request:** "Build a page where our property team handles maintenance requests." The product, the people and the data are invented. This shows what the process produces; it is not a trial.

**Route:** `DESIGN_FIRST · ui · K070 → K083 (interface path) → Gate 1 → K077 skipped (one task) → K082 · read-only until approved`.

**1. Users and their work.** A coordinator, all day, experienced (`ASSUMPTION`). Goal: no request goes late. Decision: which request next, and who takes it. Information needed: how late, what and where, whether someone is assigned. Obstacle: urgent and trivial requests look the same.

**2. References:** `data-tables/scannable-index`, `data-tables/panel-dialog-or-page`, `work-queues/board-and-list`.

**3. What agents often produce without this step,** drawn on purpose for comparison:

![Generic starting point](ux-design-quality-example/generic-start.png)

It fails the proposed rubric: 12 equal buttons and no main one (Visual hierarchy 2), boxes inside boxes and comparable records as cards (Layout and grouping 2), the lateness missing from every card (Information density 2), 11 px text (Typography 2), and white on purple at 3.96:1 where 4.5:1 is needed (Accessibility 1).

**4. Directions.**

A, recommended: a table sorted by lateness, with a side panel.

![Direction A](ux-design-quality-example/a-table-and-panel.png)

B: a board by status.

![Direction B](ux-design-quality-example/b-board.png)

| | A: table and panel | B: board |
|---|---|---|
| Good at | Comparing lateness across all requests; assigning without leaving the list | Seeing where work piles up |
| Weak at | Showing the flow between statuses | The most urgent requests are spread over columns; long queues |

**5. Structure, with reasons.** Table, because lateness is compared down one column. Side panel, because the coordinator goes through several requests in a row. Top bar, because there are three sections. One filled button, "Assign contractor", because that is the decision; "Log a request" is secondary. Red is used only for late.

**6. A design round that sent work back.** The first phone render had lost two of the three navigation links and wrapped the main button of the list. The independent review of this pack then found more: at 768 px the side panel covered the due dates, and on a phone "Assign contractor" could not be reached at all. Below 1100 px a request now opens as its own page.

![Phone, second version: list and request](ux-design-quality-example/a-phone-390.png)

| Criterion | First version | Second version | Threshold | Evidence |
|---|---|---|---|---|
| Navigation and orientation | 2: "Properties" and "Contractors" cannot be reached | 4 | 3 | `a-phone-390-round-1.png`, `a-phone-390.png` |
| Responsive | 2: the main action is missing on phones; the panel covers the due dates at 768 px | 3: the title still wraps on phones | 3 | the same; `a-tablet-768.png` shows the second version. The review saw the covered dates; no capture of them was kept |
| Visual hierarchy | 4 | 4 | 4 | `a-table-and-panel.png` |
| States | NOT_RUN | NOT_RUN | 3 | Only the filled state was drawn |

**Outcome of both rounds: not passed**, because States was never rendered. A real round also lists the other nine criteria.

The mock-ups' author gave these scores, so they show the format and are not an independent round. That author had first scored Responsive 3 with the main action missing, which is the leniency described in section 4.3. The mock-ups are pictures: apart from opening and closing a request on small screens, their controls do nothing.

## 7. A reusable prompt for UI work

The routing should do this without a prompt once G1 to G3 are in place. Until then, or to be explicit:

```text
I want to [build / redesign] [screen or feature] in [project].
Who uses it: [role, how often]. Their main task: [task]. What bothers me today: [problem, or a screenshot].

Before writing application code:
1. Tell me how you understand the user's work: goal, decisions, information needed. Mark what you assume.
2. Study 2 to 4 comparable products or K112 entries. For each: link, date, what works, why, and what does not fit here.
3. Show me 2 or 3 layouts that differ in structure, rendered as pictures with realistic content, using this project's design system. Recommend one and say why.
Then stop and wait for my choice.

After I approve: build it, look at it at every supported size and state, compare it with the approved picture and fix the differences.
Have a separate session score it with the K079 rubric on its own screenshots.
Show me before, after and the approved design side by side, and list what was not checked.
```

## 8. Not proposed

- **UX rules inside `AGENTS.md`.** It is loaded in every session, including those with no UI. The routing line, which G1 changes, is enough to load them.
- **A new playbook.** K079, K083 and K082 already own the stages.
- **Originality as a pass or fail criterion.** D-73 decided against it, and it is taste.
- **A harness check for overflow or overcrowding.** It needs each project's running application; UX-UI-009 and the project's own tests own it.
- **A required design tool or paid template.** HTML mock-ups are enough and free (GOV-PRIN-006).
- **Landing-page patterns.** The owner's projects read here are mostly work tools.
- **The generic-UI filter skill the owner installed.** It is personal, asks its own questions, and overlaps in part. It can still be used beside the harness.

## 9. Version effect and checks run

Raising a SHOULD to a MUST, adding a MUST and widening a mandatory step are MAJOR (K001 §2.1). The numbers above assume all groups in the order G1 to G5. If a group is left out, recompute the versions and README counts. Rules go from 478 to 480: 421 MUST and 59 SHOULD.

| Tree | `kb_check.py` |
|---|---|
| `main` at 59dca53, unedited | 28 pass, 0 fail, 1 warn (the known K114 one) |
| G1 alone; G4 alone; G1 and G2; and the series G1 to G5 after each group | 27 pass, 0 fail, 2 warn. The second is the unassigned decision ID, expected on a branch |
| All five patches applied to 59dca53 | The same, and `check_outputs.py --self-test` passes |

G2, G3 and G5 do not apply without the groups they depend on.

**Not tested:** agent behaviour; the two checks on a real project.

**Independent review of this pack.** A separate read-only session reviewed the first version and asked for changes: 7 blocking and 8 non-blocking findings. All 15 were accepted and addressed. The main ones: the interface fields were not set when a single screen skipped K077; the round check passed when criteria were left out or thresholds lowered; malformed records stopped the whole checker; the example was scored too kindly. The second round found 14 resolved and one partly resolved (its limits are listed under G5), and one new blocking problem that a fix had introduced: static text would have skipped the accessibility check. That and five smaller points were then corrected. The third round ended in "approve", with one optional point left open: a record that is malformed and also has a number as its `id` still stops the checker, as it does today. The reviewer did not check the web sources, the figures of section 2.4, or most of the pattern entries. This review does not replace the one after the edits are applied (section 12).

## 10. Risks and compatibility

| Risk | Handling |
|---|---|
| New screens take more steps and tokens before code | The interface path runs four steps, one decision can approve the design and a single task, and K112 entries count as references. How much more is not measured |
| A trivial new screen needs a design approval | Accepted: one direction is enough where an approved design settles the structure |
| Judges stay lenient | Symptoms first, lower score in doubt, and the owner looks at the captures |
| Endless rounds because of the threshold of 4 | The author gets at most three rounds per attempt; the third failed round of the verifier is escalated (AI-ORCH-004, G3) |
| The records are filled in to please the checks | The checks prove presence only, and say so |
| Mock-ups copy another product's identity | UX-UI-012 already forbids it |

**Existing work.** Tasks already approved keep their approval: UX-UI-010 says that it applies to approvals granted from the approval date. The new schema fields are optional, so existing records stay valid. Existing screens are not findings by themselves. A project with its own design criteria keeps them (UX-UI-013).

## 11. Acceptance criteria and how to verify

After the edits are applied:

1. `kb_check.py` shows 0 FAIL, and the adapters match a fresh generation.
2. An independent read-only session reviews the change (CQ-REVIEW-007), including each new sentence for STANDARD, LIGHT, `quick`, and platforms without a browser or subagents.
3. In fresh sessions, "add a dashboard for orders" is routed DESIGN_FIRST, "the Save button overlaps on phones" STANDARD, and "fix this typo on the sign-in page" LIGHT.
4. On the first real screen, the owner sees rendered directions before any application code changes, and the round's table cites the verifier's own captures.

**Optional before-and-after trial.** Take one real screen the owner calls ugly.

- Two copies of the project at the same commit, the same request, the same model and limits. One uses the harness at 59dca53, the other the edited one. Run each at least three times, because single runs vary.
- Hide which is which. The owner picks the better result per pair and says why; a separate session scores all of them with the new rubric.
- Also record tokens, time and rounds.
- **Supports the change** if the owner prefers the edited version in most pairs and it scores higher on Visual hierarchy and on Layout and grouping. Otherwise rework G2 and G3 first.
- Three pairs are a signal, not proof. It needs its own approval, because it spends tokens and writes code in copies.

## 12. Order once approved

1. Record the decision, apply the patches on a branch from the current `main`, fill in `<approval date>`, and recompute counts and versions if `main` moved.
2. Run `kb_check.py` and the self-test.
3. Independent review, then the merge decision.

## Decisions

An approval needs an expiry, or the words "single use" (GOV-AUTH-014). For example: "Approve all, today".

**Decision G1 (design before code: UX-UI-010 as a MUST, routing, interface path):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-114)

**Decision G2 (research, directions and mock-ups: UX-UI-015; needs G1):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-114)

**Decision G3 (build and verify against the design: UX-UI-013, UX-UI-016, rubric; needs G1 and G2):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-114)

**Decision G4 (pattern library and starting templates):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-114)

**Decision G5 (task fields and two report-only checks; needs G1 to G3):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-114)

**Expiry of the approval:** 2026-12-24 23:59 local

## Addendum: G6, corrections after the review of the applied change

**Prepared:** 2026-12-24, after the review of 675108f (request changes: 2 blocking, 8 non-blocking). **Outcome:** approved on 2026-12-24 ("Approve, merge, push"), expires 2026-12-24 23:59 local. Exact text: `ux-design-quality-edits/g6.patch`, which applies on top of G1 to G5. **Evidence basis (AI-INSTR-004):** `reported` (independent review); both blocking claims were checked again at their sources.

| # | Target | Change |
|---|---|---|
| 1 (blocking) | K112 `data-tables/scannable-index` | PatternFly suggests a data list for content that does not fit into columns, not for "simple text items" |
| 2 (blocking) | K112 `data-tables/density-by-use` | Adds the source's warning: do not make one page or component compact on its own, unless it offers that setting |
| 3, 5 | `check_outputs.py` | An unreadable specification no longer stops the checker; a very long line no longer slows it down |
| 4 | `check_outputs.py`, K100 | A capture outside the project gives WARN; project criteria must lie inside it; a specification or a register record is not accepted as a capture |
| 6 | `check_outputs.py`, K100 | No warning for DONE tasks without the new field |
| 7 | K084 STANDARD paragraph | Says where the text mock-up of a small change goes |
| 8 | K083 step 6 | What to do when the browser tool refuses local files. Without this, an agent could wrongly fall back to text mock-ups, and nobody would see a picture |
| 9 | K112 | Four statements marked *(guidance)* because no source makes them |
| 10 | K112 `forms/explicit-save` | Adds the missing Carbon source |

**Version effect:** none. The documents keep the versions of G1 to G5, which are not merged. **Checks:** in a scratch copy with G6 applied, `kb_check.py` shows 27 pass, 0 fail, 2 warn, and the self-test passes with 40 interface cases. The same reviewer checked this correction and approved it; its three small remarks are included.

**Decision G6 (corrections after the review):** ☑ Approve ☐ Reject — *Notes:* "Approve, merge, push", 2026-12-24 (D-114)
