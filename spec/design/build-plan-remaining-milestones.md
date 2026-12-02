# Build plan for the remaining milestones

Written on 2026-12-01 by the architect. It orders the work left in [ROADMAP.md](../../ROADMAP.md) into build threads, and says which need the author. Its need: the author, 2026-12-01: "It seems like everything can be built. So long you don't replace the main website as I need to manually compare side by side."

## Limits that hold for every task

- isvara.io (the Vercel project `isvara`), its live store and its domain are never touched. Every build lands on isvara's `main`, the parallel site `isvara-next` (DESIGN-29).
- The switch-over of M7, the reconnection of the live project's Git source to e1-rahabok/isvara (R-DEPLOY-004), is not made. Everything else in M7 is built on the parallel site.
- No upload to the live store before the author's go. On 2026-12-01 the author said "Not yet".
- A repository's visibility never changes in a build task.
- Builds use Sonnet 5.5 (CLAUDE-PROJECT.md, section Sessions). QA is a separate thread for each pull request.
- The security fixes of [security-review.md](security-review.md) run in their own threads from the hand-off `2026-12-01-build-security-fixes.md`. This plan does not repeat them.

## State of the milestones

- M1 to M3.5 are done. M3.6 is in review.
- M4 is open. Built: the Book's pages from the five Word files, the PDF script, the store prefix, the old-address redirects, the converter move, the `ai-knowledge` rename, the same-branch checks, the roadmap's four states. The Office zip is specified and its script is not built (it moved to after release 1.0).
- M4 not built: lines 233 to 237, 240 to 242 and 245 to 250 of the roadmap (courses, search, the pages around the text, the one-pull-request edition, the test-debt scenarios, the ledger check, speed, public readiness, best-practice review, CodeQL and notices). The tutorial lines (R-WS-034, R-WS-035), the Office zip script, the journey tests, the secrets register's rotation steps and the script policy moved to after release 1.0 on 2026-12-02 (the author).
- M4.5 to M9 are not started. M4.5 has its requirements (R-DIAGRAM-001 to 004).

## Closing M4 before M4.5

The rule is R-WS-022: the next milestone opens when the open one is done or in review, and the gate fails a pull request that changes a file owned only by a later milestone. M4 goes to review when every line is built and has QA's report, except lines that only the author can do. One of those exists: the upload of the new edition to `next/`. The architect moves it from the line list to the "What I need from you" paragraph of M4, so M4 can go to review with it listed on the review page.

Closing steps for M4, in order:

1. Build lines B1 to B5 below and the workspace lines W1 to W3, each with QA's pass.
2. Scribe thread S1: write the scenarios that still read "to write" for M4's requirements (line 237).
3. Scribe thread S2: write M4.5's requirements, so its build can start the day M4 is in review.
4. The architect marks M4 `: in review` and writes its review page.

Question for the author, one only: see the end of this file.

## Build tasks, in order

Each task is one build thread and one QA thread, started through the project chat. Tasks of one lane never run together, because they touch the same folders. Lanes A, B and C may run together.

### Lane A: isvara, [`website/`](https://github.com/e1-rahabok/isvara/tree/main/website) (one at a time)

- **B1** (isvara): The page `/learn`: the grid and the CPU course, then the redirects of the Guide and the map.
  - Requirements: R-CONTENT-009 to R-CONTENT-012, R-CONTENT-018.
  - Tests: T-CONTENT-015a and the course tests of those requirements.
  - Needs the author: Nothing before it: the author reads every course once, side by side, when the parallel site is up (the author, 2026-12-01).
- **B1b** (isvara): The other courses of the structure the author reviewed on 2026-11-30.
  - Requirements: R-CONTENT-009 to R-CONTENT-012.
  - Tests: the same.
  - Needs the author: Starts at once; no read of the CPU course comes first (R-CONTENT-018, changed 2026-12-01).
- **B2** (isvara): Search over the Book, its figures, the glossary, the misreadings and the metric names; the I/O path infographic.
  - Requirements: R-CONTENT-013, R-CONTENT-014.
  - Tests: the scenarios of both.
  - Needs the author: Nothing.
