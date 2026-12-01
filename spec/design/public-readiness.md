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

### private-cloud-workspace

- 1 Secrets: pass (no hit in files or history)
- 2 Personal data: pass; one private-address checker keeps it so. The author's email is on 58 of 170 commits as author
- 3 Third-party material: pass
- 4 Licence: none; pending (Q-WS-147)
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
- 4 Licence: none; pending (Q-WS-147)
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
- 4 Licence: none; pending (Q-WS-147). The upstream licence is settled: the author settled it with the upstream owner (Q-WS-135 in [interview-round-5.md](../author-input/interview-round-5.md); the author again on 2026-12-01). The audit has not read the terms; isvara's dashboard code names them as CC BY-NC 4.0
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
- 4 Licence: none; pending (Q-WS-147)
- 5 Security policy: fail: none
- 6 Branch protection: fail
- 7 Scanning: same
- 8 Workflows: pass
- 9 Documentation: README is 32 lines and has no contributing guide
- 10 Code quality: CI runs the checks

### isvara fork

- 1 Secrets: pass
- 2 Personal data: fail: the bot address in `refresh-content.yml` is a Gmail account the project owns; the author's public email, which the author declared public on 2026-11-30, is in [`OPEN-QUESTIONS.md`](../../OPEN-QUESTIONS.md) and [`spec/requirements/write-to-us.md`](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/write-to-us.md)
- 3 Third-party material: pass (the author's own workbooks)
- 4 Licence: none; pending (Q-WS-147)
- 5 Security policy: fail: none
- 6 Branch protection: not read
- 7 Scanning: not read
- 8 Workflows: `create-issues.yml`, `refresh-content.yml` and `sync-from-original.yml` use secrets and write rights; all are manual or scheduled; comments say "isvara is private", which stops being true
- 9 Documentation: README is 93 lines, no contributing guide; [`ISSUES_TO_CREATE.md`](https://github.com/e1-rahabok/isvara/blob/main/ISSUES_TO_CREATE.md) is an internal note
- 10 Code quality: CI runs lint, typecheck and tests

Commits carrying the author's email as author, in the audit's clones: workspace 58 of 170, agent-e2 51 of 128, PCM-Adapter 51 of 106, private-cloud-manager 58 of 131, isvara 59 of 171. The address is the author's public email (the author, 2026-11-30 and 2026-12-01): it stays in history and in files, nothing is rewritten, and it is not a finding.

Not read: the repositories' Actions settings for fork pull requests and default workflow permissions (the audit session's proxy refused the call), and the fork's security settings.

## Order

1. private-cloud-workspace and private-cloud-manager can be made professional first: both have no secret and no third-party file. They are public already; they lack only a security policy, branch protection and Dependabot security updates.
2. agent-e2 keeps the Broadcom PDFs as an accepted risk, and needs only its security-hygiene fixes.
3. PCM-Adapter needs the emails of upstream authors judged: they are the upstream authors' own file headers, kept from the fork.
4. The isvara fork can go public once its rows pass and the author gives the go.
