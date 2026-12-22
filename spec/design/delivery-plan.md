# Delivery plan for M5 to M9

Written 2026-12-01 at the author's order: plan the remaining milestones ahead, so no milestone stops at a blocker the architect could have named. Each blocker says who clears it. Everything the author must do is in one list.

## The author's one list

Do these in this order. Each has a deadline: the milestone that stops without it.

| # | Step | Needed by |
|---|------|-----------|
| 1 | Choose how isvara's CI runs without payment | Now: no isvara pull request can merge |
| 2 | Allow the Vercel connector's create-deployment and cancel-deployment | M4 store write of the books and figures |
| 3 | Decided: uptime alerts come by GitHub issue email, no sender account | M5 uptime line |
| 4 | Review the quiz questions | M6 review |
| 5 | Run one lab session, packet counters on | M8 live part |
| 6 | Review M3.6 to M9, the switch-over approval included, in one batch | End of each milestone |

Steps:

- Step 1: the author will not pay GitHub, so the plan has no paid option. Options and the recommendation are in section Actions without payment. The author answers one word: public, wait or laptop.
- Step 2: the books' and figures' store write is a session's job, after the author's go, from the Word files already in the project's files (DEPENDENCY-10, R-DEPLOY-005, T-CONTENT-007a); the author uploads nothing by hand. The permission is the one in [settled-answers.md](settled-answers.md), section on the store write: open https://claude.ai/customize/connectors, the Vercel connector, set `create_deployment` and `cancel_deployment` to Allowed. A dry run comes first and writes nothing. The prompt in the thread is answered once in each thread that writes.
- Step 3: decided. The outside check is a scheduled GitHub workflow that opens an issue assigned to the author when a service stops, and GitHub sends the email (R-WS-028). The author creates no account and gives no key. Cost: none.
- Step 4: each question has a page in isvara's review folder when M6 is built. Mark each as right, wrong or unclear (DEPENDENCY-5).
- Step 5: laptop, VPN to the lab. Q-WS-85 is decided: the adapter reports state 3 first, and Claude turns the two packet counters on in the lab policy only after the author approves, because it changes the lab (settled-answers.md). The author's approval is the step.
- Step 6: from each milestone's review page. M7's review page carries the switch-over approval after the side-by-side look (CONSTRAINT-10, DEPENDENCY-6), so it is one ask.

Already given and needed no more: the go for the public Agent E2 host (2026-12-01, "go"; idle-to-zero is the setting; the real cost is checked after the first deploy and reported).

## Actions without payment

The author will not pay GitHub (the author, 2026-12-01: "I don't want to pay GitHub as I have no money."). The failure is "recent account payments have failed or your spending limit needs to be increased". Options:

| Option | What it does | Cost and risk |
|--------|--------------|---------------|
| Free minutes reset | Wait for the monthly reset of free minutes | No cost; date unknown; the failed payment may keep the block |
| Make isvara public | Public repositories run Actions free | No cost; needs the public-readiness audit first |
| Vercel checks | Build and tests run on each Vercel deploy; merges rely on that | Not chosen; pros and cons below |
| Laptop runner | Run the jobs on the author's laptop | No cost; checks stop when the laptop is off |

- Vercel checks, pros: no GitHub minutes; the build already runs there. Cons: Vercel's build runs only the build, so lint, the cross-repo checks, the roadmap ledger and the page tests against the built site have no home; the Hobby and Pro limits on build minutes count against the author's Vercel bill; a merge rule that relies on a deploy changes the method (CLAUDE.md: never merge while checks are pending or failing), and needs the author's yes. Verdict: not recommended, because public isvara gives the same checks at no cost.
- Recommendation: make isvara public, by the move below, after the audit. The author already asked for it (M9: the source is isvara, which the author said to make public). It removes the cost for good and needs no waiting.
- Claude runs the audit in the first no-CI slot: secrets scan, private addresses, licence of third-party files, the best-practice list. The author's word makes it public.
- Until then, the free-minutes reset may unblock earlier; Claude re-runs failed jobs after each date the author names.
- The other repositories' checks ran on 2026-12-01 (workspace pull request 245). If one stops, the same options apply.

