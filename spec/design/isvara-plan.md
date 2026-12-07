# isvara.io plan

The design of the rebuilt isvara.io for release 1.0. It replaces the earlier draft, which listed 47 features under ten visitor reasons (replaced by SCOPE-9 in the [brief](../brief.md)). The author delegated the remaining choices to Claude on 2026-11-26; they are recorded here as design choices, with their reasons. Feature by feature, with what changes from today's site: [isvara-before-and-after.md](isvara-before-and-after.md). To change one, write under it or open a question. IDs are explained in the [glossary](../glossary.md).

## Purpose

- The public place where VMware administrators and architects learn to master the operation of a private cloud, ask an expert, practise, and write in with corrections. It is never installed or copied by customers.
- The goal: recognised worldwide as the authority on large-scale private cloud performance and capacity management, based on VCF ([intent](../brief.md)).
- The problem to solve: nothing brings people back today, and they cannot tell what has changed.
- The look and feel stay; the functionality is new; the old site goes (Q-WS-44).

## Return reasons

The author's answer to what would bring an administrator back weekly (2026-11-26): tools, an expert to ask, and learning. News is not a reason. Every part of the site serves one of these, or helps people find out that something new is there.

| Reason | Served by |
|---|---|
| Learning | The Book with its four ways in and courses, infographics, the quiz and its mastery map |
| An expert to ask | Agent E2, with screenshots and CSV files |
| Tools | Calculators and checks built on Agent E2's catalog |
| Knowing what changed | A weekly summary, posted where the audience already is |

## Content and its source

- Every page about the knowledge is an AI rewrite of an Agent E2 knowledge file, so isvara.io holds no knowledge of its own (Q-WS-18, Q-WS-42). Every knowledge file is used, drafts included (Q-WS-10).
- The rewrite keeps every fact and number of the file, adds none, keeps its sections, turns its misconceptions into a "Common misreadings" box, and follows the writing rules (DESIGN-7). Each page passes checks before it is published: numbers, sections, misreadings, wording, links, and a judge looking for claims the file does not support.
- A page shows its source: a link to the knowledge file, with the note that it is written for an AI model to read (Q-WS-45).
- Pages are rebuilt weekly from the knowledge commits of that week, and only the changed files are rewritten.
- The books, spreadsheets and diagrams are the author's own living work. They stay downloadable, with their "last updated" date, refreshed weekly (Q-WS-55). When they change, an AI comparison with Agent E2's knowledge lists only the disagreements for the author to settle.

## Structure

- **The SP5 framework, then three learning paths** as the navigation. The framework (strategy, SLA, the operating model) is read in its own order. The paths are Object (Guest OS, VM, ESXi, cluster, datastore, with the products by their objects), Technology (CPU, memory, storage, network) and Operations (performance, capacity, availability and configuration; security and value are read with the framework). Each path starts a route that branches to the other two, three levels deep ([knowledge model](knowledge-model.md)).
- **Crossings:** a reader narrows by any path and then by the others, for example CPU, then the cluster, then performance. Every narrowing has its own address and can be bookmarked.
- **Where the reader is:** the left list with the chapter in view marked, the previous and next page, and a link wherever it names another chapter. No trail, line of courses or date above the title (the author, 2026-12-07, [round 10](../author-input/interview-round-10.md)).
- **Scale:** after release 1.0 ([SCOPE-16](../brief.md)), the reader says once whether their estate is small or large; "At large scale" notes are shown first for large estates.
- **Search:** one box over the Book, its figures, the glossary, misreadings and metric names, with the words people use mapped to the knowledge base's terms. An advanced switch allows regular expressions.

## Features

