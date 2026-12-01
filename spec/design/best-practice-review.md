# Best-practice review

The architect's list of what a professional application needs, read against the five repositories, the Vercel team Agent ISV and the lab. It serves [R-WS-027](../requirements/workspace.md) and DESIGN-24. The first review is of 2026-12-01.

## Why this page exists

On 2026-12-01 the author found that branch protection, security policies and Dependabot security updates were missing, and that an architect had not named them. Every earlier check answered a request. Nobody owned the question "what would a professional team already have?". This page is that owner: a fixed list of areas, read at the start of each milestone and before anything goes public (R-WS-027).

## The areas

Each area is read at every review. Accessibility is out by the author's decision (2026-12-01).

| Area | What a professional team has |
|---|---|
| Source control | Protected default branch, pull requests, required checks, code owners, no secrets in history |
| Supply chain | Locked dependencies, update bot, advisories fail the build, actions pinned, static analysis, licence check, third-party notices |
| Secrets and accounts | A register of every secret with its holder and rotation steps, scoped tokens with an expiry, two-factor sign-in on every account the project depends on, the domain locked at its registrar |
| Web security | Transport security, headers, a script policy, limits on every public route, safe file handling, a contact for reports (security.txt) |
| AI features | Injection defence, abuse limits, spending ceilings, a kill switch, grading of answers, no visitor text becoming knowledge |
| On-premises applications | Least privilege, TLS, safe defaults, an access decision written down, an upgrade path |
| Data protection | What is kept, for how long, no identifiers by default, a sentence that says so |
| Reliability | Uptime checks, alerts to a person, rollback, a restore that has been tried, a record of platform settings |
| Cost | A budget and an alert on every key, a hard stop where the platform has one |
| Performance | Budgets that fail a build, measured on a phone profile |
| Release process | Versions, notes of change, a validated artefact for each release |
| Documentation | README, security policy, contributing guide, links that work, a runbook for each recurring task |
| Testing | Every requirement has a scenario, every contract has a check, no skipped test |
| Licences | A licence decision per repository, third-party terms recorded |

## Findings of 2026-12-01

Read from the clones, GitHub's settings, Vercel's team Agent ISV and the live response headers of `isvara-next.vercel.app` and `isvara.io`. Severity: high means money or access can be lost without anyone noticing; medium means a professional reviewer would ask; low means polish.

| # | Finding | Severity | What covers it |
|---|---|---|---|
| 1 | No ruleset on `main` in three public repositories, and Dependabot security updates off in all four, though R-WS-026 specifies both | High | R-WS-026 (applied by the build thread of M4) |
| 2 | The isvara fork is private on GitHub's free plan: rulesets and secret scanning are unavailable until it is public, so R-WS-026 cannot be met there before the author's go to publish | Medium | R-WS-025, R-WS-026 (order of work noted in ROADMAP.md) |
| 3 | AI Gateway keys: one key has spent US$373.92 of US$400 with no reset and no alert; four of six budgets have no alert threshold; the only monthly cap is the team's US$200, against a US$50 a month figure for isvara.io (Q-WS-104) | High | R-WS-029 (new) |
| 4 | No uptime check and no alert on isvara.io, the parallel site, the public PCM demo or the public Agent E2: a stopped service, a closed Ask or a reached ceiling tells nobody | High | R-WS-028 (new) |
| 5 | No register of secrets, no rotation steps, no token expiry rule; no record of two-factor sign-in or registrar lock for the accounts and the domain isvara.io depends on | High | R-WS-030 (new), Q-WS-148 |
| 6 | No static analysis (CodeQL is free on public repositories) | Medium | R-WS-031 (new) |
| 7 | No third-party notices: SheetJS (Apache-2.0), IBM Plex (OFL), the upstream adapter's terms (CC BY-NC 4.0 by isvara's dashboard code) with no record in the repository of the permission the author holds | Medium | R-WS-032 (new); the licence choice stays Q-WS-147 |
| 8 | Vercel project settings, environment variable names, domains and firewall rules are in no file; DESIGN-27 says the site redeploys from GitHub, which holds the code only; no restore has been tried | Medium | R-WS-033 (new) |
| 9 | The security baseline table lacks rows for OWASP Top 10 A02, A04, ASVS V4, V7, V12, V13 and LLM03, LLM04, LLM08, LLM09 | Medium | R-WS-027; rows added to [system.md](system.md) |
| 10 | `isvara.io/.well-known/security.txt` answers 404; no one-line statement of what the visitor counter keeps | Low | R-PROTECT-011 in isvara (new) |
| 11 | No release notes or tags for PCM and Agent E2 | Low | Parked: After release 1.0 |
| 12 | Links to Broadcom's pages are checked only inside the site | Low | Parked: After release 1.0 |

## Read and passing

- Response headers of the live site: HSTS two years, `nosniff`, `Referrer-Policy`, `Permissions-Policy`, `frame-ancestors`; the parallel site adds `preload` and `noindex`. The script policy is planned (R-PROTECT-009).
- Workflows: every workflow declares `permissions`; every action is GitHub's own; no `pull_request_target`; no gateway key in a workflow (R-WS-012, [`tools/workflows.py`](../../tools/workflows.py)).
- Secret scanning and push protection are on in the four public repositories.
- Visitor privacy: no cookie, no identifier, one count per country (R-SITE-020, R-SITE-009).
- The lab VM: services run as `pcm` with `NoNewPrivileges` and a read-only file system outside `/var/lib/pcm`; Agent E2 listens on the loopback; TLS at nginx; secrets file readable by root and group `pcm` (DESIGN-9, R-LIVE-037).
- PCM has no sign-in. The author confirmed that the VPN is its access control (ASSUMPTION-9); this review does not reopen it.
- The AI features: R-PROTECT-001 to R-PROTECT-010 cover floods, bots, limits, files, spending ceiling, kill switch, admin pages, links, scripts and headers.

## Order

1. Settings that cost minutes and close real gaps: R-WS-026 settings, R-WS-029 budgets and alerts.
2. Before the first visitor question (M5): R-WS-028 uptime and alerts.
3. Before anything is public or switched over: R-WS-030, R-WS-031, R-WS-032 in M4; R-WS-033 and R-PROTECT-011 in M7.
