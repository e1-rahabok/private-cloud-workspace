# isvara.io plan

The design of the rebuilt isvara.io for release 1.0. It replaces the earlier draft, which listed 47 features under ten visitor reasons (replaced by SCOPE-9 in the [brief](../brief.md)). The author delegated the remaining choices to Claude on 2026-11-26; they are recorded here as design choices, with their reasons. Feature by feature, with what changes from today's site: [isvara-before-and-after.md](isvara-before-and-after.md). To change one, write under it or open a question. IDs are explained in the [glossary](../glossary.md).

## Purpose

- The public place where VMware administrators and architects learn to master the operation of a private cloud, ask an expert, practise, and contribute. It is never installed or copied by customers.
- The goal: recognised worldwide as the authority on large-scale private cloud performance and capacity management, based on VCF ([intent](../brief.md)).
- The problem to solve: nothing brings people back today, and they cannot tell what has changed.
- The look and feel stay; the functionality is new; the old site goes (Q-WS-44).

## Return reasons

The author's answer to what would bring an administrator back weekly (2026-11-26): tools, an expert to ask, and learning. News is not a reason. Every part of the site serves one of these, or helps people find out that something new is there.

| Reason | Served by |
|---|---|
| Learning | The three learning paths, articles, infographics, the quiz and its mastery map |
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

- **Three learning paths** as the navigation: Architecture (CPU, memory, storage, network), IT management (the five pillars: availability, performance, security, capacity, value), and Product (vSphere, vSAN, NSX, VCF Operations, Kubernetes, Windows, Linux, each by object type). They come from the knowledge files' tags ([knowledge model](knowledge-model.md)).
- **Crossings:** a reader narrows by any path and then by the others, for example CPU, then performance, then the cluster. Every narrowing has its own address and can be bookmarked.
- **Where the reader is:** a trail at the top of each article, chips for its other paths, the neighbouring articles in its topic, and "read with" links at the end.
- **Scale:** after release 1.0 ([SCOPE-16](../brief.md)), the reader says once whether their estate is small or large; "At large scale" notes are shown first for large estates.
- **Search:** one box over articles, the glossary, misreadings and metric names, with the words people use mapped to the knowledge base's terms. An advanced switch allows regular expressions.

## Features

