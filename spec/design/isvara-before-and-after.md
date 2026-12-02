# isvara.io before and after

The change to isvara.io in release 1.0, feature by feature: what the site does today, what it will do, and who decided it. The author asked for this document to review before anything is built (answer to Q-WS-41, [interview round 1](../author-input/interview-round-1.md)). The requirements of milestones M4 to M7 in [ROADMAP.md](../../ROADMAP.md) are written from it, and M4 starts only after the author's review. The plan it details is [isvara-plan.md](isvara-plan.md); IDs are explained in the [glossary](../glossary.md).

## Basis of each decision

Each item names its basis:

- **Author:** the author's own answer or decision, with its ID.
- **Round 2:** decided by Claude at the author's request on 2026-11-26 ([interview round 2](../author-input/interview-round-2.md)), with its ID.
- **Claude's call:** decided in this document, with its reason, under the author's delegation of the plan's details ([isvara-plan.md](isvara-plan.md)). These are the items to review first.

To review: write "Reviewed" under the heading Review at the end, or name a feature and the change.

## The site in one view

- **Before:** a reading site over the author's five books (the Executive Summary and Parts 1 to 4), converted from Word into HTML chapters. AskIO answers from the whole book in its context. Ten tools, an RVTools health check, the 2am game and downloads sit around it.
- **After:** the Book, the author's Word book, read in its order or as a course per topic through the three learning paths. Agent E2 answers questions. Visitors contribute corrections and files, practise with a quiz and an exam, and see what changed each week. The books stay downloadable.
- **Kept:** the two themes, light and dark; the 2am game, the RVTools health check, downloads, the MCP endpoint and Team.
- **Changed look:** the Signal design gives way to a look drawn from the content, chosen in isvara's [design-directions.md](https://github.com/e1-rahabok/isvara/blob/main/spec/design-directions.md): a page opens with a common misreading, struck through, then what is true and the evidence (Author, SCOPE-8, 2026-11-28).
- **Gone:** the book reader, AskIO, the Operations Score, the self-assessment, the cost calculator and the SLA builder (Author, SCOPE-9); Homelabs, removed already in M2 (Author, R-REPO-011).
- **What a visitor sees:** who comes and why, how a first visit and a return differ, the addresses to bookmark, the site map, the header and menu, a wireframe of each page and the seven journeys through them are drawn in isvara's [visitor-experience.md](https://github.com/e1-rahabok/isvara/blob/main/spec/visitor-experience.md), and each journey is tested by [journeys.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/journeys.md). This document lists the features; that one shows how a visitor moves through them. Review both together (DEPENDENCY-3).

## Knowledge presented for the web

