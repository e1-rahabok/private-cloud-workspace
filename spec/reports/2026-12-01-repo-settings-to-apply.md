# Repository settings that a cloud session cannot change (2026-12-01)

The session's GitHub proxy refuses every Actions path, every write to rulesets and repository security settings, and the vulnerability-alerts path. E1 clicks these, for each of private-cloud-workspace, agent-e2, private-cloud-manager (rulesets) and all five repositories (the rest).

## 1. Ruleset `protect-main` (workspace, agent-e2, private-cloud-manager)

Settings, Rules, Rulesets, New branch ruleset. Copy PCM-Adapter's ruleset (Settings, Rules, Rulesets, protect-main, "Export ruleset", then "Import a ruleset" on the other repository), or set:

- Name `protect-main`, enforcement Active, target the default branch.
- Bypass list: Repository admin role, always (keeps the same-branch CI flow and the author's direct edits working).
- Rules: restrict deletions; block force pushes; require a pull request with 0 required approvals, merge methods merge, squash, rebase.
- No required status checks (PCM-Adapter has none; adding them would block the same-branch cross-repo flow while a sibling's check is pending).

## 2. Security (all five repositories)

Settings, Advanced Security (Code security):

- Dependabot alerts: Enable.
- Dependabot security updates: Enable (all five read "disabled" today).
- Private vulnerability reporting: Enable (the new SECURITY.md points to it).
- Secret scanning and push protection: already enabled on the four public repositories; read isvara's settings when it is public.

## 3. Actions (all five repositories)

Settings, Actions, General:

- Fork pull request workflows from outside collaborators: "Require approval for first-time contributors who are new to GitHub" at least; "Require approval for all external contributors" is the stricter choice.
- Send secrets to workflows from fork pull requests: off. Send write tokens to fork workflows: off.
- Workflow permissions: "Read repository contents and packages permissions", and leave "Allow GitHub Actions to create and approve pull requests" on only where a workflow opens a pull request (agent-e2 refresh-books, isvara refresh-content and sync).