| Feature | Decision | Note |
|---|---|---|
| Home page | Rebuild | The three paths, Ask, search, this week's changes, the quote of the week and its quiz |
| Articles | New | One per knowledge file, with source link and reading time |
| Infographics | New, core | Generated SVG with text underneath; first: the I/O path |
| Ask Agent E2 | Rebuild | Replaces AskIO; conversations, screenshots, CSV files, sources |
| Write to us | New | Email and LinkedIn messages: corrections, additions, feedback, stories |
| Quiz and mastery map | New | Rounds by path; shows strong and weak lenses |
| 2am game | Keep | Debriefs cite the Book; numbers checked against the knowledge |
| Calculators | Rebuild | Numbers from Agent E2's catalog; capacity planner first |
| RVTools health check | Keep | Each check grounded in a catalog row or a file |
| Fleet Console | Hidden | Back once its checks come from the catalog |
| Your own vCenter | New, last (M9) | A copy of the Fleet Console's features; synthetic data |
| What's New | New | A weekly summary; also posted to the audience's channels |
| Manual | New | A step-by-step guide to build your own private cloud on premises: Basic Deployment and Full Deployment |
| Downloads | Keep | Books, spreadsheets, diagrams; weekly refresh |
| MCP endpoint | Keep | Its ask tool calls Agent E2 |
| Old `/read` links | Keep | The Book keeps today's addresses |
| Operations Score | Drop | Replaced by the KPIs the VCF vCommunity Adapter publishes |
| Self-assessment | Drop | The quiz's mastery map replaces it |
| SLA builder | Drop | No source in Agent E2's knowledge |
| Cost calculator | Keep, rebuilt | The author, 2026-12-06: back as a guided flow; Agent E2 gets a file for its method |
| Podcast | Drop | Agreed with the author, 2026-11-26 |
| Team | Keep | Unchanged |
| Homelabs | Drop | The author no longer needs it, 2026-11-28 (R-REPO-011 in isvara's [clean-up.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/clean-up.md)) |

## Ask Agent E2

- A conversation over several turns. Agent E2 may ask for more: another screenshot, a CSV file, a longer history, the way the author probes wider and deeper.
- Screenshots and CSV files can be attached (Q-WS-I1). The visitor removes IP addresses and host names first and confirms it in a box; a CSV file that seems to hold an IP address gets a reminder. No masking in 1.0 (PRINCIPLE-3). isvara.io keeps no copy of an attachment.
- Each answer lists its sources as links to the Book's sections or the knowledge files it used.
- While Agent E2 works, the visitor sees its stage ("reading the knowledge base", "checking the answer") and the time so far, and a message if it stops responding (Q-WS-57).
- A question about design, installation or upgrades gets a short reply that Agent E2 covers operations, with a pointer to Broadcom's documentation (SCOPE-2).

## Messages from readers

From release 1.0 (DESIGN-11):

- **How:** every message comes by email or a LinkedIn message: feedback, a correction, an addition, a question, a compliment or a story. A survey is a LinkedIn poll. The site has no form, queue or upload for them.
- **Where:** "Write to us" on `/team` lists the kinds with their subject lines; a correction goes through "Write to us" in the footer; "Report a mistake" left the page of the Book on the author's word of 2026-12-07 ([round 10](../author-input/interview-round-10.md)).
- **Spam:** the address is for isvara.io alone and forwarded; no page's HTML holds it, the browser builds it on a click, and the mail provider filters what still arrives; one setting replaces it.
- **A reader's question:** once accepted, it becomes knowledge, and its answer reaches the site through Ask and, when the author adds it, the Book, listed in What's New as "Asked by a reader". The sender's own words and images are never shown (RISK-11).
- **Credit:** on request, a name linked to the sender's profile, on the page and in What's New, and a tag in the weekly post when asked.
- **Kept:** nothing on the site.

## Practice

- **Quiz:** short rounds of multiple-choice questions on one path or crossing, from a pool, so a visitor can come back. Each wrong answer links to the section that explains it.
- **Mastery map:** the paths as a grid, filled in as the visitor proves each part, showing which lens is weak ("strong in how CPU works, weak in how it is measured"). Kept in the visitor's browser; no account.
- **Comparing scores:** as anonymous percentiles ("you beat 78% of visitors on this round"), and a share card for LinkedIn. There is no global board and no board for an event (round 6), because an open-book quiz proves little at the top and an anonymous board attracts abuse.
- **Quiz:** one set of questions, Agent E2's short Level 4 questions; a play of 10 drawn from the pool (SCOPE-10). Requirements: isvara's [practice.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/practice.md).
- **Quiz of the week:** five questions on the quote of the week, with a score to share; on the home page (isvara's [design-directions.md](https://github.com/e1-rahabok/isvara/blob/main/design/design-directions.md), section The rhythm of a visit).

## Knowing what changed

- A weekly summary of what changed in the knowledge and on the site, including corrections, marked as such.
- Claude drafts the week's post; the author posts it to LinkedIn, X, Reddit and VMUG channels (Q-WS-16).
- Each page of the Book shows "last changed" and, when there is one, "corrected on".
- An email newsletter waits until after 1.0: it needs a provider and the visitor's consent.

## Protection

| Threat | Protection |
|---|---|
| A flood of requests | Vercel's platform protection and firewall rate limits; an "under attack" switch |
| Bots | An invisible bot check before Ask; a hidden field bots fill in; no form for messages |
| One visitor submitting endlessly | Limits on Ask per hour and day |
| A huge file | Signed upload to storage with a size limit (DESIGN-12) |
| A disguised file | PNG, JPEG and CSV only, checked by content; image metadata removed |
| Pornographic or violent images | A model call checks each image is an IT screenshot; others are deleted unseen |
| Instructions hidden in text | The injection guard before Agent E2; messages are read as data |
| Cost | A daily ceiling on model calls within US$50 a month |
| Anything unforeseen | One switch closes Ask without a redeploy |

The exact Vercel features and limits are checked against the current plan before building.

## Budget and hosting

- isvara.io must stay within US$50 a month on Vercel AI Gateway after go-live (CONSTRAINT-1).
- Where the public Agent E2 runs is chosen after measuring start-up time and cost per answer on the two options: a Vercel Python function or a small container host (Q-WS-4). A container host is preferred, because Agent E2 keeps answer jobs in memory.

## Measures

- **Search visibility,** from Google Search Console: position and impressions for about 20 searches that define the field, monthly.
- **Returning visitors and questions asked,** from the site's counters and question log, monthly.
- **Messages** accepted into the knowledge, counted by the author.

## Order of work

The milestones of [ROADMAP.md](../../ROADMAP.md), detailed in the [before and after](isvara-before-and-after.md):

1. M4 reading: the Book with its four ways in and courses, search, the link checks, the first infographic (the I/O path), old links redirected.
2. M5 Ask and reader messages: Ask Agent E2 with protection; messages by email and LinkedIn.
3. M6 practice and tools: quiz, quiz of the week, mastery map; calculators rebuilt on the catalog.
4. M7 switch-over: What's New, the manual, the header and home page, and the switch from the parallel site in one release (DESIGN-29).