The author called this the hard part: the book as HTML pages wastes the web, and the site should offer several ways to slice the knowledge (answer to Q-WS-43). The Book stays the author's Word book, one coherent guide, and the web gives it four ways in, courses and links everywhere (Author, Q-WS-142; DESIGN-3). The structure, with the CPU course, is isvara's [book-structure.md](https://github.com/e1-rahabok/isvara/blob/main/spec/book-structure.md), reviewed by the author before any page is made.

### Pages of the Book

- **Before:** a chapter page is a slice of a book, up to about 25,000 words, at `/read/<book>/<page>`.
- **After:** the same pages at the same addresses, with the Word book's own text, tables and figures, converted each week from the books in the media store (Author, Q-WS-142).
- **Where the reader is:** a trail (the Book, the Part, the chapter), the previous and next page in the book's order, the courses that use the page, and, when the reader came from a course, the lesson and "Next lesson". Claude's call: the author asked for links everywhere.
- **Links:** where a page names another chapter or section by its title, the title links to it (Author, 2026-11-29).
- **Figures:** open at full size, with their captions.
- **Dates:** "last changed", and "corrected on" when the weekly summary marked a change as a correction (the [plan](isvara-plan.md), SCOPE-9).
- **Ask about this page:** opens Ask with the chapter and section named (Round 2, Q-WS-97).
- **Numbers:** the Book's own. Each week the refresh lists the limits it states that differ from Agent E2's catalog, for the author (RISK-6). Claude's call: the author decides which one to correct.

### Courses: one topic in teaching order

- **Before:** `/guide` shows a node map of the five books and their chapters.
- **After:** `/learn` opens the Book in its order, the SP5 framework in its order, and three starts: Object, Technology and Operations (Author, SCOPE-9). Each start branches to the other two, three levels deep, for example `/learn/vm/cpu/performance`, and every route ends at the same pages of the Book.
- **Lessons:** how it works, how it is measured, how its performance is managed, how its capacity is managed, when it goes wrong, check yourself; the four lenses of the [knowledge model](knowledge-model.md), with management taken as performance and capacity, give the order (Author, 2026-11-29: "proper training material").
- **Each lesson:** what the reader will be able to do, what to read first, and the Book's sections in order. A lesson the Book lacks says so and offers "Know this area? Write to us".
- **Crossings:** a course narrows by the other two paths, each narrowing with its own address, for example `/learn/vm/cpu/performance` (the [plan](isvara-plan.md), SCOPE-9).
- **Review first:** each course is outlined in the structure for the author's review, then built on the parallel site for the author to read, before the next one (Author, 2026-11-29).
- **No labels of depth and no counts** on any page (Author, 2026-11-29).

### Search

- **Before:** the ⌘K palette scans the books' headings and text.
- **After:** the palette searches the Book's sections and figures, and the glossary, misreadings and metric names of Agent E2's export. The words people use map to their terms through Agent E2's `user-terms` catalog. A switch allows regular expressions (the [plan](isvara-plan.md), SCOPE-9).
- Claude's call: the index is built at build time in the browser bundle, with no search service, as today.

### Infographics

- **After:** a core feature (Author, SCOPE-9). Each is an SVG drawn by code, with its text underneath, citing the sections of the Book it draws on. The first is the I/O path, from application to array.
- Claude's call: the author reviews each before it is published.

### Agent E2's knowledge on the site

- **Where it shows:** Ask's answers, search's terms, the tools' numbers, and a knowledge file at `/knowledge/<id>` opened from a citation where the Book has no section, with the note that it is written for an AI model (Author, Q-WS-45).
- **Where it does not:** no page of the Book is written from it (Author, Q-WS-142).

## Feature by feature

### Pages that go

| Feature | Before | After | Basis |
|---|---|---|---|
| Guide map | `/guide`, `/guide/<book>`, `/map` | Redirect to `/learn` | Claude's call |
| Self-assessment | `/assess`, `/result` | Gone; the mastery map replaces it | Author, SCOPE-9 |
| Operations Score | `/tools/ops-score` dial | Gone | Author, SCOPE-9; Q-WS-49 |
| SLA builder | `/tools/sla-builder` | Gone | Author, SCOPE-9 |
| Cost calculator | `/tools/cost-calculator` | Gone | Author, SCOPE-9 |

- **Redirects:** `/guide`, `/guide/<book>` and `/map` go to `/learn`; the `/read` addresses stay (Q-WS-142). Every redirect is permanent, so search engines move their links.

### Ask

- **Before:** AskIO at `/ask`: Gemini 2.5 Flash or Flash-Lite with the whole book in its context, cite chips to `/read`, the ops-score pill, four cached sample questions, thumbs up and down.
- **After:** Ask Agent E2 at `/ask` (Author, DESIGN-1, SCOPE-8):
  - a conversation over several turns, where Agent E2 may ask for another screenshot, a CSV file or a longer history;
  - up to 5 screenshots of 5 MB and 3 CSV files of 2 MB, with a box the visitor ticks to confirm IP addresses and host names are removed (Round 2, Q-WS-95; Author, DESIGN-11);
  - the stage and the time so far while Agent E2 works, read every 10 seconds, and a message when it stops responding (Author, ASSUMPTION-2; R-ASK-002);
  - sources as links to the Book's section or the knowledge file, with its note (Author, Q-WS-45; R-CONTENT-024);
  - Day 0 and Day 1 questions answered with a pointer to Broadcom's documentation (Author, SCOPE-2);
  - thumbs up and down kept, stored with the question, the answer and Agent E2's trace ID (Round 2, Q-WS-61).
- **Kept from AskIO:** select-to-ask on a page of the Book, the Ask button and ⌘I, the shared thread across pages, the names of an RVTools report swapped for stand-ins before they leave the browser.
- **The injection guard** stays in isvara.io, before Agent E2 is called (Author, Q-WS-47, SCOPE-8): the pre-scan and the fenced user turn. Rule 4 of AskIO's prompt, the layer that stops an attack today, loses its place when Agent E2 writes the prompt. In its place, one small model call reads the fenced turn before Agent E2 and flags an instruction aimed at the assistant; a flagged question gets a fixed reply. The two eval batteries are rewritten for Agent E2, and a page for people explains the guard and the batteries (Author, Q-WS-136, DESIGN-10; the question's text in [round 6](../author-input/interview-round-6.md)).
- **Where Agent E2 runs:** measured in M5 on a Vercel Python function and a small container host; a container host is preferred, since answer jobs live in memory (Author, Q-WS-4; Round 2, Q-WS-94). It answers only calls carrying isvara.io's secret (Round 2, Q-WS-98).
- **Sample questions:** four, answered by Agent E2 ahead of time and served from a cache, as today. Claude's call: a first visitor sees an answer at once, at no model cost.

