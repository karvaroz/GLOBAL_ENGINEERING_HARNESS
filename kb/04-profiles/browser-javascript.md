---
id: K066
title: Browser JavaScript Profile
layer: profile
domains: [CQ, FE, SEC, UX, QA]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K061, K031, K033, K035, K037, K042, K043, K044, K045]
related: [K063, K065, K100, K110, K111]
sources: [D06 §5, D10 §2, decision-log D-129, discovery/browser-javascript-profile-pack.md, developer.mozilla.org, eslint.org, w3.org/WAI/ARIA/apg, OWASP/CheatSheetSeries commit 9b44ea2, decision-log D-134]
supersedes: []
---

# Browser JavaScript Profile

## Purpose

This profile applies when an application's own pages load JavaScript that runs in the browser as it was written: no framework, no bundler and no other build step. The files may be classic scripts that share global names, or native modules. A page that also uses a copied library, such as a calendar, is still covered. The profile implements the universal rules on code quality (K031), sessions (K033), input and client-side security (K035), supply chain (K037), frontend engineering (K042), interface states (K043), accessibility (K044) and testing (K045), following the profile template (K061).

A profile may only make rules stricter. It never relaxes a universal MUST (GOV-PROF-003).

The sources ask for conventions per stack (D06 §5) and for recorded frontend decisions (D10 §2), but not how to meet them here, so every rule is `origin: new`.

**Not covered:** TypeScript, Node.js, and pages built with a framework (Next.js is K065). The server side stays in its own profile, for example K063 for PHP. Web messaging, service workers and web components have no rule here; the universal rules still apply to them.

Facts were checked on 2026-12-30 against the pages that each rule names. OWASP pages were read at the commit pinned in K110. What could not be verified carries no MUST: whether a test tool reports unhandled promise rejections by itself, and how each browser treats `Cache-Control: no-store` when it keeps a page for the Back button.

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| CQ-QUAL-002, CQ-QUAL-005 (lint and static analysis; brought in gradually) | CQ-JS-001, FE-JS-003 |
| FE-ENG-001 (failed and slow calls) | FE-JS-001, FE-JS-002 |
| FE-ENG-002 (recorded frontend decisions) | FE-JS-004, SEC-JS-006 |
| QA-NFR-001 (browser compatibility from documented targets) | FE-JS-004 |
| SEC-INPUT-001, SEC-INPUT-002 (output encoding; DOM-based XSS) | SEC-JS-001, SEC-JS-002 |
| SEC-CLIENT-001 (client-side security, storage, open redirects) | SEC-JS-002, SEC-JS-003, SEC-JS-006 |
| SEC-BASE-003 (security headers) | SEC-JS-003 |
| SEC-SUPPLY-001, SEC-SUPPLY-005, SEC-SUPPLY-006 (third-party code, pinning, records) | SEC-JS-004 |
| SEC-SESS-002 (CSRF) | SEC-JS-005 |
| SEC-SESS-001, SEC-BASE-005 (sign-out; sensitive data kept in the browser) | SEC-JS-006, SEC-JS-007 |
| UX-A11Y-001 (keyboard, focus, screen readers, accessible feedback) | UX-JS-001, UX-JS-002 |
| QA-STRAT-002, QA-STRAT-005, QA-SEC-001, QA-JRN-001 (test levels, real checks, security and journey tests) | QA-JS-001 |

## Profile sections (K061)

| Section | Content |
|---|---|
| Recommended architecture | One shared place each for the request function, the escape function, windows, and the end of the session. In an existing project, use the ones it has. Guidance for a new project: native modules (`<script type="module">`) need no build step, are always strict and share no global names. Give each script and style address a version that changes with its content, so that a page never mixes files of two releases. |
| Layout and conventions | No default: browsers fix no layout, and this profile sets none. The owner decides each topic in the conventions record; an existing project records what its code already does (CQ-CONV-001). |
| Coding standards | CQ-JS-001, FE-JS-001 to FE-JS-004. Formatting with Prettier is guidance. Type checking (CQ-QUAL-002): plain JavaScript has no type checker of its own; `tsc --allowJs --checkJs --noEmit` checks it through JSDoc comments and ships nothing. The project records whether it uses it. |
| Security requirements | SEC-JS-001 to SEC-JS-007. |
| Testing strategy | QA-JS-001. |
| Performance considerations | Guidance, not rules: measure first (K046). Load scripts with `defer` or as modules, so that they do not stop the page from being read. |
| Recommended tooling | The table below; licences verified 2026-12-30, mirrored in K111. |
| Automated checks | Existing ones only: CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER, CHK-SAST-NEW, CHK-SEC-HEADERS, CHK-A11Y-AUTO, CHK-TESTS-CRITICAL. Modes as in K100. |
| Compatibility requirements | FE-JS-004. ESLint 10 is the only release line with free fixes on 2026-12-30; 9 ended on 2026-08-06 (eslint.org/version-support). ESLint 10 needs Node.js 20.19, 22.13 or 24 and newer, for the tool only. |