- **B3** (isvara): The pages around the text: reading position, edition and download, change date, phone look, search-engine bounds, notes as pages, concept page, citations, the list of differing numbers, isvara's rules for Claude.
  - Requirements: R-CONTENT-004, R-CONTENT-006 to R-CONTENT-008, R-CONTENT-019 to R-CONTENT-021, R-CONTENT-023 to R-CONTENT-025.
  - Tests: the scenarios of each.
  - Needs the author: Nothing.
- **B4** (isvara): A new edition in one pull request, from Agent E2's export.
  - Requirements: R-CONTENT-016, R-CONTENT-017.
  - Tests: the scenarios of both.
  - Needs the author: Nothing.
- **B5** (isvara): Speed limits on three pages. The Playwright journey tests (R-JOURNEY-010) moved to after release 1.0.
  - Requirements: R-PERF-001 to R-PERF-003.
  - Tests: the scenarios of each.
  - Needs the author: Nothing.

B1 to B5 run after each other. B2 and B3 may swap. B5 runs last, because it measures the pages the others build.

### Lane B: workspace, tools and text (runs with lane A)

- **W1** (private-cloud-workspace): The daily ledger check: every merged pull request is on a roadmap line within a day.
  - Requirements: R-WS-023.
  - Tests: its test scenarios.
  - Needs the author: Nothing.
- **W2** (all five): CodeQL workflow and third-party notices; the register of secrets file exists; its rotation steps and the owner checklist (R-WS-030) moved to after release 1.0.
  - Requirements: R-WS-031, R-WS-032.
  - Tests: the scenarios of each.
  - Needs the author: Nothing.
- **W3** (private-cloud-workspace, after release 1.0): The tutorial: every rule in force, the rules template, chapter 17 that runs the whole loop with QA.
  - Requirements: R-WS-034, R-WS-035.
  - Tests: the scenarios of each.
  - Needs the author: The author's review of the tutorial stays open in M3.6.

W2 shares the CodeQL scanner idea with R-WS-036 (the security thread): W2 starts after that thread's scanner pull request merges, and builds only what R-WS-031 adds.

### Lane C: Your own vCenter (M9, a new folder, runs with lane A)

- **C1** (isvara): The application Your own vCenter as a folder of static files, hosted as a copy on the parallel site.
  - Requirements: R-VCENTER-001 to R-VCENTER-014.
  - Tests: 2 scenarios still read "to write" (T-VCENTER-002a, T-VCENTER-011f): S3 writes them first.
  - Needs the author: The author's look at the hosted copy.

M9 needs only M2. The author opened it beside M4 on 2026-12-01 (section Decision of the author).

### After M4 is in review

- **D1** (M4.5): The six interactive diagrams, as text-bearing SVG with boxes that open Book sections (requirements from S2). Needs the author: nothing.
- **E1 to E4** (M5): E1 the Ask screen with screenshots, CSV files, progress and sources, R-ASK-001 to R-ASK-013; E2 write to us by email or LinkedIn, no form, R-WRITE-001 to R-WRITE-005; E3 the protection layers with stubs for the bot check, R-PROTECT-001 to R-PROTECT-010 and the script policy, first report only; E4 the scripted protection tests and the test-debt check, R-WS-020. Needs the author: hosting for the public Agent E2 (DEPENDENCY-4) and the bot-check service account.
- **F1 to F3** (M6): F1 the exam, R-EXAM-001 to R-EXAM-016; F2 the quiz, daily question, 2am debriefs and the quote of the week, R-PRACTICE-001 to R-PRACTICE-006, R-PRACTICE-008, R-SITE-012, R-SITE-013; F3 the calculators from Agent E2's catalog, R-TOOL-001 to R-TOOL-009. Needs the author: the review of the exam's ten questions and 20 quiz questions (DEPENDENCY-5) before M6 is done; the build does not wait for it.
- **G1 to G3** (M7, parallel site only): G1 the home page, What's New, the MCP server, R-MCP-001 to R-MCP-013; G2 the Applications page and header, R-SITE-021, and the old-address redirects; G3 the rest of the parity list, R-WS-021. Needs the author: the switch-over pull request is never opened; the comparison and the approval are the author's (DEPENDENCY-6).
- **H1** (M8): The cloud part: adapter changes R-ADP-018 to R-ADP-023, R-ADP-026, and PCM's live demo code R-LIVE-001 to R-LIVE-040, tested with fakes. Needs the author: the lab session (DEPENDENCY-7), the two packet counters (Q-WS-85); Q-WS-140 is deferred by the author, 2026-12-01, as low priority; live checks stay "not run" and are listed.

