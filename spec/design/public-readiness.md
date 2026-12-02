# Public readiness of the five repositories

Audit of 2026-12-01, made from clones of each repository and the GitHub settings that were readable. It serves [R-WS-025](../requirements/workspace.md) and [R-WS-026](../requirements/workspace.md). The GitHub settings of checks 6 and 7 wait until after release 1.0 (the author, 2026-12-01; [R-WS-038](../requirements/workspace.md)).

## Visibility

| Repository | Visibility | Note |
|---|---|---|
| private-cloud-workspace | public | |
| agent-e2 | public | |
| PCM-Adapter | public | A fork of vmbro/VCF-Operations-vCommunity. |
| private-cloud-manager | public | |
| isvara | public | Not a fork: a one-commit snapshot of the old fork's `main`, published 2026-12-01. |

## Checks

Each check is read on the full history as well as on `main`. Status words: pass, fail, not read (the setting could not be read from the audit's session).

1. Secrets: a token, key or password in a file or in history.
2. Personal data: email addresses, names, private addresses.
3. Third-party material: a document in the repository that the author does not own and may not redistribute.
4. Licence: a licence file, or the author's decision recorded.
5. Security policy: a security policy file that says how to report.
6. Branch protection: a ruleset on `main`.
7. Scanning: secret scanning, push protection, Dependabot alerts and security updates.
8. Workflows: least permissions, no `pull_request_target`, no secret reachable from a fork.
9. Documentation: README, contributing guide, links that work.
10. Code quality: tests run in CI, a lint or style check, no dead or internal-only files.

## Rows

### private-cloud-workspace

- 1 Secrets: pass (no hit in files or history)
- 2 Personal data: pass; one private-address checker keeps it so. The author's email is on 58 of 170 commits as author
- 3 Third-party material: pass
- 4 Licence: none, by the author's decision (Q-WS-147)
- 5 Security policy: fail: none
- 6 Branch protection: fail: `main` unprotected
- 7 Scanning: secret scanning and push protection on; Dependabot security updates off
- 8 Workflows: pass: read-only permissions, no `pull_request_target`
- 9 Documentation: pass
- 10 Code quality: CI runs the checks

### agent-e2

- 1 Secrets: pass
- 2 Personal data: fail: the author's full name and the nickname in README and knowledge files (intended as the author's byline; the author decides)
- 3 Third-party material: accepted risk. The repository tracks Broadcom's vSphere 9.1 documentation PDF (37 MB) and two Performance Best Practices PDFs, which Broadcom owns. The author decided to keep them (the author, 2026-12-01: "Keep"). The risk is a takedown request from Broadcom; the answer then is to remove them from the tree and ask the author about history.
- 4 Licence: none, by the author's decision (Q-WS-147)
- 5 Security policy: pass
- 6 Branch protection: fail
- 7 Scanning: same
- 8 Workflows: pass; `refresh-books.yml` writes with `contents: write` and is scheduled, not triggered by forks
- 9 Documentation: pass; README opens with a long badge block
- 10 Code quality: CI runs the checks

### PCM-Adapter

- 1 Secrets: pass
- 2 Personal data: fail: work email addresses of upstream authors in the files (domains `broadcom.com`, 36 mentions, and `sentania.net`, 1), kept from the fork; the password strings in `importer.md` are obvious examples
- 3 Third-party material: pass
- 4 Licence: none, by the author's decision (Q-WS-147). The upstream licence is settled: the author answered "settled already. Close this" (Q-WS-135 in [interview-round-5.md](../author-input/interview-round-5.md)) and on 2026-12-01 said it is "settled with the owner". No file shows how it was settled. The audit has not read the terms; isvara's dashboard code names them as CC BY-NC 4.0
- 5 Security policy: pass
- 6 Branch protection: pass: ruleset `protect-main` is active and requires a pull request
- 7 Scanning: same
- 8 Workflows: pass; `badges.yml` writes to its own branch
- 9 Documentation: pass
- 10 Code quality: CI runs the checks

### private-cloud-manager

