# Public readiness of the five repositories

Audit of 2026-12-01, made from clones of each repository and the GitHub settings that were readable. It serves [R-WS-025](../requirements/workspace.md) and [R-WS-026](../requirements/workspace.md).

## Visibility

| Repository | Visibility | Note |
|---|---|---|
| private-cloud-workspace | public | |
| agent-e2 | public | |
| PCM-Adapter | public | A fork of vmbro/VCF-Operations-vCommunity. |
| private-cloud-manager | public | |
| isvara (the fork) | private | A fork of agent-isv/isvara, which stays private (the author, 2026-12-01). The author wants the fork public. |

## Checks

Each check is read on the full history as well as on `main`. Status words: pass, fail, not read (the setting could not be read from the audit's session).

1. Secrets: a token, key or password in a file or in history.
2. Personal data: email addresses, names, private addresses.
3. Third-party material: a document in the repository that the author does not own and may not redistribute.
4. Licence: a licence file, or the author's pending decision recorded.
5. Security policy: a security policy file that says how to report.
6. Branch protection: a ruleset on `main`.
7. Scanning: secret scanning, push protection, Dependabot alerts and security updates.
8. Workflows: least permissions, no `pull_request_target`, no secret reachable from a fork.
9. Documentation: README, contributing guide, links that work.
10. Code quality: tests run in CI, a lint or style check, no dead or internal-only files.

## Rows

| Check | workspace | agent-e2 | PCM-Adapter | private-cloud-manager | isvara fork |
|---|---|---|---|---|---|
| 1 Secrets | pass (no hit in files or history) | pass | pass | pass | pass |
| 2 Personal data | pass; one private-address checker keeps it so | fail: the author's full name and the nickname in README and knowledge files (intended as the author's byline; the author decides) | fail: upstream authors' Broadcom work emails in the files, kept from the fork; a test password string in `importer.md` is an obvious example | pass (addresses on the example network and `acme.internal` are fictitious) | fail: the author's personal email in a workflow, an example address in a doc, and a bot email in `refresh-content.yml` |
| 3 Third-party material | pass | **fail: tracks Broadcom's vSphere 9.1 documentation PDF (37 MB) and two Performance Best Practices PDFs; also the author's Word and Excel sources** | pass | pass (the author's own papers) | pass (the author's own workbooks) |
| 4 Licence | none; pending (Q-WS-146) | none; pending | none, and the upstream licence is not read; pending | none; pending | none; pending |
| 5 Security policy | fail: none | pass | pass | fail: none | fail: none |
| 6 Branch protection | fail: `main` unprotected | fail | fail (one ruleset exists, not read) | fail | not read |
| 7 Scanning | secret scanning and push protection on; Dependabot security updates off | same | same | same | not read |
| 8 Workflows | pass: read-only permissions, no `pull_request_target` | pass; `refresh-books.yml` writes with `contents: write` and is scheduled, not triggered by forks | pass; `badges.yml` writes to its own branch | pass | `create-issues.yml`, `refresh-content.yml` and `sync-from-original.yml` use secrets and write rights; all are manual or scheduled; comments say "isvara is private", which stops being true |
| 9 Documentation | pass | pass; README opens with a long badge block | pass | README is 32 lines and has no contributing guide | README is 93 lines, no contributing guide; [`ISSUES_TO_CREATE.md`](https://github.com/e1-rahabok/isvara/blob/main/ISSUES_TO_CREATE.md) is an internal note |
| 10 Code quality | CI runs the checks | CI runs the checks | CI runs the checks | CI runs the checks | CI runs lint, typecheck and tests |

Not read: the repositories' Actions settings for fork pull requests and default workflow permissions (the audit session's proxy refused the call), and the fork's security settings.

## Order

1. private-cloud-workspace and private-cloud-manager can be made professional first: both have no secret and no third-party file. They are public already; they lack only a security policy, branch protection and Dependabot security updates.
2. agent-e2 first needs the Broadcom PDFs out of the tree and out of history (Q-WS-146), because they are public now.
3. PCM-Adapter needs the upstream licence read and the emails of upstream authors judged (Q-WS-146).
4. The isvara fork can go public once its rows pass and the author gives the go.