### Messages from readers

- **Before:** none.
- **After:** email and LinkedIn messages only (Author, 2026-11-29; DESIGN-11): "Write to us" on `/team` with the six kinds and their subject lines; "Report a mistake" on each page of the Book opens the visitor's mail program with the page filled in. No form, queue, upload or admin page.
- **Spam:** an address for isvara.io alone, never in a page's HTML, built by the browser on a click, filtered by the mail provider, replaced by one setting (Claude's call).
- **Credit:** a name linked to a profile on request, on the page and in What's New (Author, DESIGN-11).
- **Kept:** nothing on the site.

### Protection

All from the plan's Protection table (Author, DESIGN-12; Round 2, Q-WS-61, Q-WS-104, Q-WS-105):

- Vercel's firewall rate limits, 60 requests a minute per address (Claude's call), and an "under attack" switch against floods.
- An invisible bot check and a hidden field before Ask.
- 10 questions an hour and 30 a day per address.
- Files checked by content, image metadata removed, and every image checked by a model to be an IT screenshot.
- A daily stop on model spending of about US$1.65, within US$50 a month on the gateway, counted from tokens and a price table, over Ask and isvara.io's own model calls; the weekly rewrites report their cost in their pull requests (Claude's call for the counting).
- One switch that closes Ask without a redeploy.

### Practice

