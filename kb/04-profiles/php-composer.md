---
id: K063
title: PHP / Composer Profile
layer: profile
domains: [CQ, SEC, QA, INF]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K061, K031, K033, K035, K036, K037, K038, K045]
related: [K062, K111, K047, K048]
sources: [D06 §5, D08 §8, D09 §2, discovery/w6-pilot-report.md, php.net, getcomposer.org, php-fig.org, decision-log D-127]
supersedes: []
---

# PHP / Composer Profile

## Purpose

This profile applies when a project's server-side code is written in PHP and its dependencies are managed with Composer. It implements the universal code-quality (K031), security (K033, K035–K038) and testing (K045) standards for PHP, following the profile template (K061). It is framework-neutral: a framework profile (for example Laravel or Symfony) may tighten it further.

A profile may only make rules stricter. It never relaxes a universal MUST (GOV-PROF-003).

The sources name only PHPStan, PHP_CodeSniffer, Composer Audit and "Composer files and PHP configuration" (D06 §5, D08 §8, D09 §2). Everything else here is `origin: new`. Facts about PHP, Composer and the tools were verified on 2026-11-17 against php.net, getcomposer.org, php-fig.org and each tool's repository.

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| CQ-QUAL-002 (coding standards: lint, format, types, static analysis) | CQ-PHP-001, CQ-PHP-002 |
| CQ-QUAL-005, CQ-QUAL-006 (introduce rules gradually; review findings) | CQ-PHP-001 (baseline) |
| SEC-SUPPLY-005 (commit and install from lockfiles) | SEC-PHP-001 |
| SEC-SUPPLY-001, SEC-SUPPLY-002 (dependency assessment; no new critical vulnerability at merge) | SEC-PHP-002 |
| SEC-INPUT-002 (injection, deserialization) | SEC-PHP-003, SEC-PHP-006 |
| SEC-INPUT-001 (output encoding) | SEC-PHP-004 |
| SEC-INPUT-004 (file uploads) | SEC-PHP-005 |
| SEC-AUTHN-003 (authentication mechanisms, password storage) | SEC-PHP-007 |
| SEC-SESS-001, SEC-SESS-002 (sessions, CSRF) | SEC-PHP-008 |
| SEC-CRYPTO-001 (cryptography, randomness) | SEC-PHP-009 |
| SEC-ENV-002, SEC-BASE-015, SEC-ERR-001, SEC-LOG-001 (configuration, information exposure, errors, logs) | SEC-PHP-010 |
| QA-STRAT-002, QA-STRAT-004 (test levels; coverage is not proof) | QA-PHP-001 |
| SEC-SUPPLY-001, CQ-DEBT-001 (unmaintained components; debt register) | INF-PHP-001 |

## Profile sections (K061)

| Section | Content |
|---|---|
| Recommended architecture | Framework-specific, so left to framework profiles. Framework-neutral guidance: autoload with Composer (PSR-4), keep the web server's document root to a public directory that contains only entry points and assets, and keep configuration and secrets outside it. |
| Layout and conventions | The table "Layout and conventions" below: defaults for new projects. An existing project keeps its own (CQ-CONV-001). |
| Coding standards | CQ-PHP-001, CQ-PHP-002. |
| Security requirements | SEC-PHP-001 … SEC-PHP-010. |
| Testing strategy | QA-PHP-001; the universal test levels and coverage rules of K045 apply unchanged. |
| Performance considerations | Guidance, not rules: enable OPcache in production; install production dependencies with `composer install --no-dev --optimize-autoloader`; measure before optimizing (K046). |
| Recommended tooling | The table below; licences verified 2026-11-17 and mirrored in K111. |
| Automated checks | CHK-LINT-FORMAT-TYPES (CQ-PHP-001, CQ-PHP-002), CHK-LOCKFILE (SEC-PHP-001), CHK-DEPS-VULN (SEC-PHP-002), CHK-SAST-NEW (Semgrep CE covers PHP), CHK-TESTS-CRITICAL and CHK-COVERAGE-REPORT (QA-PHP-001). Modes as in K100. |
| Compatibility requirements | INF-PHP-001. Supported branches on 2026-11-17 (php.net): 8.2 security fixes only until 31 Dec 2026; 8.3 security fixes only until 31 Dec 2027; 8.4 active until 31 Dec 2026, security until 31 Dec 2028; 8.5 active until 31 Dec 2027, security until 31 Dec 2029. |

