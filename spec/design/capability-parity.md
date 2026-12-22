# isvara.io capability parity

The list of what isvara.io does today, set against the specification of the rebuilt site. The switch-over (M7) waits until every row is covered or waived by the author ([R-WS-021](../requirements/workspace.md#r-ws-021-the-switch-over-waits-for-capability-parity)). IDs are explained in the [glossary](../glossary.md).

## Method

- **Read on 2026-12-01:** the fork's `main` (code, workflows, `.env.example`), the live isvara.io (public pages, `robots.txt`, `sitemap.xml`, `llms.txt`, response headers, the MCP tool and resource lists), and the settings of the Vercel project `isvara` (domains, routes, variable names, drains, firewall; no value read).
- **Compared with:** the requirements of isvara and of the workspace, the [site map](https://github.com/e1-rahabok/isvara/blob/main/requirements/site-map.md), the [before and after](isvara-before-and-after.md) and [ROADMAP.md](../../ROADMAP.md).
- **Live is behind the parallel site (as of 2026-12-01; since 2026-12-08 isvara.io is served by the parallel site's project):** isvara.io then served `/estate`, `/homelabs` and the Signal design; the parallel site serves `/health-check` and no Homelabs.
- **Rows:** each row is a capability a visitor, an agent or the author has today. Statuses are those of the audit; a row becomes covered when its proposed requirement is merged and QA has passed its scenarios.

## Status words

- **Covered:** a requirement states the capability and a test scenario checks it.
- **Partial:** a requirement covers part of it; the row names what is missing. A partial row blocks the switch.
- **Missing:** no requirement mentions it. A missing row blocks the switch.
- **Waived:** the author dropped the whole capability. The row holds the author's date and reason.
- **Part waived:** a row is partial and the author waived one named part. The row counts as covered only when the rest is covered; until then it blocks the switch.
- A waiver is the author's own line with a date and a reason. A line that reads "proposed" or "open for the author" is no waiver.

## Count at the audit

- 31 rows: 10 covered, 11 partial, 6 missing, 4 waived.
- Partial or missing: 17 (11 partial, 6 missing). Each has a proposed requirement.

## Capabilities, by impact on users

Impact: 1 breaks a visitor, an agent or the author's work on the first day; 2 loses a feature people use; 3 loses a detail.

- **CAP-01** (impact 1, partial): Production keeps its stores and keys: the Redis store and the Blob store, and the variables `ADMIN_KEY`, `TINYFISH_API_KEY` (dropped: Ask looks up no Broadcom page, CAP-12), `NEXT_PUBLIC_BOOK_MEDIA_BASE`, `BLOB_READ_WRITE_TOKEN`, `KV_URL`, `KV_REST_API_URL`, `KV_REST_API_TOKEN`, `KV_REST_API_READ_ONLY_TOKEN`, `REDIS_URL`, and the gateway token.
  - Specification: R-DEPLOY-003 and R-DEPLOY-005 keep the parallel site apart; nothing says the switch keeps the production stores and sets Agent E2's secret and the other new keys first.
  - Closed by: R-DEPLOY-006.
- **CAP-02** (impact 1, partial): MCP server at `/api/mcp`: tools `ask_isvara`, `ops_score`, `health_check`, `fleet_view`; resources `isvara://index`, `isvara://thresholds`, `isvara://book/<id>`.
  - Specification: R-SITE-006 covers `ask_isvara`, `health_check` and the Book's chapters; the two resources and the answer to a call of a removed tool were not stated.
  - Closed by: R-SITE-006, extended.
  - Waiver: Part waived: `ops_score` and `fleet_view` go (the author, 2026-11-26, SCOPE-9, reason: keep a tool only where Agent E2 holds its knowledge (Q-WS-49, DESIGN-2); R-TOOL-007). The rest must be covered.
- **CAP-03** (impact 1, covered): Old addresses and shared links: `/estate`, `/prototype/*`, `/map`, `/guide` and `/guide/<book>`, `/assess`, `/result?r=`, the old tool addresses, `/estate#live=`.
  - Specification: R-CONTENT-015, R-REPO-010, R-TOOL-001 and the site map's section Addresses that leave.
- **CAP-04** (impact 1, partial): Search visibility: `sitemap.xml`, `robots.txt` (every crawler allowed, answer engines too, with the line `Host: https://isvara.io`), `llms.txt`, a title, description, canonical address, structured data and share image on each page.
  - Specification: R-CONTENT-020 covers pages of the Book and courses; R-DEPLOY-002 covers `robots.txt` without the `Host` line; the other pages and the share images have no requirement.
  - Closed by: R-SITE-016.
- **CAP-05** (impact 1, partial): The health check at `/health-check`: an RVTools export read in the browser, class of service, the counters file, the live link from MCP, the anonymised export, the workbook, CSV and PDF downloads.
  - Specification: The author froze it (2026-11-29); R-REPO-010 and R-ASK-009 keep the live link and the stand-in names; no requirement lists the downloads, the class of service or the anonymised export.
  - Closed by: R-TOOL-008.
- **CAP-06** (impact 2, partial): Response headers: `Content-Security-Policy`, `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Strict-Transport-Security`.
  - Specification: R-PROTECT-009 covers the policy, `Referrer-Policy`, `nosniff` and the transport header. Live framing is `frame-ancestors 'self'`; R-PROTECT-009 sets `'none'`, a change of behaviour that R-PROTECT-010 states. `Permissions-Policy` was not stated.
  - Closed by: R-PROTECT-010.
- **CAP-07** (impact 2, missing): Page-view and speed measurement: Vercel Web Analytics and Speed Insights, loaded on every page from `/_vercel/insights/script.js` and `/_vercel/speed-insights/script.js`.
  - Specification: No requirement names them; the new policy could block them without notice.
  - Closed by: R-PROTECT-010.
- **CAP-08** (impact 2, partial): Telemetry that never delays a page: the question log, feedback, downloads, tool use, MCP call counts and visits.
  - Specification: R-ASK-009 covers the question log and the rating; the before and after says the rest stay; no requirement states them or their best-effort rule.
  - Closed by: R-SITE-017.
- **CAP-09** (impact 2, partial): The admin digest at `/admin/questions`: volume, outcomes, rate of flagged questions, model mix, votes, tool use, downloads, the last 7 days.
  - Specification: R-PROTECT-007 covers the password; what the page shows was not stated.
  - Closed by: R-SITE-017.
- **CAP-10** (impact 2, partial): The visits counter in the header.
  - Specification: The before and after keeps it; R-SITE-001 said no page shows a count of visits (2026-11-29); the author asked on 2026-12-01 to keep it and to show the countries on a click, which R-SITE-020 now states.
  - Closed by: R-SITE-020.
  - Waiver: Decision label, nothing waived. The author, 2026-12-01, answer 1: "Number 1, keep a counter. When it's clicked show more details like countries the visitors are coming from." R-SITE-001 and R-SITE-017 changed to say so.
- **CAP-11** (impact 2, partial): Downloads: the books as Word and PDF, spreadsheets, diagrams, sample reports, the complete pack and the guide-only archive, each with its date, at the addresses `/api/download/<name>`, counted.
  - Specification: R-SITE-005 and R-DEPLOY-005 cover the refresh and the pack; the stability of each address and the count were not stated.
  - Closed by: R-SITE-005, extended.
- **CAP-12** (impact 2, waived): A lookup of Broadcom's documentation inside Ask (`searchTechDocs`, key `TINYFISH_API_KEY`), which cites the exact page.
  - Specification: R-ASK-008 gives a pointer for Day 0 and Day 1 questions; the lookup of the exact page is not carried over.
  - Waiver: The author, 2026-12-01, answer 2 to the question on CAP-12 (should Ask look up the exact Broadcom page?): "Number 2, do not look up Broadcom." R-ASK-008 states it.
- **CAP-13** (impact 2, missing): The loop guard: Ask stops an answer that repeats itself and says so.
  - Specification: No requirement.
  - Closed by: R-ASK-013.
- **CAP-14** (impact 2, missing): The line "not an official Broadcom or VMware assessment" on every score and health check, in its downloads and in the MCP answer; the guide is never called Broadcom's.
  - Specification: The brief's rule on the guide's name is no requirement of any page.
  - Closed by: R-SITE-018.
- **CAP-15** (impact 2, missing): The kept tools' exports: copy as Markdown, print to PDF, ask about the result (capacity planner, failover capacity, super metric builder, dashboard blueprint, advanced troubleshooting).
  - Specification: R-TOOL-002 to R-TOOL-005 rebuild the tools and say nothing of the exports.
  - Closed by: R-TOOL-009.
- **CAP-16** (impact 2, missing): The Fleet Console's static files, `/fleet-console/index.html` and its script.
  - Specification: R-TOOL-007 hides `/fleet` only; the file answers 200 today and would show the hidden console.
  - Closed by: R-TOOL-007, extended.
- **CAP-17** (impact 3, covered): The weekly refresh of the books from the store into the downloads (`refresh-content.yml`, secret `BLOB_READ_WRITE_TOKEN`) (the Monday sync from the original is deleted: isvara is a public repository and not a fork).
  - Specification: R-SITE-005, R-CONTENT-016, R-DEPLOY-003.
- **CAP-18** (impact 3, missing): The page for an unknown address (`not-found.tsx`).
  - Specification: No requirement.
  - Closed by: R-SITE-019.
- **CAP-19** (impact 3, waived): The address `/api/search`.
  - Specification: Replaced by search in the browser (R-CONTENT-013).
  - Waiver: The author, 2026-11-26, SCOPE-9 (search in the browser bundle, no service); reason: no outside user of the address is known.
- **CAP-20** (impact 3, waived): The local run without a gateway key (`USE_LOCAL`, `LOCAL_BASE_URL`, `LOCAL_MODEL`, `LOCAL_CONTEXT_CHARS`, Ollama).
  - Specification: Not stated; the stub Agent E2 of the page tests serves the same need.
  - Waiver: The author, 2026-12-01, answer 3 to the question on CAP-20 and CAP-30 (waive the local-model run and the by-hand issue workflow?): "3. Yes." The pairing follows the numbered questions of the architect and the coordinator's relay of the answer; the next words of the message, "Yes no key", answer a different question and are not used here.
- **CAP-21** (impact 3, covered): `npm run eval` and `npm run eval:injection` as gates.
  - Specification: R-ASK-004, R-ASK-006.
- **CAP-22** (impact 3, covered): The reader: paged chapters, the outline with the reader's place, previous and next, full-size figures, tables with the Word book's alignment, continue reading, select-to-ask.
  - Specification: R-CONTENT-002 to R-CONTENT-006, R-SITE-009, R-ASK-005, R-PERF-002.
- **CAP-23** (impact 3, covered): Ask: cached sample questions, thumbs, cite chips, the shared thread, ⌘I, stand-in names.
  - Specification: R-ASK-004, R-ASK-009, R-ASK-010.
- **CAP-24** (impact 3, covered): The home page, the ⌘K palette, the theme switch, `/team`, the tutorial at `/how-its-built`, the quote of the week.
  - Specification: R-SITE-002, R-CONTENT-013, R-SITE-001, R-WRITE-002, R-CONTENT-022, R-SITE-012.
- **CAP-25** (impact 3, waived): Features dropped: the self-assessment (`/assess`, `/result`), Operations Score, SLA builder, maturity, cluster KPI, the Guide map, Homelabs, the Signal design.
  - Specification: SCOPE-9, R-TOOL-001, R-REPO-011, SCOPE-8.
  - Waiver: the author, 2026-11-26, SCOPE-9, reason: keep a tool only where Agent E2 holds its knowledge (Q-WS-49, DESIGN-2); Homelabs: the author, R-REPO-011; the Signal design: SCOPE-8, 2026-11-28.
- **CAP-26** (impact 3, covered): Vercel project settings: the domains `isvara.io` and `isvara.vercel.app`; no routes, no drains, no custom firewall.
  - Specification: Nothing to carry over; R-PROTECT-001 adds the firewall.
- **CAP-27** (impact 3, covered): Pages the site map keeps: `/2am`, `/ask`, `/download`, `/mcp`, `/team`, `/tools` and its kept tools.
  - Specification: R-SITE-015 and the site map.
- **CAP-28** (impact 2, partial): The 2am game at `/2am`: three random incidents, the nightly board (one list for each UTC day, `/api/2am/score`), the share card.
  - Specification: R-PRACTICE-007 and the before and after keep it and cite the Book; the store, the board's rules, the address and the share card were stated nowhere.
  - Closed by: R-SITE-017, R-SITE-016, R-TOOL-008.
- **CAP-29** (impact 2, partial): The counting addresses `/api/visits`, `/api/usage` and `/api/feedback`, and `/api/download/<name>` as a counter.
  - Specification: No requirement names the addresses or their shape.
  - Closed by: R-SITE-017.
- **CAP-30** (impact 3, covered): The fork's workflows: `checks.yml`, `branch-cleanup.yml`, `cross-repo-checks.yml` (also nightly at 22:00 UTC), `create-issues.yml` (by hand: opens the bug issues of ISSUES_TO_CREATE.md).
  - Specification: R-WS-002, R-WS-014 and DESIGN-28 cover the first three; `create-issues.yml` is waived.
  - Waiver: Part waived: `create-issues.yml`, by the author, 2026-12-01, answer 3 to the same question as CAP-20: "3. Yes." Reason: no visitor sees the workflow. The other three workflows are covered.
- **CAP-31** (impact 3, covered): The fork's variables `NEXT_PUBLIC_PCM_DEMO_URL` (the PCM demo link) and `BOOK_EDITION_PREFIX` (the store's prefix for the new edition).
  - Specification: R-SITE-011 and R-DEPLOY-005.

## Addresses of the live sitemap

- Each address of the live `sitemap.xml` and the row that holds it:
  - `/`: CAP-24.
  - `/2am`: CAP-28.
  - `/ask`: CAP-23.
  - `/assess`: CAP-25.
  - `/download`: CAP-11.
  - `/estate`: CAP-03, CAP-05.
  - `/guide and its four Part pages`: CAP-03.
  - `/homelabs and /homelabs/present`: CAP-25.
  - `/mcp`: CAP-02.
  - `/team`: CAP-24.
  - `/tools`: CAP-27.
  - `/tools/advanced-troubleshooting, capacity-planner, tco-calculator, dashboard-blueprint, failover-capacity, super-metric`: CAP-15.
  - `/tools/cluster-kpi, maturity, ops-score, sla-builder`: CAP-25.
- Each Book page `/read/<book>/<page>` is on row CAP-22.

## Checked, with no live counterpart

- RSS or any feed: none exists today (`/rss.xml`, `/feed`, `/feed.xml` and `/atom.xml` answer 404). Not a regression.
- Vercel routes, drains and the custom firewall: none are set.
- A web address other than `isvara.io` and `isvara.vercel.app`: none is attached.

## Proposed requirements

- R-DEPLOY-006: the switch keeps the production stores and sets the new keys first. Milestone M7.
- R-SITE-005 and R-SITE-006, extended: download addresses and counts; the MCP resources and the answer to a removed tool. Milestone M7.
- R-SITE-016: every indexable page can be found. Milestone M7.
- R-SITE-017: telemetry and the 2am board keep working and never delay a page. Milestone M7.
- R-SITE-020: the header keeps a visits counter with the countries behind it. Milestone M7.
- R-SITE-018: every score and health check says it is not an official assessment. Milestone M6.
- R-SITE-019: an unknown address shows a page that leads home. Milestone M7.
- R-TOOL-007, extended: the Fleet Console's static files answer 404. Milestone M6.
- R-TOOL-008: the health check keeps what it does today. Milestone M7.
- R-TOOL-009: each kept tool keeps its copy and print exports. Milestone M6.
- R-PROTECT-010: the headers and the measurement scripts of today stay. Milestone M5.
- R-ASK-013: Ask stops an answer that repeats itself. Milestone M5.
- All are written, with Why, Source and test scenarios, in isvara's [requirements](https://github.com/e1-rahabok/isvara/tree/main/requirements).

## Questions for the author

- Answered on 2026-12-01, in one message: answer 1 for CAP-10, answer 2 for CAP-12, answer 3 for CAP-20 and CAP-30. The pairing follows the numbered questions and the coordinator's relay.
- Still open: R-PROTECT-010 changes the framing of pages from `'self'` to `'none'`; confirm at M5's review.