- **Before:** the 2am game, and five practice questions inside the self-assessment.
- **After:** `/practice` holds four things (Author, SCOPE-9):
  - **Quiz:** short rounds on one path or crossing, drawn from a pool so a visitor can come back; each wrong answer links to the section that explains it.
  - **Mastery map:** the paths as a grid against the four lenses, filled in as the visitor proves each part ("strong in how CPU works, weak in how it is measured"), kept in the browser.
  - **Exam:** `/exam`, ten very hard questions, options as in Agent E2 with every correct one ticked, +3 and −1, dated (Author, SCOPE-10; Round 2, Q-WS-109 to Q-WS-118; requirements in isvara's [exam.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/exam.md)).
  - **Daily question:** one question a day for everyone, with the share of visitors who got it right, on the Practice page.
  - **Quiz of the week:** five questions on the quote of the week, with a score to share, on the home page.
  - **2am game:** kept; its debriefs cite the Book, and its numbers are checked against the knowledge files. Its nightly board, one per UTC day, stays as it is. Claude's call: SCOPE-9's dropped global board is the quiz's.
- **Comparing scores:** anonymous percentiles and a share card; no global board and no event board (Author, SCOPE-9; round 6).
- **Quiz questions:** Agent E2's short Level 4 questions, as written there, never written fresh unless the author says so (the author, 2026-12-02); each with the fingerprints of the files it cites, checked by a judge, and stopped from building when a cited file changes, as the exam's are (Round 2, Q-WS-112). Multi-select with exact-match scoring, as in Agent E2. Claude's call: the pool is every short question that cites a file, 71 of 167 today within 100 words; the exam takes the 10 shortest of the 26 within 70 words, so a small topic offers no round; the author reviews the exam's ten.
- **Header:** the exam sits in Practice beside the 2am game. Claude's call: the new header has one entry for practice (see Header and home page).

### Tools

Each tool stays only where Agent E2 holds its knowledge (Author, DESIGN-2; Q-WS-50 left the list to this document).

| Tool | After | Basis |
|---|---|---|
| Capacity planner | Rebuilt on the catalog and Agent E2's capacity model; first | Author, SCOPE-9 |
| Failover capacity | Kept; cites the Book's sections | Claude's call |
| Super metric builder | Kept; metric keys and presets from Agent E2's files | Claude's call |
| Dashboard blueprint | Rebuilt from Agent E2's dashboard files | Claude's call |
| Cluster KPI | Gone in release 1.0 | Claude's call |
| Maturity | Gone with the self-assessment | Claude's call |
| Advanced troubleshooting | Kept, as the author's talk; cites the Book | Claude's call |
| RVTools health check | Kept; each check grounded in a catalog row or a file | Author, SCOPE-9 |
| Fleet Console | Hidden until its checks come from the catalog | Author, SCOPE-9; Round 2, Q-WS-107 |
| Your own vCenter | New, last (M9): a copy of the Fleet Console, no guide checks | Author, 2026-11-29; SCOPE-20 |

- **Failover capacity:** its arithmetic is the cluster's hosts and admission control, which Agent E2's cluster files explain; it holds no threshold of its own.
- **Super metric builder:** its metric keys and presets come from the knowledge files that name VCF Operations keys and hold super-metric examples; a key no file names is typed by the reader, as today.
- **Dashboard blueprint:** its personas and dashboards come from Agent E2's `sp5-framework/outputs` files, so its content has one master.
- **Cluster KPI:** a second copy of the KPI scoring, which the VCF vCommunity Adapter implements and Agent E2 explains (DESIGN-4). The Book explains each KPI's parts; Ask answers from the catalog. Revisit after release 1.0 with a check against the adapter's scoring.
- **Maturity:** its fifteen questions are isvara.io's own knowledge; an organisation's SP5 maturity needs files in Agent E2 first, after release 1.0.
- **Advanced troubleshooting:** a talk, like the downloads, the author's own work; it computes nothing.
- **RVTools health check:** a check with five catalog limits shows the band those limits give its value; a check whose section of the Book gives one limit shows red or green; a check with neither shows as "to review". Each cluster shows how many checks sit in each band, and the 0 to 100 cluster score goes with the Operations Score curve and the Cluster KPI weights it was built on. Claude's call: a band read from the catalog's limits needs no scoring code, so isvara.io holds no copy of the KPI scoring, for the reason Cluster KPI goes. The Contention area used the Operations Score curve. After, a counter is scored only where the catalog has a row for the same metric and statistic: CPU Ready and disk latency have peak rows; memory latency and a count of dropped packets have none today, so they show unscored, as "to review". Claude's call for the Contention area, since the curve goes.

### MCP endpoint

- **Before:** `ask_isvara`, `ops_score`, `health_check`, `fleet_view`, and the books as resources.
- **After (Author, SCOPE-9; Q-WS-52 left it to this document):**
  - `ask_isvara` calls Agent E2 through the same guard and limits as Ask;
  - `ops_score` goes with the Operations Score, in M6;
  - `health_check` stays, scored as the health check is;
  - `fleet_view` is hidden with the Fleet Console;
  - the resources are the Book's chapters and the catalog of the export.
- Claude's call for `fleet_view`: it opens a page that is hidden.

### The weekly What's New page

- **Before:** nothing tells a returning visitor what changed (the failure named in [brief](../brief.md)).
- **After:** `/whats-new`, one entry a week: the pages of the Book added, changed and corrected, and the site's own changes. Claude drafts the week's post; the author posts it to LinkedIn, X, Reddit and VMUG channels (Author, Q-WS-16; SCOPE-9 through the plan).
- An email newsletter comes after release 1.0 (the [plan](isvara-plan.md), SCOPE-9).

### Manual

- **After:** `/manual`: how customers take the product (Agent E2, the VCF vCommunity Adapter and PCM, with the workspace), the two ways to deploy, and copying each repository privately, since a fork of a public repository is public (Author, SCOPE-3).
- Claude's call: the manual explains and links to each repository's own install steps and copies none of them, so the steps have one master.

### Downloads

- **Kept:** the books, spreadsheets, diagrams and sample reports, with "last updated" dates, refreshed weekly from Vercel Blob (Author, Q-WS-55).
- **Changed:** the weekly workflow stops converting the books into pages (Round 2, Q-WS-108).
- **New:** when a book changes, an AI comparison with Agent E2's knowledge lists only the disagreements for the author to settle (the [plan](isvara-plan.md), SCOPE-9).

### Team

- Kept unchanged (the [plan](isvara-plan.md), SCOPE-9). Homelabs was removed in M2 at the author's request (R-REPO-011 in isvara's [clean-up.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/clean-up.md)).

