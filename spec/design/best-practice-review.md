# Best-practice review

The architect's list of what a professional application needs, read against the five repositories, the Vercel team Agent ISV and the lab. It serves [R-WS-027](../requirements/workspace.md) and DESIGN-24. The first review is of 2026-12-01.

## Reason for the list

On 2026-12-01 the author found that branch protection, security policies and Dependabot security updates were missing, and that no architect had named them. Every earlier check answered a request. Nobody owned the question of what a professional team already has. This page is that owner: a fixed list of areas, read at the start of each milestone and before anything goes public (R-WS-027).

## Scope of the review

- The architect specifies and checks what the project controls: the repositories, the workflows, the Vercel projects, the lab VM and the secrets they hold.
- What sits outside the project, such as the owner's account settings and the registrar, goes once on an owner checklist, as in [secrets-register.md](secrets-register.md). It is never a question to the author and never blocks work.
- Decided by the author on 2026-12-01: "You need to secure what you can control and check."

## Areas

Each area is read at every review. Accessibility is out, by the author's decision of 2026-12-01.

- **Source control:** protected default branch, pull requests, code owners, no secrets in history.
- **Supply chain:** locked dependencies, update bot, advisories fail the build, static analysis, licence check, third-party notices.
- **Secrets:** a register with rotation steps, scoped tokens with expiry, no secret in git. The owner's own account settings go on an owner checklist.
- **Web security:** transport security, headers, a script policy, limits on public routes, safe files, security.txt.
- **AI features:** injection defence, abuse limits, spending ceiling, kill switch, graded answers, no visitor text becoming knowledge.
- **On-premises applications:** least privilege, TLS, safe defaults, a written access decision, an upgrade path.
- **Data protection:** what is kept and for how long, no identifiers by default, a sentence that says so.
- **Reliability:** uptime checks, alerts to a person, rollback, a tried restore, a record of platform settings.
- **Cost:** a budget and an alert on every key, a hard stop where the platform has one.
- **Performance:** budgets that fail a build, measured on a phone profile.
- **Release process:** versions, notes of change, a validated artefact for each release.
- **Documentation:** README, security policy, contributing guide, working links, a runbook for each recurring task.
- **Testing:** a scenario for every requirement, a check for every contract, no skipped test.
- **Licences:** a decision per repository, third-party terms recorded.

## Findings of 2026-12-01

Read from the clones, GitHub's settings, Vercel's team Agent ISV and the live response headers of `isvara-next.vercel.app` and `isvara.io`. High means money or access can be lost unnoticed; medium means a professional reviewer would ask; low means polish.

- **1. High.** No ruleset on `main` in three public repositories; Dependabot security updates off in all four. R-WS-038 specifies both. Covered by: R-WS-038. The author deferred it until after release 1.0 on 2026-12-01 and accepted the gap.
- **2. Medium.** Closed on 2026-12-01: isvara is public, so rulesets and secret scanning are available. Covered by: R-WS-025, R-WS-038.
- **3. High.** One gateway key spent US$373.92 of US$400 with no reset or alert. Three of six budgets have no alert and three alert only at 100%. The only monthly cap is the team's US$200, against US$50 meant for isvara.io (Q-WS-104). Covered by: R-WS-029, after release 1.0 (the author, 2026-12-02).
- **4. High.** No uptime check or alert on isvara.io, the parallel site, the public PCM demo or the public Agent E2. Covered by: R-WS-028, M5.
- **5. High.** No register of secrets, no rotation steps, no token expiry rule. Covered by: R-WS-030, after release 1.0 (the register file exists; rotation steps and expiry remain).
- **6. Medium.** No static analysis. CodeQL is free on public repositories. Covered by: R-WS-031, M4.
- **7. Medium.** No third-party notices: SheetJS, IBM Plex, and the upstream adapter's terms with no record of the author's permission. Covered by: R-WS-032, M4; no licence file, by the author's decision (Q-WS-147).
- **8. Medium.** Vercel settings, variable names, domains and firewall rules are in no file, and no restore has been tried. Covered by: R-WS-033, after release 1.0.
- **9. Medium.** The security baseline lacked rows for Top 10 A02 and A04, ASVS V4, V7, V12, V13, and LLM03, LLM04, LLM08, LLM09. Covered by: R-WS-027; rows added to [system.md](system.md).
- **10. Low.** `security.txt` answers 404, and no sentence says what the visitor counter keeps. Covered by: R-PROTECT-011 in isvara, M7.
- **11. Low.** No release notes or tags for PCM and Agent E2. Covered by: Parked: after release 1.0.
- **12. Low.** Links to Broadcom's pages are checked only inside the site. Covered by: Parked: after release 1.0.

## Read and passing

- Response headers of the live site: HSTS for two years, `nosniff`, `Referrer-Policy`, `Permissions-Policy`, `frame-ancestors`. The parallel site adds `preload` and `noindex`. The script policy is planned (R-PROTECT-009).
- Workflows: every workflow declares `permissions`, every action is GitHub's own, none uses `pull_request_target`, none holds the gateway key (R-WS-012).
- Secret scanning and push protection are on in the four public repositories.
- Visitor privacy: no cookie, no identifier, one count per country (R-SITE-020, R-SITE-009).
- The lab VM: services run as `pcm` with `NoNewPrivileges` and a read-only file system outside `/var/lib/pcm`, Agent E2 listens on the loopback, TLS ends at nginx (DESIGN-9, R-LIVE-037).
- PCM has no sign-in. The author confirmed that the VPN is its access control (ASSUMPTION-9). This review does not reopen it.
- The AI features: R-PROTECT-001 to R-PROTECT-010 cover floods, bots, limits, files, the spending ceiling, the kill switch, admin pages, links, scripts and headers.

## Order

- First: settings that cost minutes and close real gaps, R-WS-038 (after release 1.0, the author, 2026-12-01) and R-WS-029 (after release 1.0, the author, 2026-12-02).
- Before the first visitor question (M5): R-WS-028.
- In M4: R-WS-031, R-WS-032. In M7: R-PROTECT-011. After release 1.0: R-WS-030 and R-WS-033.