## Tasks that need the author

- Buildable now with no account and no spend: B1, B2, B3, B4, B5, W1, W2, W3, S1, S2, C1 and, after M4 is in review, D1, F1 to F3, G1 to G3 and the code of E1 to E4 and H1.
- Needs the author before it can finish:
  - The upload of the new edition, Word, PDF and archive files at their names and figures to `next/` (the author's laptop, the author's write token).
  - M5: a host account for the public Agent E2 (Vercel's container runtime in the Agent ISV team), a bot-check service. The uptime check is a scheduled GitHub workflow (R-WS-028) and needs no account. A cost goes to the author first, under CONSTRAINT-1.
  - M6: the review of the exam and quiz questions.
  - M8: a lab session and the lab's packet counters (Q-WS-140 is deferred by the author, 2026-12-01: low priority).
  - Token expiry dates (R-WS-030, after release 1.0): the author left the values to the session (2026-12-01: "Don't worry about it. Go get your job done."). The key budget (R-WS-029) waits until after release 1.0 (the author, 2026-12-02). A paid step of US$10 or more still waits for the author's go (CONSTRAINT-1).
  - Repository settings of public readiness (R-WS-038): after release 1.0, the author applies the settings listed in the project files folder, report `2026-12-01-repo-settings-to-apply.md` (the author, 2026-12-01).
- Blocked by M7: only the switch-over pull request, the redirect of the live isvara.io and the link on the live site. R-WS-033's restore test moved to after release 1.0.

## First two build tasks

1. B1: the page `/learn` with the CPU course (isvara, lane A). It needs the hand-off with R-CONTENT-009 to R-CONTENT-012 and R-CONTENT-018.
2. W1: the daily ledger check of R-WS-023 (workspace, lane B). It has no overlap with B1 or with the security threads.

## Decision of the author

On 2026-12-01 the author chose option 1: M9 (lane C) may start beside M4, on the parallel site only. M4.5 to M6 waited until the author reviewed M4, until the later order of the same day (below) lifted that wait. The words are in the M9 section of [ROADMAP.md](../../ROADMAP.md). M9's files lie in isvara, which the workspace's gate does not read, so R-WS-022 and the gate stay as they are.

The first task of lane C is C1: scribe S3 writes the two scenarios that read "to write" (T-VCENTER-002a, T-VCENTER-011f) in isvara's [your-own-vcenter.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/your-own-vcenter.md), then the build thread builds R-VCENTER-001 to R-VCENTER-014 from the Fleet Console's features.

The author, 2026-12-01: "Why can't this wait until the website is up so I can review side by side?" Every review of the author (the tutorial, the courses, the infographic, Your own vCenter, the exam and quiz questions) is one final batch on the whole parallel site, beside the live site. No build waits for a review.

On 2026-12-01, later, the author ordered the rest done: "Go get roadmap M3.6, M4, M4.5, M5, M6, M8, M9 done." This lifts the wait of M4.5 to M6 for the build. The order is this file's: M4 first, then M4.5, M5, M6 and M8, with M9's lane C beside them; one build thread at a time, one QA batch for each milestone, merge after QA's pass, the parallel site only. The author's reviews, the lab session of M8, the paid host of M5 (its cost goes to the author first, CONSTRAINT-1) and the switch-over of M7 stay the author's.