| Feature | Decision | Note |
|---|---|---|
| Home page | Rebuild | The three paths, Ask, search, this week's changes, the correction of the week and its quiz |
| Articles | New | One per knowledge file, with source link and reading time |
| Infographics | New, core | Generated SVG with text underneath; first: the I/O path |
| Ask Agent E2 | Rebuild | Replaces AskIO; conversations, screenshots, CSV files, sources |
| Contribute | New | A correction, a link, a screenshot or a file, for review |
| Quiz and mastery map | New | Rounds by path; shows strong and weak lenses |
| Exam | New | Ten very hard questions; marks lost for a wrong answer |
| 2am game | Keep | Debriefs cite articles; numbers checked against the knowledge |
| Calculators | Rebuild | Numbers from Agent E2's catalog; capacity planner first |
| RVTools health check | Keep | Each check grounded in a catalog row or a file |
| Fleet Console | Hidden | Back once its checks come from the catalog |
| Your own vCenter | New, last (M9) | A copy of the Fleet Console's features; synthetic data |
| What's New | New | A weekly summary; also posted to the audience's channels |
| Manual | New | Copying the product privately; the two ways to deploy |
| Downloads | Keep | Books, spreadsheets, diagrams; weekly refresh |
| MCP endpoint | Keep | Its ask tool calls Agent E2 |
| Old `/read` links | Redirect | To the article that covers the same section |
| Operations Score | Drop | Replaced by the KPIs the VCF vCommunity Adapter publishes |
| Self-assessment | Drop | The quiz's mastery map replaces it |
| Cost calculator, SLA builder | Drop | No source in Agent E2's knowledge |
| Podcast | Drop | Agreed with the author, 2026-11-26 |
| Team | Keep | Unchanged |
| Homelabs | Drop | The author no longer needs it, 2026-11-28 (R-REPO-011 in isvara's [clean-up.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/clean-up.md)) |

## Ask Agent E2

- A conversation over several turns. Agent E2 may ask for more: another screenshot, a CSV file, a longer history, the way the author probes wider and deeper.
- Screenshots and CSV files can be attached (Q-WS-I1). The visitor removes IP addresses and host names first and confirms it in a box; a CSV file that seems to hold an IP address gets a reminder. No masking in 1.0 (PRINCIPLE-3). isvara.io keeps no copy of an attachment.
- Each answer lists its sources as links to the articles and the sections it used.
- While Agent E2 works, the visitor sees its stage ("reading the knowledge base", "checking the answer") and the time so far, and a message if it stops responding (Q-WS-57).
- A question about design, installation or upgrades gets a short reply that Agent E2 covers operations, with a pointer to Broadcom's documentation (SCOPE-2).

## Contributions

From release 1.0 (DESIGN-11):

- **What can be sent:** a correction, an addition, something to review or a question (with the sender's answer if they have one), in one area, with a note, one link and up to three files.
- **Screen:** before anything is stored, a model refuses spam, advertising, explicit or abusive text, hidden instructions and text unrelated to private cloud; nothing refused is kept.
- **A reader's question:** once accepted, it becomes knowledge, and its answer reaches the site through the article it changes, listed in What's New as "Asked by a reader". Readers never answer readers on the site, and their own words and images are never shown (RISK-11).
- **Where it goes:** a private queue. Nothing is published automatically. Each week AI sorts the queue and the author decides; an accepted item becomes a source note in agent-e2, with credit if the contributor gave a public profile link.
- **Credit:** on request, a name and one public profile link, checked by the author; shown on the article, in What's New and on `/contributors` (no ranks, no company, no country), with a badge to post and a tag in the weekly post with consent.
- **Agreement:** "By submitting, you confirm that you may share this, that it holds no confidential customer data, and that it may be used, changed and published in Agent E2 and isvara.io, with credit if you give a profile link."
- **Kept:** files until processed, and at most 30 days; no IP address with a contribution.

## Practice

- **Quiz:** short rounds of multiple-choice questions on one path or crossing, from a pool, so a visitor can come back. Each wrong answer links to the section that explains it.
- **Mastery map:** the paths as a grid, filled in as the visitor proves each part, showing which lens is weak ("strong in how CPU works, weak in how it is measured"). Kept in the visitor's browser; no account.
- **Comparing scores:** as anonymous percentiles ("you beat 78% of visitors on this round"), and a share card for LinkedIn. There is no global board and no board for an event (round 6), because an open-book quiz proves little at the top and an anonymous board attracts abuse.
- **Exam:** ten short, very hard questions; a wrong answer loses marks and a blank scores 0 (SCOPE-10). Requirements: isvara's [exam.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/exam.md).
- **Daily question:** one question a day, with how many visitors got it right, on the Practice page only.
- **Quiz of the week:** five questions on the correction of the week, with a score to share; on the home page (isvara's [design-directions.md](https://github.com/e1-rahabok/isvara/blob/main/spec/design-directions.md), section The rhythm of a visit).

## Knowing what changed

- A weekly summary of what changed in the knowledge and on the site, including corrections, marked as such.
- Claude drafts the week's post; the author posts it to LinkedIn, X, Reddit and VMUG channels (Q-WS-16).
- Each article shows "last changed" and, when there is one, "corrected on".
- An email newsletter waits until after 1.0: it needs a provider and the visitor's consent.

## Protection

| Threat | Protection |
|---|---|
| A flood of requests | Vercel's platform protection and firewall rate limits; an "under attack" switch |
| Bots | An invisible bot check before Ask and Contribute; a hidden field bots fill in |
| One visitor submitting endlessly | 3 contributions a day per address; limits on Ask per hour and day |
| A huge file | Signed upload to storage with a size limit (DESIGN-12) |
| A disguised file | PNG, JPEG and CSV only, checked by content; image metadata removed |
| Pornographic or violent images | A model call checks each image is an IT screenshot; others are deleted unseen |
| Instructions hidden in text | The injection guard before Agent E2; contributions are reviewed as data |
| Cost | A daily ceiling on model calls within US$50 a month; 100 contributions a day in total |
| Anything unforeseen | One switch closes Ask or Contribute without a redeploy |

The exact Vercel features and limits are checked against the current plan before building.

## Budget and hosting

- isvara.io must stay within US$50 a month on Vercel AI Gateway after go-live (CONSTRAINT-1).
- Where the public Agent E2 runs is chosen after measuring start-up time and cost per answer on the two options: a Vercel Python function or a small container host (Q-WS-4). A container host is preferred, because Agent E2 keeps answer jobs in memory.

## Measures

- **Search visibility,** from Google Search Console: position and impressions for about 20 searches that define the field, monthly.
- **Returning visitors and questions asked,** from the site's counters and question log, monthly.
- **Contributions** received and accepted.

## Order of work

The milestones of [ROADMAP.md](../../ROADMAP.md), detailed in the [before and after](isvara-before-and-after.md):

1. M4 reading: Agent E2's export, articles and the three paths, search, the page checks, the first infographic (the I/O path), old links redirected.
2. M5 Ask and contributions: Ask Agent E2 with protection, contributions.
3. M6 practice and tools: quiz, quiz of the week, mastery map, exam, daily question; calculators rebuilt on the catalog.
4. M7 switch-over: What's New, the manual, the header and home page, and the switch from the parallel site in one release (DESIGN-29).
