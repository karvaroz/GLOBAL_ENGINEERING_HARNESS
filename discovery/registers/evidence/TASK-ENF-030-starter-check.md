# Private Content Check of the Next.js and Supabase Starter

**Task:** TASK-ENF-030 (read-only) · **Date:** 2026-12-30 · **Commit:** `a73a6d3` on `main`, and all 6 commits of the history · **Changed in the starter:** nothing

## Result

**Nothing private was found. The starter can be public** as far as this check can show. Publishing is the owner's decision and cannot be undone: copies may stay after the repository is made private again.

One thing to decide first: the starter has **no licence file**, and `package.json` names none. Without one, others may look at it but have no permission to use it. That does not stop publishing.

## What was checked

| Check | How | Result |
|---|---|---|
| Secrets in the files | Gitleaks 8.28.0 on an export of the commit, values hidden | 0 |
| Secrets in the history | Gitleaks 8.28.0 on all branches, 6 commits | 0 |
| Private keys and signed tokens | Pattern search in all 64 stored file versions | 0. Two test files hold invented strings that look like keys, on purpose |
| Names of other projects on this machine | 27 folder names, searched in all versions and commit messages | 1 name matched: "supabase", which is the product. No private name |
| Email addresses in files | Pattern search, package lock left out | 3 places, all examples: `supabase/config.toml` lines 120 and 257 (comments), and one `example.test` address in the database test |
| Email addresses in commits | Author, committer and messages | One personal address, and the author's name. The address is already in the public history of the harness. The messages have only the tool's no-reply address |
| Paths and user name of this machine | Pattern search | No user name. `AGENTS.md` has 22 lines at this commit with the place of the harness folder, written with `~` |
| Addresses of hosted services, IP addresses, phone numbers | Pattern search | 0 |
| Values in `.env.example` | Kind only, values not shown | A local address and a placeholder |
| Files removed in the past | Paths of the history compared with today | None; 57 files |
| Licences of the packages | Package lock | No package without a licence. The package code is not in the repository |
| Documents | README, deployment, threat model and ADR-0001 read in full | Template text with open `TODO` fields. No customer, price or person |

## What happens when it is published

- Pushing to `main` starts five workflows. CodeQL is meant for public repositories, so it starts to work then. Dependabot then opens pull requests, and the security workflow also runs every week.
- The production deployment starts only by hand. It has no credential yet. Before its first use, the `production` environment needs a required reviewer, as the README says.
- `CODEOWNERS` has placeholders (`@REPLACE-ME/...`). They name no real team, so no review is asked for until they are replaced.
- The commit address becomes visible in this repository too. To avoid that, a new history with a no-reply address would be needed; the address is public elsewhere already.

## Not checked

- Gitleaks here is 8.28.0; the starter's own workflow uses 8.30.1, which runs on the first push.
- A scan finds known patterns only. A secret that looks like ordinary text would be missed.
- Files that git ignores were not looked at, because a push does not publish them.
- Whether the workflows pass on GitHub.

## Second look

An independent reviewer repeated the main checks on 2026-12-30, found nothing private that was missed, and corrected four details, which are included here.