- 1 Secrets: pass
- 2 Personal data: pass (addresses on the example network and `acme.internal` are fictitious)
- 3 Third-party material: pass (the author's own papers)
- 4 Licence: none, by the author's decision (Q-WS-147)
- 5 Security policy: fail: none
- 6 Branch protection: fail
- 7 Scanning: same
- 8 Workflows: pass
- 9 Documentation: README is 32 lines and has no contributing guide
- 10 Code quality: CI runs the checks

### isvara fork

- 1 Secrets: pass (re-read 2026-12-01: pattern scan of files and all 195 commits finds no token value, key or credential file)
- 2 Personal data: pass (re-read 2026-12-01): the bot address in `refresh-content.yml` is a Gmail account the project owns; the author's public email, which the author declared public on 2026-11-30, is in [`OPEN-QUESTIONS.md`](../../OPEN-QUESTIONS.md) and [`spec/requirements/write-to-us.md`](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/write-to-us.md)
- 3 Third-party material: pass (the author's own workbooks)
- 4 Licence: none, by the author's decision (Q-WS-147)
- 5 Security policy: pass (re-read 2026-12-01): [`SECURITY.md`](../../SECURITY.md) is present
- 6 Branch protection: not read (a repository setting; the session cannot read it)
- 7 Scanning: not read (a repository setting; the session cannot read it)
- 8 Workflows: pass (re-read 2026-12-01): `refresh-content.yml` and `sync-from-original.yml` use secrets and write rights and are manual or scheduled; the pull-request workflow uses no secret; no comment says the repository is private
- 9 Documentation: pass (re-read 2026-12-01): a contributing guide exists and `ISSUES_TO_CREATE.md` is gone
- 10 Code quality: CI runs lint, typecheck and tests

Re-read on 2026-12-01 at the author's word "public", on the fork's `main` and all 405 commits of its 41 branches at the time of the read: no token, key or credential file in files or history; the only email addresses are the author's public one, the project's two bot accounts, VMware's default `administrator@vsphere.local` and test fixtures; the only private-looking addresses are test fixtures; no tracked document except the author's own workbooks; every workflow without `pull_request_target`. Result: no finding. A fork of a private repository cannot go public, so the isvara repository is being moved. Done on 2026-12-01: the old private fork was renamed `isvara-archive` by the author, and a snapshot of `main` was scanned (files and its single commit) with no finding. Planned: the author creates an empty public repository `e1-rahabok/isvara` at github.com/new, because a session cannot create one, and Claude pushes the snapshot, one commit with no history and no old pull requests (the author: "No need to keep history"). The new repository is not a fork, so GitHub allows it public.

Commits carrying the author's email as author, in the audit's clones: workspace 58 of 170, agent-e2 51 of 128, PCM-Adapter 51 of 106, private-cloud-manager 58 of 131, isvara 59 of 171. The address is the author's public email (the author, 2026-11-30 and 2026-12-01): it stays in history and in files, nothing is rewritten, and it is not a finding.

Not read: the repositories' Actions settings for fork pull requests and default workflow permissions (the audit session's proxy refused the call), and the fork's security settings.

## Order

1. private-cloud-workspace and private-cloud-manager can be made professional first: both have no secret and no third-party file. They are public already; they lack only a security policy, branch protection and Dependabot security updates.
2. agent-e2 keeps the Broadcom PDFs as an accepted risk, and needs only its security-hygiene fixes.
3. PCM-Adapter needs the emails of upstream authors judged: they are the upstream authors' own file headers, kept from the fork.
4. The isvara fork can go public: its rows pass, the author gave the go on 2026-12-01, and the author clicks the visibility change because a session cannot.

## Settings to apply

Deferred by the author on 2026-12-01 until after release 1.0 (R-WS-038). The commands stay here for then.

The author said on 2026-12-01 to decide what makes sense. Each setting is applied to every public repository of the five, and read back with the command beside it. `OWNER/REPO` is the repository.

- Ruleset `protect-main`: create it with `gh api -X POST repos/OWNER/REPO/rulesets --input protect-main.json`, where the file holds exactly:

```json
{
  "name": "protect-main",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "bypass_actors": [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}],
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0,
      "dismiss_stale_reviews_on_push": false,
      "require_code_owner_review": false,
      "require_last_push_approval": false,
      "required_review_thread_resolution": false,
      "allowed_merge_methods": ["merge", "squash", "rebase"]
    }}
  ]
}
```

  The body is PCM-Adapter's existing ruleset, read on 2026-12-01 (the extra field `require_extra_approval_for_unattributed_changes` is left out; it is not needed). Read back: `gh api repos/OWNER/REPO/rulesets`, then the ruleset by its id. Why a ruleset and not classic branch protection: PCM-Adapter has one already, and one mechanism is easier to audit. Why no required check: the cross-repo checks can fail on one pull request until its sibling merges (R-WS-024), so a required check could block both.
- The weekly sync of the isvara fork pushes straight to `main` (`sync-from-original.yml`, with the secret `UPSTREAM_SYNC_TOKEN`). Decision: keep the direct push. The token belongs to the repository's owner, whose admin role bypasses the ruleset, so the sync keeps working, and the run already fails when the two branches conflict, so a person sees a conflict. A pull request instead would need a person to merge it every week and would stop the sync when nobody does. After the ruleset is applied to the fork, the build thread runs the workflow once with `gh workflow run` and reads that it passes; if the ruleset refuses the push, the build thread reports it to the architect, and the fallback is a sync that opens a pull request. No other workflow of the five repositories pushes to a default branch: the others push their own branches or open pull requests.
- Dependabot alerts: `gh api -X PUT repos/OWNER/REPO/vulnerability-alerts`; read back with `gh api repos/OWNER/REPO/vulnerability-alerts` (status 204).
- Dependabot security updates: `gh api -X PUT repos/OWNER/REPO/automated-security-fixes`; read back with `gh api repos/OWNER/REPO/automated-security-fixes`.
- Private vulnerability reporting: `gh api -X PUT repos/OWNER/REPO/private-vulnerability-reporting`; read back with `gh api repos/OWNER/REPO/private-vulnerability-reporting`.
- Actions token rights: `gh api -X PUT repos/OWNER/REPO/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false`; read back with the same path.
- Fork pull requests: `gh api -X PUT repos/OWNER/REPO/actions/permissions/fork-pr-contributor-approval -f approval_policy=all_external_contributors`; read back with the same path. Why: a stranger's pull request can run workflows, so the author sees it before it runs.
- The isvara fork is set the same way when it is made public, and not before. Visibility changes only on the author's go (R-WS-025).

Not run by the audit: the audit's session had no non-admin account and its proxy refused the Actions settings calls, so the refusal of a direct push by a non-admin, and the Actions token rights and fork-approval settings, were never exercised or read. Each is written as a requirement and a scenario for QA's session to run, with the commands above. The ruleset body is taken from PCM-Adapter's live ruleset; none was applied by the audit.
