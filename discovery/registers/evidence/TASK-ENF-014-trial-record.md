# TASK-ENF-014: trial conventions record for the starter

**Made:** 2026-12-30, in a temporary copy of `nextjs-supabase-starter` (K111) at a73a6d3. The starter itself was not changed. The owner has not approved this record; it is a test of the format and the check, and a draft for step 4 of the design.

## Result

| Test | Result |
|---|---|
| The record against `conventions.schema.json` | Valid |
| CHK-CONVENTIONS-RECORD | WARN, as expected: "its approval is not among the approval records read here". Nothing else |
| A command misspelled (`typechek`) | FAIL: "types, item 1: check names a command that no manifest of the project defines" |
| A link to a document that does not exist | FAIL: "dependencies, item 2: the linked document is not a file of the project" |
| `check` left out in two entries | FAIL, both named: "components, item 1: no check; imports, item 2: no check" |
| Trigger `several-languages` with one language | Not raised |
| The same with two languages in the record, or with a folder `src/messages/` | Raised, with UX-I18N-004 and 005 |

## What the trial showed

- All 13 topics could be answered: 12 with conventions, one as NOT_APPLICABLE. 16 of 18 conventions come from the code, two from the profile K065 (components and import cycles), because the starter has nothing there yet.
- Only 3 of 18 have a command as their check. The other 15 are "review": each review gets those questions for the files it changes.
- The starter has no written error strategy (BE-ENG-002), no logger and no check for import cycles. Its first real application needs the owner's choice there.
- One inspection of 57 files was enough. It does not show the cost for a large existing project.
- The program could not have noticed a wrong description: that needs the reviewer's comparison of three entries with the code (CQ-CONV-001).

## The record

```json
{
  "version": 1,
  "approval_id": "NONE-TRIAL-ONLY",
  "topics": {
    "folders": [
      {"convention": "Application code is in src/: app/ for routes and the files Next.js names, server/ for code that never reaches the browser, lib/ for code that both sides may use, types/ for generated types. supabase/ holds migrations and database tests, tests/ the end-to-end tests, scripts/ the build checks", "paths": ["src/**", "supabase/**", "tests/**", "scripts/**"], "source": "code", "evidence": "All 57 tracked files; outside these folders there are only configuration, eslint-rules/ and docs/", "check": "review"},
      {"convention": "File names are lower-kebab case, except names that Next.js, Supabase or a tool fixes", "paths": ["src/**", "scripts/**", "eslint-rules/**"], "source": "code", "evidence": "Every file name under these folders", "check": "review"}
    ],
    "naming": [
      {"convention": "Functions and variables are camelCase, types and components PascalCase, constants of the environment UPPER_CASE; code, comments and documents are in English", "paths": ["src/**", "scripts/**"], "source": "code", "evidence": "src/lib/env.ts, src/app/layout.tsx, src/server/supabase/server.ts", "check": "review"},
      {"convention": "Tables are plural and snake_case; keys are id, foreign keys end in _id, moments end in _at", "paths": ["supabase/migrations/**"], "source": "code", "evidence": "public.example_items, the only table", "check": "review"}
    ],
    "modules": {"not_applicable": "One module (ARC-DES-013)"},
    "components": [
      {"convention": "A component used by one route stays beside it, in a folder _components. It moves to src/components/ when a second route uses it", "paths": ["src/**"], "source": "profile", "check": "review"}
    ],
    "layers": [
      {"convention": "Every file in src/server/ imports server-only; client files and src/lib/ never import from it", "paths": ["src/**"], "source": "code", "evidence": "eslint-rules/server-boundary.mjs; both files in src/server/", "check": "lint"}
    ],
    "imports": [
      {"convention": "The alias @/ across folders, relative paths within a folder", "paths": ["src/**"], "source": "code", "evidence": "src/server/supabase/server.ts imports @/lib/env", "check": "review"},
      {"convention": "No import cycles", "paths": ["src/**"], "source": "profile", "check": "review"}
    ],
    "errors": [
      {"convention": "Invalid settings stop the server at start, with the names of the variables and never their values. An error caught on purpose has a comment that says why", "paths": ["src/**"], "source": "code", "evidence": "src/instrumentation.ts, src/lib/env.ts, src/server/supabase/server.ts", "check": "review"}
    ],
    "logging": [
      {"convention": "The application writes no log yet. The first feature that needs one adds a logger under OBS-MON-008; console calls are not used", "paths": ["src/**"], "source": "code", "evidence": "No console call under src/", "check": "review"}
    ],
    "configuration": [
      {"convention": "Only src/lib/env.ts reads public settings from process.env, and checks them. NEXT_RUNTIME, a value of the framework, may be read elsewhere", "paths": ["src/**"], "source": "code", "evidence": "Three uses of process.env, one of them NEXT_RUNTIME in src/instrumentation.ts", "check": "review"}
    ],
    "types": [
      {"convention": "TypeScript strict, with noUncheckedIndexedAccess", "paths": ["**/*.ts", "**/*.tsx"], "source": "code", "evidence": "tsconfig.json", "check": "typecheck"},
      {"convention": "No explicit any", "paths": ["**/*.ts", "**/*.tsx"], "source": "code", "evidence": "eslint.config.mjs, as an error", "check": "lint"}
    ],
    "tests": [
      {"convention": "Unit tests sit beside the file they test, as name.test.ts", "paths": ["src/**", "scripts/**", "eslint-rules/**"], "source": "code", "evidence": "All 5 unit tests", "check": "review"},
      {"convention": "End-to-end tests are in tests/e2e/ as name.spec.ts; database tests in supabase/tests/database/ as name.test.sql", "paths": ["tests/**", "supabase/tests/**"], "source": "code", "evidence": "home.spec.ts, rls_baseline.test.sql", "check": "review"}
    ],
    "documentation": [
      {"convention": "Documents live in docs/ in the layout of DOC-ENG-001; a comment says why, and names the rule where one applies", "paths": ["docs/**", "src/**"], "source": "code", "evidence": "Three documents; comments in src/lib/env.ts and the migration", "check": "review"}
    ],
    "dependencies": [
      {"convention": "npm with exact versions and a lock file", "paths": ["package.json"], "source": "code", "evidence": "save-exact in .npmrc; 22 of 22 versions are exact", "check": "review"},
      {"link": "README.md", "paths": ["package.json"], "source": "code", "evidence": "The tool matrix gives each tool its job", "check": "review"}
    ]
  },
  "locale": [{"paths": ["src/**"], "default_language": "en", "languages": ["en"], "display_time_zone": "user", "currencies": []}]
}
```