### Layout and conventions

Labels: **Fixed** = the technology requires it. **Official** = its documentation recommends it. **Proposed** = our choice; the documentation leaves it open. Sources were read on 2026-12-30.

The PHP-FIG pages show no date; only PER shows a version.

| Topic | Default | Label |
|---|---|---|
| 1 Folders and files | Namespaces match folders and class names match file names, including upper and lower case ([PSR-4](https://www.php-fig.org/psr/psr-4/)). Each class has its own file ([PSR-1](https://www.php-fig.org/psr/psr-1/)) | Required by the standard, when a project adopts it |
| | Code in `src/`, tests in `tests/`, web entry points in `public/` | Proposed. A framework's own layout wins |
| 2 Naming | Classes in PascalCase, methods in camelCase, class constants in UPPER_CASE (PSR-1). [PER Coding Style 3.1](https://www.php-fig.org/per/coding-style/) requires PSR-1 and adds PascalCase for enum cases | Required by the standard, when a project adopts it |
| 5, 6 Layers and imports | No default layers. Checked with Deptrac, where the PHP version allows it | Proposed |
| 8 Logging | A logger with the PSR-3 interface. [PSR-3](https://www.php-fig.org/psr/psr-3/) does not define an output format; OBS-MON-008 does | Proposed |
| 10 Type safety | The PHPStan or Psalm level of CQ-PHP-001 is written in the record | Same as CQ-PHP-001 |
| 11 Tests | `tests/` mirrors `src/`; the class is named `<Class>Test` | Proposed |

Topics that a profile does not list get: "No default: the owner decides, or another profile covers it."

### Recommended tooling

| Capability | Tool | Licence (verified 2026-11-17) | Note |
|---|---|---|---|
| Dependency management and audit | Composer (`composer audit`) | MIT | Latest release seen: 2.11.2. `audit` checks security advisories, abandoned packages and packages flagged as malware. |
| Static analysis | PHPStan | MIT | Named in D06 §5 |
| Static analysis (alternative) | Psalm | MIT | |
| Code style | PHP_CodeSniffer | BSD-3-Clause | Named in D06 §5. Now maintained at PHPCSStandards/PHP_CodeSniffer; the old squizlabs repository is no longer updated. |
| Code style (alternative) | PHP-CS-Fixer | MIT | |
| Coding style standard | PER Coding Style 3.1 (PHP-FIG) | — | "Extends, expands and replaces PSR-12" |
| Unit and integration tests | PHPUnit | BSD-3-Clause | |
| Unit and integration tests (alternative) | Pest | MIT | Built on PHPUnit |
| Coverage driver | PCOV | PHP License 3.01 | Coverage only; lighter than Xdebug |
| Coverage driver and debugger | Xdebug | Xdebug License 1.03 (based on PHP License 3.01) | |

All are free. No paid service is needed for this profile.

## Rules

### CQ-PHP-001 · MUST

Run static analysis with PHPStan (or Psalm, if the project already uses it) locally and in CI, from a configuration file committed to the repository that records the analysis level. A baseline file may contain only findings that existed when it was created. Do not add findings to it to make a change pass; fix them, or record a waiver (K015).

- **Concepts:** —
- **Sources:** D06§5; CQ-QUAL-002; CQ-QUAL-005; CQ-QUAL-006; discovery/w6-pilot-report.md
- **Origin:** new
- **Status:** approved
- **Verification:** Committed analyser configuration; CI step; baseline diff in each change shows no added entries without a waiver reference.
- **Enforceability:** E-DET
- **Checks:** CHK-LINT-FORMAT-TYPES
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### CQ-PHP-002 · SHOULD

Check code style with PHP_CodeSniffer or PHP-CS-Fixer, locally and in CI. Use the project's existing standard; if it has none, use PER Coding Style 3.1. Introduce a new standard gradually (CQ-QUAL-005).

- **Concepts:** —
- **Sources:** D06§5; CQ-QUAL-002; CQ-QUAL-005; php-fig.org PER Coding Style 3.1
- **Origin:** new
- **Status:** approved
- **Verification:** Committed style configuration; CI step.
- **Enforceability:** E-DET
- **Checks:** CHK-LINT-FORMAT-TYPES
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-001 · MUST

For an application, commit `composer.lock` for every Composer manifest the project uses: the one that defines what runs in production and, where only the tooling uses Composer, the tooling manifest. In CI and deployment, install with `composer install`, never `composer update`, and run `composer validate`.

- **Concepts:** —
- **Sources:** D09§2; SEC-SUPPLY-005
- **Origin:** new
- **Status:** approved
- **Verification:** `composer.lock` is tracked; CI and deployment scripts use `composer install`.
- **Enforceability:** E-DET
- **Checks:** CHK-LOCKFILE
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack). Amended by Karina Vargas Rios on 2026-11-17 (D-47, pilot 2 follow-up A10): covers a tooling-only Composer manifest.

### SEC-PHP-002 · MUST

Run `composer audit` in CI on every pull request. A change must not merge with a new security advisory unless a waiver covers it (SEC-SUPPLY-002). Record each abandoned package it reports in the debt register (CQ-DEBT-001).

- **Concepts:** —
- **Sources:** D08§8; SEC-SUPPLY-001; SEC-SUPPLY-002; CQ-DEBT-001; getcomposer.org CLI documentation (audit)
- **Origin:** new
- **Status:** approved
- **Verification:** CI step; merged pull requests show no unwaived new advisory.
- **Enforceability:** E-DET
- **Checks:** CHK-DEPS-VULN
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-003 · MUST

Send every database query that includes external input as a prepared statement with bound parameters (PDO or mysqli), or through a query builder or ORM that binds them. Never concatenate or interpolate input into SQL. Take table names, column names and sort directions from input only through an allow-list.

- **Concepts:** —
- **Sources:** SEC-INPUT-002
- **Origin:** new
- **Status:** approved
- **Verification:** Code review and SAST of query construction.
- **Enforceability:** E-JUDG
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-004 · MUST

Encode output for its context. In HTML, use `htmlspecialchars()` with `ENT_QUOTES | ENT_SUBSTITUTE` and `'UTF-8'`, or a template engine's automatic escaping. Never echo request data, stored user content or database values into a page unencoded.

- **Concepts:** —
- **Sources:** SEC-INPUT-001
- **Origin:** new
- **Status:** approved
- **Verification:** Code review and SAST of output paths.
- **Enforceability:** E-JUDG
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-005 · MUST

Validate an uploaded file's extension and its detected content type (for example with `finfo`) together, against one allow-list of permitted extension-and-type pairs. Checking them separately is not enough. Generate the stored file name on the server, enforce a size limit, and store uploads outside the document root or where the server cannot execute them.

- **Concepts:** —
- **Sources:** SEC-INPUT-004; discovery/w6-pilot-report.md §3.1 (upload check that validated extension and type separately)
- **Origin:** new
- **Status:** approved
- **Verification:** Code review of each upload handler; test cases with mismatched extension and content.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-006 · MUST

Never pass untrusted input to `unserialize()`, whatever its `allowed_classes` option. Exchange data in JSON (`json_decode()`) instead.

- **Concepts:** —
- **Sources:** SEC-INPUT-002; php.net manual, unserialize() warning
- **Origin:** new
- **Status:** approved
- **Verification:** SAST or search for `unserialize(` on data that can come from a request, cookie, file or external service.
- **Enforceability:** E-DET
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-007 · MUST

Store passwords with `password_hash()` using `PASSWORD_DEFAULT` or `PASSWORD_ARGON2ID`, check them with `password_verify()`, and rehash on login when `password_needs_rehash()` says so. Never use `md5()`, `sha1()`, `hash()` or a custom salt scheme for passwords.

- **Concepts:** —
- **Sources:** SEC-AUTHN-003; php.net manual, password_hash()
- **Origin:** new
- **Status:** approved
- **Verification:** Code review of credential storage; SAST.
- **Enforceability:** E-JUDG
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-008 · MUST

Configure native sessions with `session.use_strict_mode=1`, `session.use_only_cookies=1`, `session.cookie_httponly=1`, `session.cookie_secure=1` (HTTPS) and `session.cookie_samesite` set to `Lax` or `Strict`. Call `session_regenerate_id(true)` on login and on every privilege change. SameSite does not replace CSRF protection on state-changing requests (SEC-SESS-002).

- **Concepts:** —
- **Sources:** SEC-SESS-001; SEC-SESS-002; php.net manual, session security INI settings
- **Origin:** new
- **Status:** approved
- **Verification:** Effective configuration (`php -i` or `ini_get`) in each environment; code review of login and role-change paths.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack). A project that relies on an equivalent control instead of a listed setting needs a waiver (K015), because a profile cannot relax its rules (GOV-PROF-003). Added on 2026-11-17 (D-47, pilot 2 follow-up A10).

### SEC-PHP-009 · MUST

Generate tokens, identifiers and other security-relevant random values with `random_bytes()` or `random_int()`. Never use `rand()`, `mt_rand()`, `uniqid()` or `lcg_value()` for them.

- **Concepts:** —
- **Sources:** SEC-CRYPTO-001; php.net manual, random_bytes()
- **Origin:** new
- **Status:** approved
- **Verification:** SAST or search for the forbidden functions in security-relevant code.
- **Enforceability:** E-DET
- **Checks:** CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### SEC-PHP-010 · MUST

In production, set `display_errors=Off`, `display_startup_errors=Off`, `log_errors=On` and `expose_php=Off`. Logged errors follow SEC-LOG-001.

- **Concepts:** —
- **Sources:** D09§2; SEC-ENV-002; SEC-BASE-015; SEC-ERR-001; SEC-LOG-001
- **Origin:** new
- **Status:** approved
- **Verification:** Effective production configuration; an error response shows no stack trace or PHP version header.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### QA-PHP-001 · SHOULD

Use PHPUnit, or Pest if the project already uses it, for unit and integration tests, run locally and in CI. Measure coverage with PCOV or Xdebug, report-only: coverage is never a pass criterion (QA-STRAT-004).

- **Concepts:** —
- **Sources:** QA-STRAT-002; QA-STRAT-004
- **Origin:** new
- **Status:** approved
- **Verification:** Committed test configuration; CI step; coverage report attached to CI runs.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-TESTS-CRITICAL, CHK-COVERAGE-REPORT
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack).

### INF-PHP-001 · MUST

Run production only on a PHP branch that is under active or security support (php.net supported versions). Declare the supported range where the production runtime is defined: in `composer.json` (`require.php`) when production installs Composer dependencies, otherwise in the deployment configuration or the project's documented platform requirements. Test every declared version in CI. Record the branch's end-of-security-support date in the debt register (CQ-DEBT-001) with an upgrade task; the project sets the lead time.

- **Concepts:** —
- **Sources:** SEC-SUPPLY-001; CQ-DEBT-001; php.net supported versions (2026-11-17)
- **Origin:** new
- **Status:** approved
- **Verification:** `composer.json` platform requirement; CI matrix; debt-register entry.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-46, PHP profile approval pack). Amended by Karina Vargas Rios on 2026-11-17 (D-47, pilot 2 follow-up A10): where to declare the version when production has no Composer dependencies.