### Recommended tooling

| Capability | Tool | Licence (verified 2026-12-30) | Note |
|---|---|---|---|
| Lint | ESLint with `@eslint/js` | MIT | 10.17.0 and 10.0.1 seen |
| Names that browsers define | `globals` | MIT | 17.15.1 seen; for `no-undef` |
| Finds HTML written from data | `eslint-plugin-no-unsanitized` | MPL-2.0 | Optional; 4.1.5 seen. It reports every value it does not know, so an existing project that builds HTML from strings gets many results |
| Cleans HTML written by users | DOMPurify | MPL-2.0 or Apache-2.0 | Only when the application shows such HTML; 3.5.2 seen. The browser's own `setHTML()` is not yet in Safari |
| Browser tests | Playwright | Apache-2.0 | 1.66.1 seen |
| Accessibility in browser tests | `@axe-core/playwright` | MPL-2.0 | 4.14.1 seen; finds only part of the problems (K044) |

All are free, and only DOMPurify is shipped to users.

## Rules

### CQ-JS-001 · MUST

Run ESLint locally and in CI, on a release line that still gets fixes, from a committed configuration that starts from the `@eslint/js` recommended rules. For classic scripts, set `sourceType: 'script'` and declare the browser's names and, for each file, the names it uses from other files, so that `no-undef` reports only names that nothing defines. Do not declare a name for the file that defines it: ESLint would report it as a duplicate. Mark a name that only other files use with an `/* exported */` comment. Set `no-eval`, `no-implied-eval`, `no-new-func` and `no-script-url` to error. Findings that exist when ESLint arrives go into its suppressions file, which may only shrink. Any other disabled rule follows GOV-EXC-002.