## Moving isvara to a new public repository

The author rejected GitHub Support's detach (2026-12-01: "It will takes days as human needs to review") and then said the history is not needed (2026-12-01: "Why not just delete the old PR links? No need to keep history"). So the new public repository starts from a clean snapshot of `main`: one commit, no history, no old pull requests.

Plan, in order:

1. The author renames the old repository to `isvara-archive`. It stays private and unchanged as the archive, until the new repository is verified. It is never made public.
2. The author creates `e1-rahabok/isvara` as an empty public repository at github.com/new, with no README, no `.gitignore` and no licence, because a session cannot create a repository. Claude attaches it and pushes the files of `main` as one commit. No other branch and no history go in.
3. Before the first push, Claude runs the secrets and personal-data scan on the snapshot's files and on its one commit, and does not push if anything is found.
4. The new repository is not a fork, so GitHub allows it public. No second click is needed.
5. Claude reconnects the Vercel project `isvara-next` to the new repository and checks that the preview builds. If the connector cannot, the author does it in Vercel, Settings, Git.
6. Claude opens the pull requests still open (the Ask protections, Write to us and the requirement split) again in the new repository from their branches' diffs against the snapshot, with their bodies. QA tests each new pull request on its diff.
7. Claude removes the links to old isvara pull requests from the five repositories, in one specification pull request with a check that none remains. A ticked roadmap line that carried such a QA link gets `QA: passed before the repository reset of 2026-12-01`, which says QA passed and the link went with the old repository; it claims no waiver, and the status check accepts this exact note. Mentions such as "specified in isvara#91" lose the link and keep the sentence. Links to files on `main` stay valid.
8. When the author has seen the new repository and the preview, Claude tells the author the archive can be deleted. Claude never deletes it.
9. After the repository is public, CI runs free. Claude re-runs the checks, and branch protection and scanning follow R-WS-038 after release 1.0.

What changes after the move:

- The weekly sync with agent-isv/isvara is deleted: the new isvara shares no history with it. At M7 the live project's Git source was to change to this repository (R-DEPLOY-004 in isvara); since 2026-12-08 the domain isvara.io is on `isvara-next` instead, which builds this repository.
- Actions secrets are not copied. The pull-request checks use none. `refresh-content.yml` runs only in agent-isv/isvara; its gate has not moved since isvara.io changed project.
- The M7 switch-over of DESIGN-29 was a pull request from the fork into agent-isv/isvara. A repository that is not a fork cannot open one, so the switch-over was planned as a reconnection of the Vercel project `isvara` to the new repository, on the author's approval (CONSTRAINT-10). It did not happen that way: on 2026-12-08 the author had the domain moved to `isvara-next` (DESIGN-29).
- Pull request numbers restart in the new repository.

Steps for the author, in one list:

1. Done: GitHub, e1-rahabok/isvara, Settings, General, Repository name: `isvara-archive`, Rename.
2. Github.com/new: name `isvara`, Public, no README, no `.gitignore`, no licence, Create repository. Tell Claude "created".
3. Only if Claude reports the Vercel reconnect failed: Vercel, project isvara-next, Settings, Git, Disconnect, then Connect e1-rahabok/isvara.
4. Only if Claude reports the Vercel GitHub App cannot see the new repository: GitHub, Settings, Applications, Vercel, Configure, add e1-rahabok/isvara.
5. After the checks: delete `isvara-archive` when no longer wanted.

## Blockers by line

Clears means who removes the blocker. Claude is the architect, the builder or QA.

### M5 Ask and reader messages

| Line | Blockers | Clears |
|------|----------|--------|
| Public Agent E2 host | Cost go (given); container host; secret for each caller | Claude, with the author's go |
| Ask through Agent E2 | The host for the live path; CI | Claude; the author (step 1) |
| Write to us | Public email setting (set); CI | Claude; the author (step 1) |
| Script policy report-only | CI; a report endpoint with no stored data | Claude; the author (step 1) |
| Uptime checks and alerts | None: GitHub sends the email | Nobody |
| Protections tested by scripts | CI; BotID on the preview | Claude; the author (step 1) |
| Test-debt check | CI | The author (step 1) |

