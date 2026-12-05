# Interactive diagrams and the Book on isvara.io: proposal

Status: proposed. Nothing is built. Written for the author's review.

Need: SCOPE-9 in the [brief](../brief.md) makes infographics a core feature of release 1.0, and the goal is a first visit that impresses a CIO (Q-ISVARA-4). The author's repository [private-cloud-explained](https://github.com/e1-rahabok/private-cloud-explained) holds interactive and static diagrams that already do this. Today the Book on isvara.io is plain HTML pages.

## Material reviewed

- The live cadence map (`docs/cadence-map/index.html`, one 1 MB file) and the drawings in `media/`.
- The cadence map embeds 8 more drawings in its "Technical details" gallery and in two panels.
- Read against the plan: [isvara-plan.md](isvara-plan.md), [book-structure.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/book-structure.md), [visitor-experience.md](https://github.com/e1-rahabok/isvara/blob/main/design/visitor-experience.md) and R-CONTENT-014 in [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md).
- Checked afterwards against Agent E2's knowledge and Parts 1 and 2 of the Word books in the project folder `book`; see the section on differences.

## The cadence map

- Rows are the surfaces a team watches: Live Screen, AI Alerts, AI Dashboard, Reports.
- Columns are the cadences with their review time: Live 5 sec, Daily 5 min, Weekly 1 hour, Monthly 0.5 day.
- Bars are the teams and when each one starts: NOC and Help Desk (live and daily), L2 (daily), Security and Compliance (daily), Capacity and FinOps (weekly), L3 and Backup and DR (weekly), IT Leaders (monthly).
- Red arrows send an alert from the NOC to L2 and to Security.
- Each cadence card opens a panel; the Technical details section opens the other drawings full size.
- Source line on the page: Private Cloud Management, 5th edition. It carries the reactive-to-proactive message of the whole site.

## Per diagram

| Diagram | What it shows | Where it meets the Book | Fit for isvara.io |
|---|---|---|---|
| Cadence map (interactive) | Who reviews what, on which surface, at which cadence | Part 2: Proactive Operations, Role-based Contents; Part 1: Process | Adapt. Best single entry door for the role journeys and for the CIO. |
| SP5 framework (SVG) | Strategy, Policy, People, Process; five pillars; Inventory and Configuration; Platform | Part 1: SP5 Framework and its three chapters | Yes. Front door of "the SP5 framework, in order" on `/learn`: each box opens its chapter. |
| Pillar of operations (draw.io file, replaces the PNG) | How 18 boxes feed each other, from seven grey drivers such as Contention and Share | Part 1: Value Management, Cost, Capacity | Adapt. SVG graph: a node lights its links and opens its chapter. |
| Health (PNG) | Present health: up, fast, safe. Future health: capacity, configuration, inventory | Part 1: SP5 Framework, Health and Basic Terminology | Adapt. Redraw as text on the page, searchable; tabs add little. Low priority. |
| Proactive operations (PNG) | Reactive path beside four proactive streams, both ending in a human expert | Part 2: Proactive Operations; Executive Summary | Yes. The CIO message in one picture; each stream opens a chapter. |
| Day-to-day operations (PNG) | Day-to-day routines with their timeline; week-to-year deep analysis by L2 | Part 2: Live Screen, Daily Health Check, Business Applications | Adapt. Fold into the cadence map as a view; no separate diagram. |
| Finding flow (SVG) | Finding to insight or issue, alert, notification, daily check | Part 2: Alert and its alert close cycle note | Yes. Click a stage to open the section. |
| Alert decision flow (PNG in map) | Urgent? Act today? Importance high, medium, low; low goes to the Daily Health Check | Part 2: Alert | Adapt. Merge with the finding flow: one drawing of how a finding becomes an alert. |
| Private cloud, consumer and provider (PNG in map) | Tenant portal, IaaS management, private cloud operations, cloud platform management, security operations, virtualization | Part 4: SDDC vs IaaS; Part 1: Purpose-Driven Architecture | Adapt. The big picture of the architecture; redraw as SVG with boxes linking to chapters. |
| Daily and weekly cadence (PNG in map) | Daily health check and weekly planning, with their time | Part 2: Daily Health Check; Part 1: Process | Adapt. Fold into the cadence map's panels. |
| Monitoring against troubleshooting (table in map) | Ten rows: question, nature, expertise, metric, duration, frequency, timeline, logs, SLA, KPI | Part 1: Basic Terminology | Yes, as an HTML table in the Book; it is text and needs no widget. |

## Adaptations for every diagram

- Hover is not enough. Phones and keyboards need tap and focus.
- Every diagram ships with its text under it, as R-CONTENT-014 already requires, so search and Agent E2 read the same content.
- Every box links to a section of the Book (R-CONTENT-014 rule: every fact cites a section as a link).
- Each drawing keeps the layout of the author's original (method/conversions.md). "Adapt" in the table above means a link per box, text under the drawing and the corrected facts listed below, never a new design. The cadence map is already HTML: it is ported as HTML with its panels. Its Technical details gallery is not a page: the drawings are figures that Book pages of the SP5 framework part may use (the author, 2026-12-03).
- Bitmaps (PNG) are redrawn as SVG: their words cannot be searched or enlarged without blur.
- The Book text stays unchanged (CONSTRAINT-11). Diagrams sit beside it; they replace none of it.

## Differences between the drawings, settled from the sources

Agent E2's knowledge is the master ([agent-e2 CLAUDE-PROJECT.md](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md), section Facts and sources); the Word books carry the author's text. Both were read.

- Review times: [proactive-operations.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/proactive-operations.md), lines 49 to 52, gives the daily check about 5 minutes when there is no problem, the weekly check about 1 hour and the monthly review about 1 day. It says the image shows 10 minutes and that 5 is right (also line 116).
- The Word books state no duration in their text. Agent E2 wins.
- So the cadence map's Daily 5 min and Weekly 1 hour hold. The cadence drawing (10 minutes, 2 hours) is corrected.
- New difference: the cadence map says Monthly 0.5 day; Agent E2 says 1 day. Corrected to 1 day, unless the author's Word figure says otherwise.
- Pillars: the author's rule (2026-11-30) is Availability, Performance, Security, Capacity, Value. Compliance belongs to the description of Security, not to its name. Part 1 of the Word book still lists "Security and Compliance management" (line 1520 of its text); that is the author's own text, and the author decides whether to change it. [overview.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/overview.md), lines 29 to 34, lists availability, performance, security, capacity, value, and says the SP5 diagram labels them Compliance and Cost + Price.
- Sustainability, Inventory and Configuration are not pillars in either source (Part 1, "What's missing in the 5 pillars?"; overview.md line 34).
- Update 2026-12-03: the author's file `Ops Management.drawio` is the original of the pillar drawing and replaces the PNG. It draws Compliance, Security, Cost, Price and Value as separate boxes, with Share and Buffer as separate grey boxes, and most boxes have a tooltip. The file's box set wins over the earlier text that the drawing shows no Compliance box; Security and Value remain the names in prose (R-DIAGRAM-003).
- The SP5 drawing's labels become "Security" and "Value".

## Mini website or one site

Recommendation: no separate website. Build the interactive layer inside the one isvara.io site.

- What is missing is not a second site. It is interactive doors into the Book. The plan already has them as lists: the SP5 framework in order, three starts, courses.
- One site keeps one search, one Ask that opens the Book's sections as sources, one address space, one deploy and one review on the parallel site (DESIGN-29, CONSTRAINT-10).
- A separate mini site would split search, citations and Ask grounding. It would add a second deploy and a second set of old addresses to redirect.
- The plan's principle "one master, no copy" argues against a copy of the Book in a second place.
- The reading pages stay plain on purpose: they are the author's text (CONSTRAINT-11), they load fast, and search engines read them.

Options weighed:

| Option | Effect | Verdict |
|---|---|---|
| A. Keep plain pages | No cost. The first visit stays ordinary; infographics (SCOPE-9) stay empty. | Rejected |
| B. Interactive diagrams inside isvara.io, as doors into the Book | Entry through the SP5 map, the cadence map and the proactive map; the text stays plain | Recommended |
| C. Separate interactive mini website for the guide | Rich, but splits search, Ask and addresses; a second site to keep true | Rejected |

## Effort (estimates, not measured)

- One shared component: an SVG that takes a list of boxes, each with a link and a short text; it renders hover, tap, keyboard focus and the text underneath.
- Six drawings to redraw or port: SP5 framework, pillar relations, proactive operations, finding and alert flow, consumer and provider, cadence map with its day-to-day, daily and weekly views.
- Pull requests: about 4 in the isvara repository, plus one in this workspace for the requirements. No paid step, no model call, no lab.
- Author: one review per drawing, to confirm each box's link and each fact. About an hour each.
- Risk: a drawing must agree with Agent E2's knowledge and the Word books (see the differences above).

## Place in the roadmap

- Proposed as milestone M4.5, in the roadmap's half-number rule (DESIGN-21): after M4 (the Book, its sections and anchors to link to) and before M5.
- Why M4.5 and not later: the drawings are the doors into the Book that M4 builds; the author reviews them with the Book. M5 (Ask) and M6 (practice) do not depend on them.
- M4's first infographic (R-CONTENT-014, the I/O path) uses the same component and stays in M4; M4.5 generalises it.
- A visitor-experience row says infographics are "after 1.0". That contradicts SCOPE-9 and R-CONTENT-014. The brief wins: infographics are in release 1.0. The row is corrected in M4.5's first pull request.
- Requirement IDs, with a Why line and test scenarios, are written after the author agrees. None is written here.

## Licence and ownership

- The author states that the diagrams are the author's own. Reuse on isvara.io needs no licence from anyone else.
- The repository has no LICENSE file. Without one, the author keeps all rights, which is what is wanted. isvara.io publishes what the author already published in a public repository, so it adds no exposure.
- Not the author's: `docs/source/vmware-cloud-foundation-9-1-sections/` holds Broadcom's VCF 9.1 PDFs. Copy none of them to isvara.io or to any repository of this project.
- The cadence map names the Book's 5th edition as its source. Keep that line on the site.
- The guide is not an official Broadcom or VMware publication: the diagrams carry the same note as the Book.
