# One-time setup so no session asks again

A session never asks the author for a repository or Vercel setting: a session on the author's laptop applies it. The author wants spec-driven development with automation (the author, 2026-12-01: "I want SDD").

## Laptop sessions and cloud sessions

- A cloud session cannot create, rename or change the visibility of a repository, and cannot change a repository's rulesets, Dependabot, Actions permissions or secrets: its GitHub proxy refuses repository settings writes.
- A cloud session cannot change a Vercel project's Git link, fix GitHub billing, send a request to GitHub Support, or read a Vercel variable marked Sensitive (R-WS-011).
- Hand each of these to a laptop session. It needs no token, no workflow and no click of the author.

## Done from the author's laptop (2026-12-02)

A Claude session on the author's laptop (Remote Control) has the GitHub CLI signed in as e1-rahabok, with the scopes gist, project, read:org, repo and workflow. A laptop session applies the settings directly. The Vercel command line is not installed there and is not needed: the Vercel connector covers the team Agent ISV.

Applied to private-cloud-manager, agent-e2, PCM-Adapter, private-cloud-workspace and isvara, and read back:

- Ruleset `protect-main`: `gh api -X POST repos/e1-rahabok/<repo>/rulesets --input protect-main.json`, the file exported from PCM-Adapter's ruleset.
- Dependabot alerts: `gh api -X PUT repos/e1-rahabok/<repo>/vulnerability-alerts`.
- Dependabot security updates: `gh api -X PATCH repos/e1-rahabok/<repo> -f 'security_and_analysis[dependabot_security_updates][status]=enabled'`.
- Private vulnerability reporting: `gh api -X PUT repos/e1-rahabok/<repo>/private-vulnerability-reporting`.
- Workflow permissions: `gh api -X PUT repos/e1-rahabok/<repo>/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=<true or false>`. Use true for agent-e2 and isvara only.
- Fork pull request approval: all five already read "first-time contributors". Set it with `gh api -X PUT repos/e1-rahabok/<repo>/actions/permissions/fork-pr-contributor-approval -f approval_policy=first_time_contributors`.
- Actions secret: `gh secret set <NAME> --repo e1-rahabok/<repo>`, with the value read from a file in `$HOME\.secrets\`, never typed in chat.
- Create, rename, visibility: `gh repo create`, `gh repo rename`, `gh repo edit --visibility <public or private> --accept-visibility-change-consequences`.

The laptop's permission mode must allow `gh api` writes: the rule `PowerShell(gh api:*)` in the laptop's Claude settings. A session that finds it blocked asks the architect to tell the author this one line, once.

Nothing is left for the author here: agent-e2 and private-cloud-workspace are public, so the isvara weekly refresh reads them with the default token and the secret `AGENT_E2_READ_TOKEN` is gone (isvara pull request 17).

## Steps left to the author after this

None for any milestone, except those the delivery plan names (the Vercel connector permission, the uptime-alert email account, the exam review, the lab session and the milestone reviews). A session that finds a new step asks the architect, who adds it here with its reason before anyone asks the author.