- The Ask protections need the host only for the live path. Page and unit tests run against a stub Agent E2.
- BotID on the preview is enabled and checked on isvara-next. The check is repeated on the live project at M7.

### M6 Practice and tools

| Line | Blockers | Clears |
|------|----------|--------|
| Quote of the week | The converted books from M4 | Claude |
| Quiz, quiz of the week | Review of the quiz questions | The author (step 4) |
| Tools on Agent E2's numbers | Agent E2's export at a pinned commit | Claude |
| Test scenarios written | Time only | Claude |

- The tools review (the author's verdict on each tool) is written. M6 changes no requirement before it is read again.

### M7 Switch-over

| Line | Blockers | Clears |
|------|----------|--------|
| Home, What's New, manual, downloads | M4, M5, M6 passed | Claude |
| MCP endpoint | Ask's guard and limits from M5 | Claude |
| R-WRITE-005 credit and reader questions | The What's New page of this milestone | Claude |
| Recovery record and security file | A scratch Vercel project for the restore | Claude, if the connector allows |
| Download answer of the Book pages | The books' files in Blob | Claude, after the author's go (step 2) |
| Switch-over | Side-by-side look | The author (step 6) |

### M8 PCM live demo

| Line | Blockers | Clears |
|------|----------|--------|
| Code and tests that run anywhere | None: fakes stand in for VCF Operations | Claude |
| Adapter values from a full read only | The lab, to run | The author (step 5) |
| Real lab KPI explained by Agent E2 | The lab and the packet counters | The author (step 5) |
| PCM public demo | The public Agent E2 host from M5 | Claude |
| Every lab scenario run | One lab session | The author (step 5) |

### M9 Your own vCenter

| Line | Blockers | Clears |
|------|----------|--------|
| The application | None: no spend, no model, no lab | Claude |
| Hosted copy on the parallel site | CI | The author (step 1) |
| Link from the live site | The author's look and word | The author (step 6) |

## Build order

Dependencies come first. Lines on one level run in parallel.

1. Step 1, and the pull requests 160, 165 and 166 merge in order: agent-e2, PCM-Adapter, private-cloud-manager, isvara.
2. The public Agent E2 host. The Ask build against the stub continues meanwhile.
3. Ask through Agent E2, then the protections scripts, which need Ask's route.
4. In parallel with 3: the script policy, the test-debt check and the uptime checks.
5. M5 goes to review. M6 starts on M4's Book.
6. M9 builds in parallel with M5 and M6, because it needs nothing from them.
7. M8's code and tests with fakes, in parallel with M6.
8. M8's lab part waits for step 5.
9. M7 last: it needs M4, M5 and M6.

## Work that needs no CI

The author's blocker is CI, not the work. While step 1 is open, Claude does these:

- Writes the specification and test scenarios for M6, M7 and M8 gaps, in pull requests that wait.
- Builds M9 and M8's fakes on branches, with the local checks passing: `npm run lint`, `typecheck`, `build` and the page tests in isvara; the unit tests in the other repositories.
- Keeps at most two unmerged branches per repository, so a late merge conflict stays small.

Cost of this: the checks that only CI runs (cross-repo, roadmap ledger, branch cleanup, the preview comparison) are not run until step 1. A branch can pass locally and fail there. Claude fixes each such failure after step 1, in one pass, before any merge. No branch merges without green CI and QA's pass.

## Open specification gaps

- The uptime service is chosen: a scheduled GitHub workflow that opens an issue when a service fails and closes it on recovery, so GitHub sends the email (R-WS-028). Rejected: Vercel Cron, because it runs inside Vercel; a free uptime service, because it needs a new account. Limit: GitHub may delay a scheduled run by several minutes, so the requirement says 15 minutes.
- The report endpoint of the script policy must store nothing a visitor writes. Claude adds the scenario in the first M5 pull request that touches it.
- The lab's L2 layout (Q-WS-120) follows release 1.0.
