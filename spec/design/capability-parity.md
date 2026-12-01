# isvara.io capability parity

The list of what isvara.io does today, set against the specification of the rebuilt site. The switch-over (M7) waits until every row is covered or waived by the author ([R-WS-021](../requirements/workspace.md#r-ws-021-the-switch-over-waits-for-capability-parity)). IDs are explained in the [glossary](../glossary.md).

## Method

- **Read on 2026-12-01:** the fork's `main` (code, workflows, [CLAUDE-PROJECT.md](https://github.com/e1-rahabok/isvara/blob/main/CLAUDE-PROJECT.md)), the live isvara.io (public pages, `robots.txt`, `sitemap.xml`, `llms.txt`, response headers, the MCP tool and resource lists), and the settings of the Vercel project `isvara` (domains, routes, variable names, drains, firewall; no value read).
- **Compared with:** the requirements of isvara and of the workspace, the [site map](https://github.com/e1-rahabok/isvara/blob/main/spec/site-map.md), the [before and after](isvara-before-and-after.md) and [ROADMAP.md](../../ROADMAP.md).
- **Live is behind the fork:** isvara.io still serves `/estate`, `/homelabs` and the Signal design; the fork's `main` already serves `/health-check` and no Homelabs. The rows describe what a visitor, an agent or the author has today.

## Status words

- **Covered:** a requirement states the capability and a test scenario checks it.
- **Partial:** a requirement covers part of it; the text names what is missing.
- **Missing:** no requirement mentions it.
- **Waived:** the author dropped it, with a date and a reason in the column Waiver. A requirement or the before and after names the author's decision where one exists; a row stays open until the author's own line is written here.

## Capabilities, by impact on users

Impact: 1 breaks a visitor, an agent or the author's work on the first day; 2 loses a feature people use; 3 loses a detail.

- **CAP-01** (impact 1, partial): Production keeps its stores and keys: the Redis store (visits, feedback, downloads, tool usage, question log, 2am board), the Blob store, `ADMIN_KEY`, `TINYFISH_API_KEY`, `NEXT_PUBLIC_BOOK_MEDIA_BASE`, `BLOB_READ_WRITE_TOKEN`, and the gateway token.
  - Gap or cover: R-DEPLOY-003 and R-DEPLOY-005 keep the parallel site apart; nothing says the switch keeps the production stores and sets Agent E2's secret and the other new keys before the switch.
- **CAP-02** (impact 1, partial): MCP server at `/api/mcp`: tools `ask_isvara`, `ops_score`, `health_check`, `fleet_view`; resources `isvara://index`, `isvara://thresholds`, `isvara://book/<id>`.
  - Gap or cover: R-SITE-006 covers `ask_isvara`, `health_check` and the Book's chapters; `ops_score` and `fleet_view` go by the author's scope (SCOPE-9); the resources `isvara://index` and `isvara://thresholds` and the notice to an agent that calls a removed tool are not stated.
  - Waiver: `ops_score`, `fleet_view`: the author's SCOPE-9 and R-TOOL-007.
- **CAP-03** (impact 1, covered): Old addresses and shared links: `/estate`, `/prototype/*`, `/map`, `/guide…`, `/assess`, `/result?r=`, old tool addresses, `/estate#live=`.
  - Gap or cover: R-CONTENT-015, R-REPO-010, R-TOOL-001, site map section Addresses that leave.
- **CAP-04** (impact 1, partial): Search visibility beyond the Book: sitemap, `robots.txt` that allows every crawler (AI answer engines too), `llms.txt`, one title, description and canonical per page, structured data, the share image.
  - Gap or cover: R-CONTENT-020 covers pages of the Book and courses; R-DEPLOY-002 covers `robots.txt`. The home, Ask, tools, downloads, practice, What's New and Team pages have no such requirement, and the share image of the site and of the 2am game is stated nowhere.
- **CAP-05** (impact 1, partial): Page `/health-check` with an RVTools export read in the browser: class of service, counters file, live link from MCP, anonymised export, workbook, CSV and PDF downloads, stand-in names for Ask.
  - Gap or cover: The author froze it ("leave them as they are", 2026-11-29); R-REPO-010 and R-ASK-009 keep the live link and the stand-ins. No requirement lists the downloads, the class of service or the anonymised export, and R-TOOL-006 changes its scoring after release 1.0.
- **CAP-06** (impact 2, partial): Production safety headers: `X-Frame-Options`, `Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Strict-Transport-Security`.
  - Gap or cover: R-PROTECT-009 covers the policy (framing included: `frame-ancestors 'none'`), `Referrer-Policy`, `nosniff` and the transport header; `Permissions-Policy` is not stated. `X-Frame-Options` is covered by the policy's directive.
- **CAP-07** (impact 2, missing): Page-view and speed measurement: Vercel Web Analytics and Speed Insights, loaded on every page.
  - Gap or cover: Neither is named in any requirement; R-PROTECT-009's policy can block both scripts without notice.
- **CAP-08** (impact 2, partial): Telemetry that never delays an answer: question log, feedback, downloads, tool usage, MCP call counts, visits.
  - Gap or cover: R-ASK-009 covers the question log and the rating; the before and after says the rest "stay"; no requirement states them, their best-effort rule or their store (see CAP-01).
- **CAP-09** (impact 2, partial): Admin digest `/admin/questions`: volume, outcomes, attack rate, model mix, feedback, tool usage, downloads, last 7 days.
  - Gap or cover: R-PROTECT-007 covers the password; what the page shows is not stated.
- **CAP-10** (impact 2, partial): Visits counter in the header.
  - Gap or cover: The before and after keeps it; R-SITE-001 says no page shows a count of visits (the author, 2026-11-29). The two documents disagree.
  - Waiver: The author's 2026-11-29 line, if the author confirms it.
- **CAP-11** (impact 2, partial): Downloads: books as Word and PDF, spreadsheets, diagrams, sample reports, the complete pack and the guide-only archive, each with "last updated", the same addresses (`/api/download/<name>`), counted.
  - Gap or cover: R-SITE-005 and R-DEPLOY-005 cover the refresh and the pack; the stability of each download's address and the count are not stated.
- **CAP-12** (impact 2, partial): Live search of Broadcom's documentation inside Ask (`searchTechDocs`, key `TINYFISH_API_KEY`).
  - Gap or cover: R-ASK-008 gives a pointer to Broadcom's documentation for Day 0 and Day 1 questions; a lookup of the exact page is not carried over.
- **CAP-13** (impact 2, missing): The loop guard: Ask stops an answer that repeats itself and says so.
  - Gap or cover: No requirement; Agent E2's answers stream through the same route.
- **CAP-14** (impact 2, missing): "Not an official Broadcom or VMware assessment" on every score and health check, on the PDF, workbook and CSV, and in the MCP `health_check` answer; the guide is never called Broadcom's.
  - Gap or cover: The brief's constraint on the guide's name is not a requirement of any page.
- **CAP-15** (impact 2, missing): Kept tools keep their exports: copy as Markdown, print to PDF, "ask about this result".
  - Gap or cover: R-TOOL-002 to R-TOOL-005 rebuild the tools on Agent E2's files and say nothing of the exports.
- **CAP-16** (impact 2, missing): `/fleet-console/index.html` and its script, served as static files.
  - Gap or cover: R-TOOL-007 hides `/fleet` only; the static file still answers 200 today and would show the hidden console.
- **CAP-17** (impact 3, covered): Weekly refresh of the books from Blob into the downloads, run in agent-isv/isvara with the secret `BLOB_READ_WRITE_TOKEN`; Monday sync from the original into the fork.
  - Gap or cover: R-SITE-005, R-CONTENT-016, R-DEPLOY-003.
- **CAP-18** (impact 3, missing): The page for an unknown address (`app/not-found.tsx`).
  - Gap or cover: No requirement; the page exists today.
- **CAP-19** (impact 3, covered): `/api/search` as an address.
  - Gap or cover: Replaced by search in the browser (R-CONTENT-013).
  - Waiver: The address goes; no external user known.
- **CAP-20** (impact 3, missing): Local run with a local model (`USE_LOCAL=1`, Ollama) and no gateway key.
  - Gap or cover: Not stated; the stub Agent E2 of the page tests serves the same need.
  - Waiver: Proposed: waive.
- **CAP-21** (impact 3, covered): `npm run eval` and `npm run eval:injection` as gates.
  - Gap or cover: R-ASK-004, R-ASK-006.
- **CAP-22** (impact 3, covered): Reader: paged chapters, outline with scroll position, previous and next, full-size figures, tables with the Word book's alignment, continue reading, select-to-ask.
  - Gap or cover: R-CONTENT-002 to R-CONTENT-006, R-SITE-009, R-ASK-005, R-PERF-002.
- **CAP-23** (impact 3, covered): Ask: cached sample questions, thumbs, cite chips, shared thread, ⌘I.
  - Gap or cover: R-ASK-004, R-ASK-009, R-ASK-010.
- **CAP-24** (impact 3, covered): ⌘K palette, theme switch, Team page, tutorial `/how-its-built`, quote of the week.
  - Gap or cover: R-CONTENT-013, R-SITE-001, R-WRITE-002, R-CONTENT-022, R-SITE-012.
- **CAP-25** (impact 3, waived): Dropped by the author: self-assessment, Operations Score, cost calculator, SLA builder, maturity, cluster KPI, Guide map, Homelabs, the Signal design.
  - Gap or cover: SCOPE-9, R-TOOL-001, R-REPO-011, SCOPE-8.
  - Waiver: The author's scope decisions of 2026-11-26 to 2026-11-30, as the before and after names them.
- **CAP-26** (impact 3, not live): RSS or any feed.
  - Gap or cover: None exists on isvara.io today (checked: `/rss.xml`, `/feed`, `/feed.xml` and `/atom.xml` answer 404).
  - Waiver: Not a regression.
- **CAP-27** (impact 3, covered): Vercel project settings: domains `isvara.io` and `isvara.vercel.app`, no routes, no drains, no custom firewall.
  - Gap or cover: Nothing to carry over; R-PROTECT-001 adds the firewall.

## Proposed requirements

- R-DEPLOY-006: the switch keeps the production stores and keys, and sets the new keys first
  - Closes CAP-01, CAP-08; milestone M7; goes in isvara's [deployment.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/deployment.md).
- R-SITE-006 extended: the resources, and a clear answer to a call of a removed tool
  - Closes CAP-02; milestone M7; goes in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/site.md).
- R-SITE-016: every indexable page has its own title, description, canonical, structured data and share image, and a place in the sitemap and `llms.txt`; `robots.txt` stays open to every crawler
  - Closes CAP-04; milestone M7; goes in isvara's site.md.
- R-TOOL-008: the health check's downloads, class of service, counters file and anonymised export stay as they are until R-TOOL-006
  - Closes CAP-05; milestone M7; goes in isvara's [tools.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/tools.md).
- R-PROTECT-010: `Permissions-Policy` stays; the policy lets the measurement script run
  - Closes CAP-06, CAP-07; milestone M5; goes in isvara's [protection.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/protection.md).
- R-SITE-017: telemetry is best-effort and states each counter; the admin digest shows what it shows today; the visits counter follows the author's line
  - Closes CAP-08, CAP-09, CAP-10; milestone M7; goes in isvara's site.md.
- R-SITE-005 extended: each download keeps its address and its count
  - Closes CAP-11; milestone M7; goes in isvara's site.md.
- R-ASK-013: Ask stops an answer that repeats itself
  - Closes CAP-13; milestone M5; goes in isvara's [ask.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/ask.md).
- R-SITE-018: every score and health check, on screen and in its downloads and its MCP answer, says it is not an official assessment
  - Closes CAP-14; milestone M6; goes in isvara's site.md.
- R-TOOL-009: each kept tool keeps its copy and print exports
  - Closes CAP-15; milestone M6; goes in isvara's tools.md.
- R-TOOL-007 extended: the console's static files answer 404 too
  - Closes CAP-16; milestone M6; goes in isvara's tools.md.
- R-SITE-019: an unknown address shows a page that leads home
  - Closes CAP-18; milestone M7; goes in isvara's site.md.

Open for the author's input: CAP-10 (whether the visits counter leaves the header), CAP-12 (whether Ask needs a lookup of Broadcom's exact page), CAP-20 (waive the local run).
