# Delivery plan for M5 to M9

Written 2026-12-01 at the author's order: plan the remaining milestones ahead, so no milestone stops at a blocker the architect could have named. Each blocker says who clears it. Everything the author must do is in one list.

## The author's one list

Do these in this order. Each has a deadline: the milestone that stops without it.

| # | Step | Needed by |
|---|------|-----------|
| 1 | Fix GitHub Actions billing | Now: no isvara pull request can merge |
| 2 | Give the Vercel connector the create-deployment permission | M5 cloud-store write, if refused |
| 3 | Decide the uptime-alert email sender | M5 uptime line |
| 4 | Upload the books' Word files to Vercel Blob | M7 download scenario |
| 5 | Review the exam's ten questions and 20 quiz questions | M6 review |
| 6 | Run one lab session, packet counters on | M8 live part |
| 7 | Review M3.6, M4, M4.5 and M5 to M9 in one batch | End of each milestone |
| 8 | Approve the switch-over after the side-by-side look | M7 |

Steps:

- Step 1: GitHub, Settings, Billing and plans. Fix the failed payment, or raise the Actions spending limit. A different way: make isvara public, as the author already asked for M9. Public repositories run Actions free. The public-readiness audit must pass first, so this way costs one audit.
- Step 2: Vercel, Settings, Integrations, the Claude connector, allow create-deployment on the team Agent ISV. Claude tests it first with a dry run and asks only if refused.
- Step 3: the outside check must email the author when a service stops. Claude proposes Vercel Cron for the checks and a free-tier email service for the mail. Step needed: create the account and give the key. Cost: under US$10 a month, so no go is needed (CONSTRAINT-1).
- Step 4: Vercel dashboard, Storage, the Blob store, folder `downloads/`, replace the files of each book.
- Step 5: each question has a page in isvara's review folder when M6 is built. Mark each as right, wrong or unclear.
- Step 6: laptop, VPN to the lab, turn on the two packet counters in the lab policy (Q-WS-85).
- Step 7: from each milestone's review page.
- Step 8: after M7 passes QA, on the parallel site beside isvara.io.

Already given and needed no more: the go for the public Agent E2 host (2026-12-01, "go"; idle-to-zero is the setting; the real cost is checked after the first deploy and reported).

## Blockers by line

Clears means who removes the blocker. Claude is the architect, the builder or QA.

### M5 Ask and reader messages

| Line | Blockers | Clears |
|------|----------|--------|
| Public Agent E2 host | Cost go (given); container host; secret for each caller | Claude, with the author's go |
| Ask through Agent E2 | The host for the live path; CI | Claude; the author (step 1) |
| Write to us | Public email setting (set); CI | Claude; the author (step 1) |
| Script policy report-only | CI; a report endpoint with no stored data | Claude; the author (step 1) |
| Uptime checks and alerts | Email sender account | The author (step 3) |
| Protections tested by scripts | CI; BotID on the preview | Claude; the author (step 1) |
| Test-debt check | CI | The author (step 1) |

- The Ask protections need the host only for the live path. Page and unit tests run against a stub Agent E2.
- BotID on the preview is enabled and checked on isvara-next. The check is repeated on the live project at M7.

### M6 Practice and tools

| Line | Blockers | Clears |
|------|----------|--------|
| Quote of the week | The converted books from M4 | Claude |
| Quiz, exam, daily question | Review of the ten and 20 questions | The author (step 5) |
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
| Download answer of the Book pages | The books' files in Blob | The author (step 4) |
| Switch-over | Side-by-side look | The author (step 8) |

### M8 PCM live demo

| Line | Blockers | Clears |
|------|----------|--------|
| Code and tests that run anywhere | None: fakes stand in for VCF Operations | Claude |
| Adapter values from a full read only | The lab, to run | The author (step 6) |
| Real lab KPI explained by Agent E2 | The lab and the packet counters | The author (step 6) |
| PCM public demo | The public Agent E2 host from M5 | Claude |
| Every lab scenario run | One lab session | The author (step 6) |

### M9 Your own vCenter

| Line | Blockers | Clears |
|------|----------|--------|
| The application | None: no spend, no model, no lab | Claude |
| Hosted copy on the parallel site | CI | The author (step 1) |
| Link from the live site | The author's look and word | The author (step 8) |

## Build order

Dependencies come first. Lines on one level run in parallel.

1. Step 1, and the pull requests 160, 165 and 166 merge in order: agent-e2, PCM-Adapter, private-cloud-manager, isvara.
2. The public Agent E2 host. The Ask build against the stub continues meanwhile.
3. Ask through Agent E2, then the protections scripts, which need Ask's route.
4. In parallel with 3: the script policy, the test-debt check and the uptime checks.
5. M5 goes to review. M6 starts on M4's Book.
6. M9 builds in parallel with M5 and M6, because it needs nothing from them.
7. M8's code and tests with fakes, in parallel with M6.
8. M8's lab part waits for step 6.
9. M7 last: it needs M4, M5 and M6.

## Work that needs no CI

The author's blocker is CI, not the work. While step 1 is open, Claude does these:

- Writes the specification and test scenarios for M6, M7 and M8 gaps, in pull requests that wait.
- Builds M9 and M8's fakes on branches, with the local checks passing: `npm run lint`, `typecheck`, `build` and the page tests in isvara; the unit tests in the other repositories.
- Keeps at most two unmerged branches per repository, so a late merge conflict stays small.

Cost of this: the checks that only CI runs (cross-repo, roadmap ledger, branch cleanup, the preview comparison) are not run until step 1. A branch can pass locally and fail there. Claude fixes each such failure after step 1, in one pass, before any merge. No branch merges without green CI and QA's pass.

## Open specification gaps

- The uptime service and its email sender are not chosen. Working assumption: Vercel Cron and a free-tier email service (R-WS-028). Claude writes the choice into the requirement once step 3 is answered.
- The report endpoint of the script policy must store nothing a visitor writes. Claude adds the scenario in the first M5 pull request that touches it.
- Q-WS-85 (packet counters) and the lab build stay with the author; the lab's L2 layout (Q-WS-120) follows release 1.0.
