# PHP / Composer Profile — Approval Pack

**Prepared:** 2026-11-17 · **Draft:** `kb/04-profiles/php-composer.md` (K063) · **Decision ID if approved:** D-46 · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17 (decision-log D-46)

The second technology profile, chosen because the W6 pilot repository was PHP and a second pilot can test it directly. Your prompts name only PHPStan, PHP_CodeSniffer, Composer Audit and "Composer files and PHP configuration" (D06 §5, D08 §8, D09 §2). So all 14 rules are `origin: new` and were `draft` until approval.

**Verified on 2026-11-17:**
- PHP supported branches (php.net): 8.2 security until 31 Dec 2026; 8.3 until 31 Dec 2027; 8.4 until 31 Dec 2028; 8.5 until 31 Dec 2029.
- Composer 2.11.2 and the `audit` command (getcomposer.org).
- PER Coding Style 3.1 "extends, expands and replaces PSR-12" (php-fig.org).
- The `unserialize()`, `password_hash()`, session-security and `random_bytes()` pages of the PHP manual.
- Every tool's licence, from its repository.

No profile rule relaxes a universal rule (GOV-PROF-003); each one names the rule it implements.

## Rules

| # | Rule | Says | Implements | Choice made for you |
|---|---|---|---|---|
| 1 | CQ-PHP-001 · MUST | PHPStan (or Psalm if already used), committed config with its level; a baseline never grows without a waiver | CQ-QUAL-002, -005, -006 | Baseline growth needs a waiver (K015) |
| 2 | CQ-PHP-002 · SHOULD | PHP_CodeSniffer or PHP-CS-Fixer; the project's standard, else PER Coding Style 3.1 | CQ-QUAL-002, -005 | PER-CS 3.1 as the default, not PSR-12 (superseded) |
| 3 | SEC-PHP-001 · MUST | Commit `composer.lock`; CI and deploy use `composer install`, never `update`; `composer validate` | SEC-SUPPLY-005 | Applies to applications (libraries normally do not commit the lockfile) |
| 4 | SEC-PHP-002 · MUST | `composer audit` on every pull request; no unwaived new advisory at merge; abandoned packages go to the debt register | SEC-SUPPLY-001, -002; CQ-DEBT-001 | — |
| 5 | SEC-PHP-003 · MUST | Prepared statements with bound parameters (or a binding query builder/ORM); identifiers only via allow-list | SEC-INPUT-002 | — |
| 6 | SEC-PHP-004 · MUST | `htmlspecialchars(..., ENT_QUOTES \| ENT_SUBSTITUTE, 'UTF-8')` or template auto-escaping | SEC-INPUT-001 | — |
| 7 | SEC-PHP-005 · MUST | Uploads: extension and detected type checked **together** against one allow-list; server-side names; size limit; non-executable storage | SEC-INPUT-004 | Comes from the pilot's confirmed Low finding (anonymized) |
| 8 | SEC-PHP-006 · MUST | Never `unserialize()` untrusted input, whatever `allowed_classes`; use JSON | SEC-INPUT-002 | Follows the PHP manual's warning |
| 9 | SEC-PHP-007 · MUST | `password_hash()` (PASSWORD_DEFAULT or ARGON2ID), `password_verify()`, rehash when needed; never md5/sha1/hash | SEC-AUTHN-003 | — |
| 10 | SEC-PHP-008 · MUST | Session settings: strict mode, only cookies, HttpOnly, Secure, SameSite Lax/Strict; regenerate ID on login and privilege change; SameSite is not CSRF protection | SEC-SESS-001, -002 | — |
| 11 | SEC-PHP-009 · MUST | `random_bytes()` / `random_int()` for security values; never `rand`, `mt_rand`, `uniqid`, `lcg_value` | SEC-CRYPTO-001 | — |
| 12 | SEC-PHP-010 · MUST | Production: `display_errors=Off`, `display_startup_errors=Off`, `log_errors=On`, `expose_php=Off` | SEC-ENV-002, SEC-BASE-015, SEC-ERR-001, SEC-LOG-001 | — |
| 13 | QA-PHP-001 · SHOULD | PHPUnit (or Pest if already used); coverage with PCOV or Xdebug, report-only | QA-STRAT-002, -004 | — |
| 14 | INF-PHP-001 · MUST | Production only on a supported PHP branch; range declared in `composer.json` and tested in CI; end-of-support date in the debt register | SEC-SUPPLY-001; CQ-DEBT-001 | No lead time set: the project sets it (as for all KB deadlines) |

**Decision:** ☑ Approve all ☐ Approve with changes (list rule numbers) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all and commit").

## Other changes in the same draft

| Change | Where |
|---|---|
| K063 added to the catalog (75 documents) | `gen_w1_data.py`, `catalog.json` |
| K061 now names K063 as the second profile | `_profile-template.md` |
| PHPStan, PHP_CodeSniffer and Composer rows now carry verified licences; Psalm, PHP-CS-Fixer, PHPUnit, Pest, PCOV and Xdebug added as "Researched (K063)" | K111 |
| Non-rule guidance: document root holds only entry points and assets; OPcache and `--no-dev --optimize-autoloader` in production | K063 sections |

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all and commit").

## Not in this profile

- Framework rules (Laravel, Symfony, WordPress…): left to framework profiles, which may tighten K063.
- Web server configuration (Apache, Nginx, PHP-FPM pools): a hosting concern, not in the sources.
- CSRF token implementation details: framework-specific; SEC-SESS-002 still applies.
