# Second SCA Source (Dependency-Check, OSV-Scanner) — Approval Pack

**Prepared:** 2026-11-18 · **Input:** owner's question on OWASP Dependency-Check, widened to Node.js and PHP · **Decision ID if approved:** D-67 · **Approver:** Karina Vargas Rios · **Outcome:** approved on 2026-11-18 (decision-log D-67) and applied; pilot go-ahead given

Nothing is changed in `kb/` yet. Every fact below was checked on 2026-11-18 at the URL shown, or is marked "not verified".

## 1. What the harness already does

- SEC-SUPPLY-001 and -002 require a dependency vulnerability review before merge; CHK-DEPS-VULN (K100) enforces -002, report-only in both columns, with "needs a second repository before any mode change".
- K111 makes `npm audit` (Node.js) and `composer audit` (PHP) the stack-native gate; Trivy is limited to licences and images, Dependabot only monitors (D-65: one job per tool).
- SEC-SUPPLY-005 already requires lockfiles, so both tools below read the files the harness already commits.

## 2. Evidence

| Fact | Dependency-Check | OSV-Scanner |
|---|---|---|
| Version | v13.0.0 (github.com/dependency-check/DependencyCheck/releases/latest). Release year not shown on the page | v2.7.1, 2026-11-09 (api.github.com/repos/google/osv-scanner/releases/latest) |
| Licence, cost | Apache-2.0 (repository README); no price stated, treated as free | Apache-2.0 (github.com/google/osv-scanner); no price stated |
| Runtime | README: Java 11 minimum (summarised from the page, which also says Java 25 to build; treat as **not verified**); .NET 8 for the Assembly analyzer (dependency-check.github.io/DependencyCheck/analyzers/index.html) | Go CLI; minimum Go and install steps **not verified** |
| Data source | NVD (CPE matching); `--nvdApiKey` supported, key lowers the call delay from 8000 ms to 3500 ms; mirror via `--nvdDatafeed`; README: key "strongly recommended", shared CI can get 403s; 12.1.0+ mandatory for the NVD API (dependency-check-cli/arguments.html; README) | OSV.dev API (README); also deps.dev and registries (README). Which advisories OSV.dev holds for npm and Packagist: **not verified** |
| Java / .NET | Jar, Central, MS Build, Nuget, Nuspec, Assembly analyzers; PE experimental (analyzers/index.html) | Maven (`pom.xml` marked with an asterisk, meaning not stated as stable), NuGet listed (README; supported-languages-and-lockfiles) |
| npm | Node Audit analyzer, not experimental, on by default; it submits `package-lock.json` to the **npm Audit API** and needs Internet (analyzers/node-audit-analyzer.html). So on Node.js it largely repeats `npm audit` | `package-lock.json` supported, not marked experimental (google.github.io/osv-scanner/supported-languages-and-lockfiles/) |
| Composer | Composer Lock analyzer is **experimental**; the page says more testing is needed for false-positive and false-negative rates (analyzers/composer-lock.html). How it finds vulnerabilities: not verified | `composer.lock` supported, not marked experimental (same URL as above) |
| Data leaving the machine | Node: the lockfile goes to the npm Audit API (above). NVD updates download data. Other analyzers (OSS Index needs credentials, else disabled): README. Nothing else verified | Which data goes to OSV.dev: **not verified** (usage and home pages do not say). `--offline-vulnerabilities` with `--download-offline-databases` scans against a local database (google.github.io/osv-scanner/usage/) |
| False positives | Suppression XML by hash, packageUrl, gav, path, CPE, CVE or CVSS threshold; notes; `until` expiry (general/suppression.html) | `osv-scanner.toml`, `[[IgnoredVulns]]` with `id`, optional `reason` and `effectiveUntil`; aliases ignored too; per directory (google.github.io/osv-scanner/configuration/) |
| CI | Maven and Gradle plugins, CLI zip or Homebrew, Ant, Jenkins, Docker (README). Official GitHub Action: not on the page, **not verified** | CLI in any pipeline; `--format json`, `--output-file` (usage). A GitHub Action page exists; details and exit codes **not verified** |

## 3. Proposed K111 rows (Security table, after Composer Audit)

Recommendation: OSV-Scanner is the default second source. Reasons: `package-lock.json` and `composer.lock` are both non-experimental there, a single binary needs no Java, NVD download or API key, and it adds no second copy of the npm audit result. Dependency-Check is the optional one: primary for Java and .NET, and a Node.js or PHP second source only where its limits are accepted (Composer analyzer experimental, NVD key and Java needed).

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| Dependency audit, second source | OSV-Scanner | Any with a lockfile (Node.js, PHP, Java, .NET) | **Optional**; report-only second source beside `npm audit` / `composer audit`, which stay the blocking gate; never gates a merge (D-65) | Apache-2.0, free (verified 2026-11-18, github.com/google/osv-scanner). Data sent to OSV.dev not verified | D08 §8 |
| Dependency audit, SCA | OWASP Dependency-Check | Java (Maven, Gradle), .NET; Node.js and PHP only as a second source | **Optional**; primary where no stack-native audit exists; report-only for Node.js and PHP. Composer analyzer is experimental; Node Audit repeats `npm audit` | Apache-2.0, free (verified 2026-11-18, github.com/dependency-check/DependencyCheck). NVD API key strongly recommended | D08 §8 |

**Running it (CHK-DEPS-VULN, no new check):** the tool is a second source feeding the same check, report-only, so CHK-DEPS-VULN keeps SEC-SUPPLY-002 and mode "Report-only". Findings are keyed by advisory ID (GHSA, CVE, aliases); an ID already reported by `npm audit` or `composer audit` counts once, and only unmatched IDs are "new". New findings are triaged TP/FP as in pilot 4 and suppressed only through the tool's ignore file with a reason and expiry. K100's note gains one sentence (K100 PATCH).

**Pilot (one-off, read-only):** run OSV-Scanner over the lockfiles of the owner's current repositories (harness pilot repositories and application repositories, listed in no KB file), compare with `npm audit` and `composer audit`, and record in the KB only anonymised counts: new findings, duplicates, false positives. Project details stay in private notes outside the repository. No mode change from it alone.

**Decision (D-67):**
- Rows and CHK-DEPS-VULN wording: ☑ Approve all ☐ Approve the recommended tool only (OSV-Scanner) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-67, "approve all, run pilot").
- Pilot go-ahead, asked at run time: ☑ Run now ☐ Ask me later ☐ No pilot — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-67, "approve all, run pilot").

## 4. Version effect

K111 1.2.0 → 1.3.0 (MINOR: two optional rows). K100 2.3.0 → 2.3.1 (PATCH: CHK-DEPS-VULN note only). With "recommended tool only", one row is added and the effect is the same.

## 5. Not proposed

- No new rule and no new check; no change to SEC-SUPPLY-001, -002 or -005, or to CHK-DEPS-VULN's mode.
- No change to the `npm audit` / `composer audit` gates; `critical` still blocks only through them.
- No SBOM, licence or container role for either tool (Trivy and `npm sbom` keep those).
- No repository names or finding details in the KB.