- **Concepts:** —
- **Sources:** D06§5; CQ-QUAL-002; CQ-QUAL-005; GOV-EXC-002; eslint.org/docs/latest/use/configure/language-options; eslint.org/docs/latest/use/suppressions; eslint.org/version-support (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Committed configuration; CI step; the suppressions file in the diff has no new entries.
- **Enforceability:** E-DET
- **Checks:** CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### FE-JS-001 · MUST

`fetch()` does not fail on a 4xx or 5xx answer. Send every request to the project's server through one shared function that turns each of these into an error: no connection, a status outside 200 to 299, and an answer that cannot be read. Whoever calls it handles that error: the user sees what failed and what to do next, and the controls work again. A screen reports success only after the server confirmed it. Every promise is awaited, returned, or ends in a handler for its failure. An error is ignored only on purpose, with the reason in a comment.

- **Concepts:** —
- **Sources:** FE-ENG-001; developer.mozilla.org/docs/Web/API/Window/fetch; developer.mozilla.org/docs/Web/API/Window/unhandledrejection_event (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Search for `fetch(` outside the shared function, for `catch` handlers that do nothing, and for promises without a handler; tests with a server error and no connection (QA-JS-001).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### FE-JS-002 · SHOULD

Give each request a time limit, for example with `AbortSignal.timeout()`, and tell the user when it is reached. When a request that changes data ends without an answer, its result is unknown: say so, and check the current state before sending it again, unless the server accepts repeats safely.

- **Concepts:** —
- **Sources:** FE-ENG-001; developer.mozilla.org/docs/Web/API/AbortSignal/timeout_static (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** The time limit in the shared request function; a test with a server that does not answer.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### FE-JS-003 · MUST

Classic scripts of a page share one set of global names. Each of the project's own files starts with `'use strict'`. Each top-level name is declared in exactly one file and is not one that the browser already uses. The page lists the files in the order they need each other. A file is `async` only if it needs no other file and no other file needs it. Code that runs while a file loads uses only names from files before it.

- **Concepts:** —
- **Sources:** CQ-QUAL-002; developer.mozilla.org/docs/Web/JavaScript/Reference/Strict_mode; developer.mozilla.org/docs/Web/JavaScript/Reference/Statements/let; developer.mozilla.org/docs/Web/HTML/Reference/Elements/script; developer.mozilla.org/docs/Web/JavaScript/Guide/Modules (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** List of top-level names per file, with no name twice; lint result; the script list of the page.
- **Enforceability:** E-TOOL
- **Checks:** CHK-LINT-FORMAT-TYPES
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### FE-JS-004 · MUST

Without a build step, browsers run the code exactly as written, and one unknown piece of syntax stops the whole file. Record the oldest browsers that the project supports (FE-ENG-002), and ship only syntax and browser features that work in all of them, or that are tested for and have a working replacement. The linter's `ecmaVersion` matches. While no target is recorded, ask for it, and use only features that MDN marks as Baseline "Widely available".

- **Concepts:** —
- **Sources:** FE-ENG-002; QA-NFR-001; developer.mozilla.org/docs/Glossary/Baseline/Compatibility; eslint.org/docs/latest/use/configure/language-options (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** The recorded target; new features in the diff against it.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-001 · MUST

Put data into the page as text: with `textContent`, `value`, or `setAttribute()` with a fixed name that runs no code. Where HTML is built as a string, pass every value that is not written in the code through one shared escape function, at the place where it is inserted. This includes numbers and IDs from the server, unless they are converted with `Number()` there. The function replaces `&`, `<`, `>`, `"` and `'`. HTML from the project's own functions that follow this rule is not escaped again. A value stands only between tags or inside a quoted attribute, never in an event attribute, `style`, a script, a comment, or the name of a tag or attribute. HTML written by users or by another system goes through a maintained sanitizer just before it is inserted.

- **Concepts:** —
- **Sources:** SEC-INPUT-001; SEC-INPUT-002; SEC-CLIENT-001; OWASP Cheat Sheet Series commit 9b44ea2, DOM_based_XSS_Prevention and Cross_Site_Scripting_Prevention; developer.mozilla.org/docs/Web/API/Element/innerHTML (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Review of each value inserted through `innerHTML`, `outerHTML`, `insertAdjacentHTML()` and similar; a test with hostile text (QA-JS-001).
- **Enforceability:** E-TOOL
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-002 · MUST

Escaping does not make an address safe. Before a value from data becomes a link, a source, a form target or the next page, check that its scheme is on a short list, normally `https:` and, where needed, `http:`, `mailto:` or `tel:`. When it must stay on known sites, parse it with `new URL()` and compare its origin (SEC-CLIENT-001). Show a value that fails as plain text. Put values into a path or query with `encodeURIComponent()` or `URLSearchParams`.

- **Concepts:** —
- **Sources:** SEC-CLIENT-001; SEC-INPUT-001; OWASP Cheat Sheet Series commit 9b44ea2, Cross_Site_Scripting_Prevention and Unvalidated_Redirects_and_Forwards (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Review of each `href`, `src`, `action`, `location` and `window.open()` that takes data; a test with a `javascript:` address.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-003 · MUST

Serve every page with an enforced Content-Security-Policy, not only a report-only one. Its `script-src` contains neither `'unsafe-inline'` nor `'unsafe-eval'`, and it sets `object-src 'none'` and `base-uri`. The code therefore has no event attributes, no `javascript:` addresses and no code made from strings. An inline script that has to stay is allowed by its hash or by a nonce. Each other site in `script-src` has a recorded reason.

- **Concepts:** —
- **Sources:** SEC-BASE-003; SEC-CLIENT-001; developer.mozilla.org/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src; OWASP Cheat Sheet Series commit 9b44ea2, Content_Security_Policy (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** The header configuration and the headers of a running environment (GOV-AUTH-003); no policy violation in the browser tests.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SEC-HEADERS
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-004 · MUST

Package scanners do not see a library that was copied into the project. Keep a record of each one: name, exact version, where it came from, licence, hash of the file, and any change made to it. Check it for known vulnerabilities as often as the update policy says (SEC-SUPPLY-009). A script loaded from another site has a fixed version with `integrity` and `crossorigin`, or a recorded reason why its provider does not allow that.

- **Concepts:** —
- **Sources:** SEC-SUPPLY-001; SEC-SUPPLY-005; SEC-SUPPLY-006; SEC-SUPPLY-009; developer.mozilla.org/docs/Web/Security/Defenses/Subresource_Integrity; OWASP Cheat Sheet Series commit 9b44ea2, Third_Party_Javascript_Management (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** The records against the third-party files and script tags; the hash of each file matches.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-005 · MUST

When a cookie carries the session, no request that changes data uses GET, and the shared request function (FE-JS-001) adds the proof against forged requests that the server checks (SEC-SESS-002), for example a token in a request header. It adds the proof only to requests to the project's own origin. The token never appears in an address or a log, and is replaced when the session changes.

- **Concepts:** —
- **Sources:** SEC-SESS-002; OWASP Cheat Sheet Series commit 9b44ea2, Cross-Site_Request_Forgery_Prevention (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** The shared request function; a test in which the server refuses a changing request without the proof.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-006 · MUST

Never keep a session ID, token, password or other credential in `localStorage`, `sessionStorage`, IndexedDB or a cache that scripts control. Keep personal data out of them too, unless a recorded decision (FE-ENG-002) says why, what is kept and for how long. Such data belongs to one user and is deleted when the session ends (SEC-JS-007).

- **Concepts:** —
- **Sources:** SEC-CLIENT-001; SEC-SESS-001; OWASP Cheat Sheet Series commit 9b44ea2, Session_Management and HTML5_Security (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Search for the storage functions, with the content of each entry.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### SEC-JS-007 · MUST

Signing out first asks the server to end the session. The page says that the session is closed only when the server confirmed it or answered that there is none. After any other result it says that the session may still be open, and offers to try again. When a session ends, by signing out, by expiring or because someone else signs in, the page drops everything that belongs to the user: variables, screens, open windows, unsent text, stored entries, and answers still on their way. Loading the page again from the server does this for variables and screens. Without that, one function does it, and every file that keeps user data takes part. Afterwards, neither the Back button nor the next person to sign in on the same tab brings up data of the previous user.

- **Concepts:** —
- **Sources:** SEC-SESS-001; SEC-BASE-005; OWASP Cheat Sheet Series commit 9b44ea2, Session_Management; developer.mozilla.org/docs/Web/API/Window/pageshow_event (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Tests: sign-out that works, that fails, and with a session already closed; then Back, and another user on the same tab. Review that each file with user data takes part.
- **Enforceability:** E-JUDG
- **Checks:** CHK-TESTS-CRITICAL
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### UX-JS-001 · MUST

A window that blocks the rest of the page is a `<dialog>` opened with `showModal()`. It has a name, normally its heading. Focus starts on a useful element inside it, and on the safe answer when the action cannot be undone. Escape closes it, or first asks about unsaved text. When it closes, focus returns to the control that opened it, or to the nearest useful place if that control is gone. A custom window needs a recorded reason and the same behaviour, including that nothing behind it can be used.

- **Concepts:** —
- **Sources:** UX-A11Y-001; developer.mozilla.org/docs/Web/HTML/Reference/Elements/dialog; w3.org/WAI/ARIA/apg/patterns/dialog-modal; WCAG 2.2 criteria 2.1.2, 2.4.3 and 4.1.2 (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Keyboard test of each window: open, move, Escape, close, focus.
- **Enforceability:** E-JUDG
- **Checks:** CHK-A11Y-AUTO
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### UX-JS-002 · MUST

Replacing the HTML of an area removes the element that has focus. When a script does this or changes the screen, focus stays on the same control in the new content, or moves to the new heading or message. It is never lost. The page title changes with the screen. A loading, result or error message appears in a live region that was already on the page, or receives focus.

- **Concepts:** —
- **Sources:** UX-A11Y-001; developer.mozilla.org/docs/Web/Accessibility/ARIA/Guides/Live_regions; WCAG 2.2 criteria 2.4.2, 2.4.3 and 4.1.3 (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Keyboard test: `document.activeElement` after each repaint; review of live regions.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).

### QA-JS-001 · MUST

Test each changed screen in a real browser, against the application served with its real headers. Use the project's existing tool, or Playwright if it has none. Cover, where they apply: success; a server error; no connection; an expired session; data with HTML characters and quotes, shown as text; signing out (SEC-JS-007); and each window with the keyboard (UX-JS-001). A test fails on any uncaught error, unhandled promise rejection or policy violation in the page. Run axe on the screen and on each open window. Simulate a server answer only for failures that the real server cannot be made to give, or that would harm other tests (QA-STRAT-005).

- **Concepts:** —
- **Sources:** QA-STRAT-002; QA-STRAT-005; QA-SEC-001; QA-JRN-001; UX-A11Y-002; playwright.dev/docs/accessibility-testing; developer.mozilla.org/docs/Web/API/Element/securitypolicyviolation_event (checked 2026-12-30)
- **Origin:** new
- **Status:** approved
- **Verification:** Test cases per changed screen, and the run at the commit under review.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-A11Y-AUTO, CHK-TESTS-CRITICAL
- **Note:** Approved by Karina Vargas Rios on 2026-12-30 (D-129, browser JavaScript profile pack).