### Header and home page

- **Before:** Guide, Tools, Health check, Score, 2am, MCP and Team, then the visits counter and Download.
- **After:** Learn, Ask, Practice, Tools and What's New in the header, then search, the visits counter, the theme switch and Download. Write to us, the manual, MCP and Team sit in the footer and the menu. Claude's call: the header carries the plan's four return reasons (learning, an expert to ask, tools, knowing what changed) and practice.
- **Home page:** the three paths, Ask, search, this week's changes, the quote of the week and its quiz (the [plan](isvara-plan.md), SCOPE-9; a weekly visit, the author, 2026-11-29).

### Behind the pages

- **Telemetry:** the question log, visits, feedback, downloads and tool usage stay, best-effort as today. The question log adds the answer, the trace ID and the rating (Round 2, Q-WS-61).
- **SEO:** every page of the Book and every course gets its own title, description and canonical address, structured data, and a place in the sitemap and `llms.txt`, under the rules isvara.io follows today. Claude's call: the same rules, applied to the new pages.
- **Switch-over:** built on a branch with a Vercel preview and switched in one release (Author, SCOPE-8; Q-WS-55).
- **isvara's own rules:** its CLAUDE-PROJECT.md describes the "load-and-ask" design without a retrieval pipeline. That design retires, and the file is rewritten in M4's first pull request (Author, Q-WS-48).

## Order of the build

The plan's order, mapped to the milestones:

1. M4 isvara.io reading: the Book with its courses, search, the link checks, the first infographic, redirects from old addresses.
2. M5 Ask and reader messages: Ask Agent E2 with protection, the public Agent E2's host, messages by email and LinkedIn.
3. M6 isvara.io practice and tools: quiz, quiz of the week, mastery map, exam, daily question, the tools of the table above.
4. M7 isvara.io switched over: home page, What's New, manual, header, downloads, MCP, the switch from the preview.

## Review

Reply:
