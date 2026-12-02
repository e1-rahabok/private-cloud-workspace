# One-time setup so no session asks again

Written 2026-12-01 at the author's order: a session must name every step only the author can do, once, so later sessions never ask. The author wants spec-driven development with automation (the author, 2026-12-01: "I want SDD").

## Actions refused to a cloud session

Each row was met on 2026-12-01. The cause is the platform's rule for a cloud session, not a missing design.

| Action the project needs | Result | Cause |
|---|---|---|
| Create a repository | Refused | The session's GitHub proxy allows only repository paths of attached repositories |
| Rename a repository | Not tried, covered by the next row | Repository settings writes are refused by the proxy |
| Change a repository's visibility | Refused | Repository settings writes are refused by the proxy |
| Rulesets, Dependabot, Actions permissions, secrets of a repository | Not tried: the same rule | Repository settings writes are refused by the proxy |
| Change a Vercel project's Git link | Not possible | The Vercel tools have no field for it; creating a project leaves the old one |
| Fix GitHub billing | Not possible | An account matter of the author's |
| Send a request to GitHub Support | Not possible | A form for the account owner |
| Read a Vercel secret value | Not possible | A variable marked Sensitive is never readable by a session (R-WS-011) |

The session can do the rest: push, branches, pull requests, merges, the checks, Vercel deployments and variables, firewall rules and file work.

## The one-time setup

The settings are applied by a workflow, not by the session, so each change is specified, reviewed and logged. This is the plan; it is built only on the author's word.

1. The author creates a GitHub fine-grained token: github.com, Settings, Developer settings, Fine-grained tokens, Generate. Owner `e1-rahabok`, repositories: the five, expiry 90 days, permissions Administration (read and write), Contents (read and write), Actions (read and write), Secrets (read and write), Metadata (read).
2. The author creates a Vercel token: vercel.com, Account Settings, Tokens, scope Agent ISV, expiry 90 days.
3. The author saves both as secrets of the workspace repository, `ADMIN_GITHUB_TOKEN` and `ADMIN_VERCEL_TOKEN`: github.com/e1-rahabok/private-cloud-workspace, Settings, Secrets and variables, Actions, New repository secret. Store them as secrets of a GitHub environment named `repo-admin` with the author as required reviewer, not as plain repository secrets: a workflow changed on a branch then cannot read them, and every run waits for the author's approval. The `repo-admin` workflow also runs only by manual start from `main`.
4. Claude writes the workflow `repo-admin`, started by hand, that reads a spec file of actions (create, rename, visibility, ruleset, Dependabot, Actions permissions, Vercel Git link) and applies them with those tokens. Each action has a test on a scratch repository first.
5. Claude starts it with a workflow dispatch. Whether the session's proxy allows a dispatch is not yet proven; the first step is a harmless dispatch with no token.

Another way, also unproven: the project's cloud environment holds the token as a network secret (Project settings, Cloud environment, gear, Network secrets). The proxy refusal above may still apply to it.

Risk: a token with Administration rights. It is limited to five repositories and 90 days, only the owner can read the secrets, a pull request from a fork cannot read them, and the workflow runs by hand only. Claude rotates both tokens after release 1.0.

## Steps left to the author after this

None for any milestone, except those the delivery plan names (the Vercel connector permission, the uptime-alert email account, the exam review, the lab session and the milestone reviews). A session that finds a new step asks the architect, who adds it here with its reason before anyone asks the author.
