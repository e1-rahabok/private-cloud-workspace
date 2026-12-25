# Interview, round 10

The author's input from 2026-12-07, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The layout of a page of the Book

The author, 2026-12-07, sent a screenshot of `/read/part-1/performance-management` with red rectangles (one over the lines above the title, one in the empty space right of "On this page") and wrote: "Shift the "on this page" to the right, as there is empty space. See red rectangle. Remove the meta tags entirely. See red rectangle. Widen the table of content so it does not wrap to 2 lines. There is space on the left as the whole website does not fully occupies the whole laptop screen. Reduce the size of the page heading. It's way too big relative to children headings"

**Result:**
- The right column ("On this page", Ask about this chapter) moves to the right edge of the page frame; the frame is wider.
- The lines above the title are removed: the trail (The Book / the Part / the chapter), "Report a mistake or send a LinkedIn message", the line of courses that use the page, the line of diagrams, and "Last changed". Claude read the rectangle literally, so all five go.
- What this takes away, and where it is still reachable: a correction goes through "Write to us" in the footer (`/team#write-to-us`), without the page's address filled in; the dates stay in the page index and on `/whats-new`; courses are reached from `/learn`; a diagram is reached from its own address and `/learn`. The lesson of a course that the Book does not cover keeps "Know this area? Write to us". The lesson and "Next lesson" line, which shows only when the reader came from a course, stays.
- The left list ("The Guide") is 420 to 440 px wide from 1024 px up, so that no title of the Book or of a technical note wraps ("2.1 · A Day in the Life of a Cloud Admin" first of all).
- The page title is 33 px (before: 38 to 60 px). Claude's call: 1.5 times the 22 px third-level headings that most pages use directly under it; the second-level headings are 26 px and the fourth-level 19 px, so the title is between 1.2 and 1.8 times the heading under it on every page of the Book.
- Gaps the ruling leaves: the five drawings other than the SP5 drawing are reachable by their own address only, because the Book pages no longer link them and a link from `/learn` would put their text under the page-writing check, which it fails today (38 problems); and a page that has not changed shows no date anywhere. Claude records both as gaps for M4.5 and the roadmap, without a build.
- Changes: isvara's content.md (R-CONTENT-006, R-CONTENT-008), write-to-us.md (R-WRITE-003), journeys.md (R-JOURNEY-004, R-JOURNEY-006), diagrams.md (R-DIAGRAM-004), site.md, pages/read-page.md, visitor-experience.md and the article wireframe; this workspace's ROADMAP.md, isvara-plan.md, isvara-before-and-after.md and DESIGN-11.
- Not in force until the pull requests merge.

## Home page: notes the author left in the wording

The author, 2026-12-07, edited [`build/website/wording/home.md`](https://github.com/e1-rahabok/isvara/blob/main/build/website/wording/home.md) in isvara directly (commit d2c2aaa) and wrote these notes in the entries, word for word:

- `book-text`: "The material has been optimized for on-line consumption. You can consume in 3 different ways. If you prefer the traditional reading, go to \"Read as a book\""
- `book-open`: "Remove this line as it's not necessary. Each text above should be individual links."
- `built-text`: "Learn how a multi-repository system (Isvara, Agent E2, Private Cloud Manager, vCommunity adapter) were built using the specification-driven AI development."
- `built-link`: "Remove this line as it's not necessary. The whole card is the link. "

**Result:**
- The Open the Book button goes, with its entry `book-open`. Each row of the Book box is its own link.
- The link line of the Spec-driven Development box goes, with its entry `built-link`. The whole box is one link to `/how-its-built`.
- Claude's reading of "Read as a book": it names the list of Parts that was labelled "In order", so that label now reads "Read as a book" and is one link to `/learn`, the target the button had. "3 different ways" is the three starts (By Objects, By Technologies, By Operations).
- Claude's reading of "Each text above should be individual links": the rows already link each start and each Part; no label gets a link of its own except "Read as a book".
- Changes: isvara's pages/home.md (lines 4 and 9), the wording folder, the two home wireframes and the home page test; this workspace's ROADMAP.md.
- Not in force until the pull requests merge.

## The manual is a build guide

The author, 2026-12-07, wrote about `https://isvara-next.vercel.app/manual`, word for word: "https://isvara-next.vercel.app/manual is not about \"the product\". It's about \"Build Your Private Cloud\".
Provide clear, step by step guide to VMware Admin to bring the whole thing on-premise.

Remove \"two ways to deploy\".
Elevate \"The Pak alone\" as a heading. Rename to \"Basic Deployment\". This is just the pak. No github repository needed.
Elevate \"The whole product\" as a heading. Rename to \"Full Deployment\". This begins with setting up local Git. Use https://about.gitea.com/products/gitea/ instead of GitLab or GitHub. The rest of the page becomes sub headings of this Full Deployment. If the page gets too long or too slow to load, create sub pages.

Agent E2 requires local LLM. Use the 3 benchmarked model in https://github.com/e1-rahabok/agent-e2/blob/main/benchmark/models.md and add a link to this page."

**Result:**
- `/manual` is a step-by-step guide to build the reader's own private cloud on premises, with two headings: Basic Deployment (the pak alone, no Git server) and Full Deployment (Gitea first, then the rest as sub-headings).
- "Two ways to deploy" is removed. The copy steps for a private repository become a pull mirror into Gitea, still after the licence notice.
- The page splits into sub-pages only above 150 KB of built HTML or 60 steps. Claude's call, with the reason: a page of that size still loads in well under a second on the local build, and one page keeps search in the browser and the contents links simple. The first build is about 81 KB and answers in about 10 ms.
- The local model section lists the three candidates of Agent E2's models.md and links to it. Claude's calls: Agent E2's own configuration names Gemma 4 31B, so the page says to start with it; the page says that Agent E2 on a local server with the network blocked is not proved yet (live test, after release 1.0), and that the embeddings need their own served model or keyword search only.
- Changes: isvara's site.md (R-SITE-004, T-SITE-004a to T-SITE-004e), pages/manual.md, site-map.md, visitor-experience.md, the page, its test, the invitation text and the llms.txt line; this workspace's ROADMAP.md.
- Not in force until the pull requests merge.

## The home page: pictures on the cards, one quote, a Tools section

The author, 2026-12-07, with three screenshots (the two application cards with a purple rectangle for a small screenshot on the right of each, and the Spec-driven Development card with a purple rectangle for a diagram), word for word:

> See the 2 application cards. 
> Does it make sense to have a small screenshot for each? See the purple rectangle for the size. 
> This means the card is taller, and the texts need to wrap around. The idea is to make the overall website more pleasing. It's full of text now.
> 
> Remove the line "how to get it" as it requires the full deployment, which is covered in the manual.
> Remove the line "Runs in your private cloud" from both applications cards.
> Remove the line "Try the hosted copy" as the whole card becomes the link. 
> 
> The title "Tools" looks like it's owning 2 rows and 5 cards. It only owns 1 row of 3 widgets. Place it inside a large section so it's clear it's not owning the quote and the quiz.
> No need to have texts such as "open the planner" when the whole card can be the link. 
> Add a meaningful image for each tool.
> 
> The quote of the week should only have 1 quote. The correction is not a quote. The correction should be a little longer, like 2-3 sentence. 
> Remove the line "WRONG". Begin the correction with "The above is wrong. Reason is ..... " and proceed with the correction. 
> 
> Replace "Questions on this week's quote" with "Test your skills".
> 
> On each card, remove the line with a little arrow as it's redundant, because the whole card is the link. 
> 
> In the card spec-driven development, add a simple diagram showing the high level process of SDD. 
> Something along the lines of Requirements --> Plan --> Design --> Build --> Test. 
> You think and decide what's appropriate. See attached as a possible place on the card. Yes, make the card taller if you need to.

**Result:**
- Each application card holds a small screenshot of the real application, on the right of the card with the text wrapping beside it. The card is taller. Claude's answer to "does it make sense": yes, the home page is mostly text.
- The lines "How to get it", "Runs in your private cloud" and "Try the hosted copy" go from both application cards. The whole card is one link to the hosted copy. Where "How to get it" led stays reachable: Private Cloud Manager's led to `/manual`, which the menu and the Applications page keep; Your own vCenter's led to its folder in the repository, which the Applications page keeps.
- Tools stands inside one large visible section, so the heading owns only its three cards. The Capacity planner, the TCO calculator and More tools each show a picture of the tool and are one link as a whole card, with no link line.
- The quote box holds one quote. For a week with a mistake, the quote is the common belief, and under it a correction block of two to three sentences opens "The above is wrong. Reason is". The label "Wrong" goes. A week with a method shows its quote alone. The correction is the author's words from the CIO brief or the Book, never new text.
- "Questions on this week's quote" becomes "Test your skills".
- The little arrow line goes from every card of the home page.
- The Spec-driven Development card shows a diagram of the method's stages. Claude's choice of stages is in isvara's requirements for the home page.
- Not in force until the pull requests merge.

## The course page: less text, and the common topics out of the CPU course

The author, 2026-12-07, sent a screenshot of `/learn/cpu` on the parallel site with pink marks (underlines under the small line "A course" above the title and under the sentence below the title; a small rectangle on the number before the first lesson heading; and a green rectangle in the empty space of the left column under the list of lessons) and wrote: "The topics "Metric Nuances" and "Metric Mastery" do not belong to CPU. It's a common topic. The page is rather verbose. For examples, I underline in pink texts that do not add any value. Remove them. The page has many "Part" lines that clutters the page, such as "Part 3 · CPU · VM", "Part 3 · Consumer Objects". Remove these lines entirely. Remove lines such as "Reads in the Book" as visitors are obviously reading the book. I drew a small pink rectangle on the number preceding a heading. These tiny numbers are not needed. Remove it."

**Result (not in force until the pull requests merge):**
- Metrics Nuances and Metric Mastery leave lesson 1 of the CPU course. The same two sat in lesson 1 of the Memory, Storage and Network courses, so they leave those too. They are common to every technology, so they stay once, under "Read first" on `/learn` (R-CONTENT-009), which the course page reaches through "Start again from the Learn page" in its left column.
- The small line "A course" and the sentence "The Book's own text, in a teaching order, one page for each lesson. To branch, pick a topic of another path at the left." go from every course page.
- The line of where each entry sits ("Part 3 · CPU · VM", "Part 3 · Consumer Objects") goes from every entry of the course page.
- The small heading "Reads in the Book" goes from every lesson of the course page.
- The small number before each lesson heading goes from the course page. The list of lessons in the left column keeps its numbers.
- The green rectangle is not in the ruling. Claude has not acted on it and has asked.

## Where the site's texts are kept

The author, 2026-12-07, in the project thread "Find where Home texts are stored", on three sentences of the home page and the Learn page that were not in the wording folder: "I'm just trying to modify texts, as they are all AI-speak. But unable to find the files in wording"

**Result:**
- The wording folder owns every sentence a visitor reads, so the author edits it by hand. The text of a page that has not moved yet is listed in the folder's README under Pages not yet moved; each page moves in its own pull request, in the order of how much a visitor sees it, starting with the home page's two application cards, then the Learn page and the SP5 Framework sentence that repeats on several pages.
- The text that comes from Agent E2's export (quotes, corrections, quiz, glossary, misreadings, metric names, numbers) stays outside the folder, as R-WORDING-001 says.
- A moved page's code files are on the lint list (R-WORDING-004), so a sentence typed into them fails the check.
- Not in force until the pull requests merge.

## Draft remarks leave the site

The author, 2026-12-07, in the project thread "Remove draft remarks from the site": "I see many "draft" remarks. Time to remove them. Example: "Draft: the author has not reviewed this course yet.""

**Result:**
- Every visible remark that marks a page, a link or a list entry as a draft or as not reviewed by the author goes from isvara: the notes on course, lesson, point and diagram pages, the marks after the framework drawing link and after a topic on `/learn`, and the `draft` flag in the MCP server's course tools.
- The `reviewed` date stays as an internal gate only. It still decides what isvara.io builds, what search engines may index, what the sitemap lists and when a line Claude drafted shows (R-CONTENT-012, R-DIAGRAM-004, CONSTRAINT-10, CONSTRAINT-11).
- A check fails when the built site or the MCP output holds a draft or not-reviewed remark.
- Not in force until the isvara pull request merges.

## The course page: the lower headings go to the left column

Claude, 2026-12-07, in the project chat, asked about the green rectangle in the empty space under the Lessons list on the course page: "Should something go there, or stay empty?" The author answered: "Move the lower headings there, so they don't clutter the content section."

**Result (not in force until the pull requests merge):**
- Claude's reading, open to correction: "the lower headings" are the small headings inside each lesson, the group names (for example VM, ESXi, Guest OS, Command line) and "Technical notes that go deeper".
- The left column outlines the course under each lesson: the lesson's group names and its technical notes, each linking to its place in the lesson. The lesson's content shows only the reading entries and the notes list, with no small headings above them.
- "You will be able to" stays in the lesson, because it starts a sentence.
- Claude's decision after QA found look-alike entries once the Part lines went (two "Contention vs Consumption" and a bare "CPU" in lesson 3): an entry shows a small line under it of where it sits in the Book, without the Part, only when its title is repeated in its lesson, or when its title is the name of the course itself (a bare "CPU" in the CPU course). No other entry shows one, and a part of the line that repeats another part is dropped. A first rule, "or is one word", brought back the clutter (52 one-word titles such as Overview and Imbalance) and was withdrawn.
- The other reading of "lower headings", if the first is wrong: one block of the group names under the whole list of lessons, not nested under each lesson.
- Confirmed by the author, 2026-12-07, asked "did lower headings mean the outline nested under each lesson, or one block under the whole Lessons list?": "it is whatever you show today on the right. I'm not asking for more. Just shift so we only have 1 structure." The nested outline is the answer; the headings live once, in the left column, and nowhere in the lesson content. The other reading is withdrawn.

## The page of the Book: two columns, and a link for each section

The author, 2026-12-07, with the same screenshot of `/read/part-1/performance-management#baseline-profiling` (a red rectangle on the right column "On this page" and "Ask about this chapter", a green rectangle on the empty space under it), word for word: "There are 2 problems on the book content.

1. The HTML is deep. Sharing a specific page is not possible. It can't be bookmarked easily.
2. This 3-column design for the book content is harder to understand than a simple 2 column. It results in duplicates headings. It's also wasting space, resulted in actual content become squeezed. Remove the 3rd column. Place the lower headings directly under the table of content. If the TOC is too long, add collapsible feature.


Regarding \"Ask about this chapter\", the actual prompt is \"What are the key points of \"Performance Management\" in Part 1, and how do I apply them?\". Are you saying Agent E2 has a proper harness to answer it? It uses a small LLM, so unless it has a harness + agent, it can't answer. If no harness, defer to after Release 1."

**Result (not in force until the pull requests merge):**
- Claude's reading of problem 1, open to correction: a chapter page holds many sections that are reachable only by `#anchor`, so a section cannot be shared or kept as its own page. Each numbered section becomes a page, `/read/part-1/performance-management/baseline-profiling`. The chapter's own address stays and lists its sections. Claude's call, with the reason: nested addresses, because section titles repeat across chapters (Overview, Overall Design, Architecture, VM, ESXi) and a flat address would need a counter. Old flat addresses answer 308, and an old `#anchor` opens the section page that holds the heading.
- Problem 2: the right column ("On this page" and "Ask about this chapter") goes. The left list keeps the Parts, the chapters and the sections, and under the section in view shows the headings below it, folded to a button above 8 headings. The text takes the freed width. The ruling's earlier clause, the right column at the right edge of the page frame, no longer applies; the other clauses of the layout ruling above stay (no lines above the title, the wide left list, the title of 33 px).
- "Ask about this chapter" is not drawn until E1 decides. Whether Agent E2 can answer that question is being checked in another thread; the card returns, or goes until after release 1.0, on E1's word. The selected-text "Ask about this" is not part of this ruling and stays.
- Changes: isvara's content.md (R-CONTENT-002, R-CONTENT-006, R-CONTENT-015, R-CONTENT-028, new R-CONTENT-031), pages/read-page.md, site-map.md, visitor-experience.md and the article wireframe; this workspace's ROADMAP.md.


## Plain text on every page

The author, 2026-12-07, in the project thread "Cut wordy text from the site", wrote: "AI-speak, LLM-lese. I notice Claude is verbose. It adds unnecessary texts and longer sentence. 

Examples: 
"The Book’s own text, in a teaching order, one page for each lesson. To branch, pick a topic of another path at the left." in https://isvara-next.vercel.app/learn/performance
"Performance: a course in five lessons" should be just "Performance Management"
"A point of the grid" is not even necessary."

**Result (not in force until the pull requests merge):**
- A page's own text uses short sentences, no filler, and no sentence about the page's own layout (R-WS-049 in the workspace's [workspace.md](../requirements/workspace.md)).
- The title of a course page is the plain name of the subject: "Performance Management", not "Performance: a course in five lessons".
- A line that only restates its heading, or names the kind of item ("A point of the grid"), goes.
- The same rule covers every page and every text file of the site, found by an inventory of all of them, and fixed by page group, the course page last.
- Agent E2's export text (quotes, quiz, glossary, corrections) stays as it is.

**Claude's design, which the author may change:**
- The title of an operation's course is "<Operation> Management", from the author's example ("Performance Management"). The title of an object's or a technology's course is the topic's name in the Book ("CPU", "Datastore"). Reason: the author's example names one case, and the plain name of the other courses is the name the Book gives the topic.
- A sentence of the page's own text has at most 25 words, and 20 is the aim. Reason: the author named "longer sentence" and gave no number; 25 words is the length at which the pages checked so far split into two sentences without loss.
- The new filler words enter the phrase list only in the last pull request of the page groups, so that isvara's build does not fail before the pages are fixed.


## Downloads page

The author, 2026-12-07, sent a screenshot of `https://isvara-next.vercel.app/download` with a red rectangle over the "DOWNLOADS" label, the title "Downloads", the line "The guide, the calculator workbooks, editable diagrams and sample VCF Operations reports." and "Read online instead", and a green rectangle over the "Isvara Complete Pack.zip" card, and wrote: "https://isvara-next.vercel.app/download seems to have bugs. The dates are old. It seems like they are never updated when the files get updated. There are 7 diagrams, not 5.

The site contains duplicate wordings.
Remove the area inside the red rectangle.
Shift the area inside the green rectangle to the left. Change "Reports" to "VCF Operations sample reports"

The section "What is in the archive." should have the number of pages for books. Reading time should state "hour" not "h".

Remove the line "Or take one piece""

**Result (not in force until the pull requests merge):**
- Sizes, page counts and file counts are read from the files in the media store, again each hour. A date is the file's date in the complete pack's index; a book's date is the date of its Word file. The upload script rebuilds the pack on every upload, so a file replaced alone in the store keeps its old date until the pack is rebuilt. The diagrams are the 7 in the store.
- Claude's reading of the red rectangle: the label, the title, the line under it and "Read online instead" go. The heading of the page stays for a screen reader and is not drawn; the name in the menu is the title a visitor sees.
- The pack card sits at the left edge of the page.
- The group "Reports" is named "VCF Operations sample reports". A book's line reads "8,454 words · 29 pages · about 35 min"; a reading time of 90 minutes or more is written in hours ("about 4.6 hours").
- Claude's reading of "duplicate wordings": a line that repeats another on the page goes. The four lines that describe a folder, the "Summary" prefix on the Executive Summary line, the file type written twice on a report row and the size written on the button beside the size on the card are removed. "Or take one piece" goes.
- The four groups are listed once, in the pack card; its rows switch the list of files below, and the row of tabs is gone. The picture the phone notice shows is retaken from the new page.
- Changes: isvara's pages/download.md and site.md (R-SITE-005, R-SITE-025); this workspace's ROADMAP.md.

The author, 2026-12-07, in the same thread, on Claude's line "Only the weekly refresh updates it, and it does not run here": "We do not need it, as I will upload from my laptop"

**Result (not in force until the pull request merges):**
- The weekly refresh of the downloads is not needed: the author uploads the files from the laptop. The Downloads page therefore reads the files and the pack's index from the store and no longer depends on the refresh or on the list committed in isvara.
- Open, for the architect: the weekly book refresh in R-SITE-005, R-DEPLOY-003 and R-DEPLOY-004 and the committed list `downloads-version.json` are now unused by the page. Removing them is a separate change in the open milestone; nothing is removed here.

## Applications page: the drawing

The author, 2026-12-07, in the project chat, on the page `/applications` (a screenshot with a pink rectangle over the empty space at the right of the drawing came with it):

"Remove the duplicate line called "Applications"
It should show "Private Cloud" and "Internet".
For the private cloud:

* Add a local LLM as it runs on private cloud too.
* Add "VMware Cloud Foundation" box at the bottom, so it's clear all the workload run on it.
* Doesn't Agent E2 run as a code too? Is it a separate docker container or shared with PCM? 

The diagram looks ugly. Beautify it. Add technical details as you deem necessary.

The page leaves empty space on the right. Use the pink rectangle as the guide. It can be taller if you need more space."

**Result (not in force until the pull requests merge):**
- The small line "Applications" above the title goes; the title stays.
- The drawing has two zones, "Private Cloud" and "Internet", and fills the width of the page. It is taller.
- The Private Cloud zone holds Private Cloud Manager, Agent E2, the local LLM, VCF Operations, the VCF vCommunity Adapter, the vCenters and, when its hosted copy is on the site, Your own vCenter. A bar at the bottom names VMware Cloud Foundation and spans the zone.
- Each arrow carries its protocol, only where a repository file states it: PCM to Agent E2 HTTP on the loopback; Agent E2 to the local LLM an OpenAI-compatible API; PCM to VCF Operations the Suite API over HTTPS; the adapter reads the vCenters and publishes metrics to VCF Operations.
- The Internet zone holds isvara.io, the PCM demo and the public Agent E2, a container image on Vercel that the demo calls over HTTPS with a shared secret.
- Answer to the question on Agent E2, from the repositories: in the lab, Agent E2 is a second Python service on the same Linux VM as PCM, started by systemd, on port 8090 of the loopback; it is not a Docker container and not inside PCM's process. The public Agent E2 is a container image on its own Vercel project. For a customer, SCOPE-12 says a local model server and the deployment guide says the Agent E2 service stands next to PCM and the model server runs on a GPU VM, both able to share one VM; no file chooses a container for the customer's Agent E2 (SCOPE-19 names only PCM as a container with VKS, after release 1.0). That choice is open.
- Changes: isvara's pages/applications.md and site.md (R-SITE-021).

## Release the new site as isvara.io

The author, 2026-12-08, in the project thread: "Release the site as isvara.io. Keep the existing isvara.io as isvara-old.vercel.app or something like that". Later, when removing the domain from the old project needed the account owner: "Can you do it? I approve", then "you're on Windows laptop now. Go ahead do it. I approve".

**Result:**
- The domain `isvara.io` now belongs to the Vercel project `isvara-next`, built from e1-rahabok/isvara `main`. The old project `isvara` keeps `isvara.vercel.app` and gains `isvara-old.vercel.app`, so the old site stays reachable.
- This is the early release of the new site on isvara.io, at the author's word. M7's side-by-side comparison and old-address redirects are not done by it; they stay lines of M7.
- Checked live on 2026-12-08: `https://isvara.io/robots.txt` allows indexing and names the sitemap at isvara.io; the canonical address is `https://isvara.io`; `https://isvara-old.vercel.app/` answers 200 with the old site. `www.isvara.io` redirects to `isvara.io` outside both projects.
- The new project has no Redis store, no admin key and no TINYFISH key, which the old project has; the visits counter and the 2am board run without a store there (DESIGN-29).
- Rollback: remove `isvara.io` from `isvara-next`, add it to `isvara`, and redeploy `isvara`; or alias `isvara.io` to the old deployment `isvara-8ylsc502x-agent-isv.vercel.app` for a quick switch.

## The visitor counter continues on the new site

The author, 2026-12-08, in the project thread, on learning that the new site has no Redis store: "Site visitor should continue, not start from 0".

**Result:**
- The new project `isvara-next` uses the same Redis store as the old project, so the visit counter, countries, question log and 2am board continue and do not start from zero. It is R-DEPLOY-006 in isvara's [deployment.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/deployment.md).
- Not in force until the store is connected to `isvara-next` and QA has checked the counter on isvara.io.

## The capacity planner gets a flow

The author, 2026-12-08, in the project thread: "The capacity calculator is not user-friendly. It is hard to understand because there is no flow. Add a flow so the overall logic becomes clear. Use the Excel as a guide. Don't follow blindly and optimise for website"

**Result:**
- The capacity planner at `/tools/capacity-planner` becomes a flow of five steps: host, VM size, mix and rules, six limits, result. A map at the top shows the steps; each step says what it takes from the earlier steps and what it gives. It is R-TOOL-015 in isvara's [tools.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md).
- The workbook `Capacity Planning worksheet.xlsx` is the guide: its Read Me sheet gives the logic (three levers, six numbers, full at the first to reach 100%). The page departs from it: one editable mix with the workbook's three scenarios as starting buttons, in place of three fixed tables.
- Not in force until the pull request merges and QA has checked the page.


## Sources of an answer: the files it cites, with no count of files read

The author, 2026-12-08, in the project thread, about an answer that said "Answered from 29 sources": "Read is not important, as VMware Admin does not care. Used is far more relevant as human wants to verify the answer. No need to limit used to 5. Do not show any files that are read but not actually used."

**Result:**
- R-E2-016 in the workspace's [agent-e2-api.md](../requirements/agent-e2-api.md) and in agent-e2's [answer-service.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/answer-service.md): `sources` lists only the files the answer cites, in the order cited, with no cap. A file read and not cited is not listed. An answer that cites none has an empty list. `files_read` and the trace keep every file read, and the trace adds `files_cited`.
- T-E2-016a in the contract check follows the same rules.
- PCM shows an empty list as "no sources", shows no count of files read, and shows the cited files only.
- Built in [agent-e2#582](https://github.com/e1-rahabok/agent-e2/pull/582), which is merged. The workspace, PCM and the QA run follow in separate pull requests. Not in force in the workspace and PCM until those merge.

The author, 2026-12-08, in the project thread, asked whether QA should run the sources question on the lab: "No need".

**Result:** QA ran the question on a local service with the real model, and not on the lab ([report](https://github.com/e1-rahabok/private-cloud-workspace/pull/415#issuecomment-7506587827)).

## The cadence map's flagged words may be reworded

The author, 2026-12-08, in the project thread, asked how to keep the words "empowered" and "empower" of the cadence map (isvara pull request 264), which the style check flags, and wrote: "Your English is better than mine as English is my 2nd language. Put a VMware expert hat, and do not use LLM-lese or AI Speak."

**Result:**
- Read as: a word the style check flags in the author's text may be rewritten in plain English that a VMware administrator would use. This is the one exception to the ruling of 2026-12-03 that the cadence map keeps the author's words (round 7, R-DIAGRAM-005). The reading is the coordinator's; the author did not say "reword" in these words.
- Scope: only the two flagged lines. The Live card line "L1 Staff is empowered to perform L1 analysis to reduce escalation to L2" reads "L1 Staff can perform L1 analysis to reduce escalation to L2". The Export panel line "educate and empower users on using a dashboard" reads "teach users to use a dashboard". Every other line stays as the author wrote it, and no other drawing or note is covered.
- Recorded in R-DIAGRAM-005 and T-DIAGRAM-005e of isvara's [diagrams.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/diagrams.md). Not in force until both pull requests merge.

## Faster answers for the default questions: code the facts, store the knowledge answers

The author, 2026-12-08, asked in the project thread: "PCM has a set of default prompts for each object type and pillar of operations. Does it make sense to write codes for each prompt so Agent E2 answer is both faster and higher quality?" The assessment recommended a middle option, and the author answered: "Go"

**Result:**
- Read as: record the assessment's three steps as a roadmap line after release 1.0. No build now. The reading is the coordinator's thread's; the author's word is "Go".
- Step 1: store the answers of the knowledge questions (how a metric works), made by the real pipeline, reviewed by the author, rebuilt when the knowledge changes.
- Step 2: a fixed route for the data questions: code builds the facts and the reading set, one model call writes the answer, the answer check stays.
- Step 3: a full coded answer for a data question only if the test of the line "Faster Agent E2 answers" shows it is worth it.
- Recorded in ROADMAP.md, section After release 1.0, next to the line on speed against accuracy.

## The TCO calculator follows one workbook, with live infographics and monthly cloud prices

The author, 2026-12-08, in the project thread, with the workbook `Cost and Price calculator.xlsx`, a screenshot of the page and a drawing with fixed numbers: "The https://isvara.io/tools/tco-calculator is quite different to the microsoft excel. The calculator seems to be mixing 2 different microsoft excel. Only use the one attached.

It's missing many guidance, hence it's confusing. The excel has many infographics and texts. Enhance the infographic so their numbers are alive, not hardcoded. Attached is a hardcoded example.

The excel has screenshot of public cloud price. Replace them with API call. Update the number once a month, at the start of the month. So next update is 1 Jan 2027. Add the date last update in the calculator.

Microsoft Excel has a primitive, tab based interface. It cannot have flow, or rich dynamic interaction. The web version shou

It should not have file upload. The RVTools is completely wrong. Remove it. VMware Admin has to replace the default values manually.

Remove all the excel cell reference as they are not applicable.
Remove all the suffix "example" after each field. For example. Numbers of VMs has 1000 as default value. The word "example" after the field 1000 is not needed.

Is it clear? If yes, go ahead build and merge."

**Result:**
- Read as: the calculator takes its method, its numbers and its guidance from this one workbook only. The capacity planner's six limits, Agent E2's class overheads and the class price guideline leave the page. This replaces the ruling of R-TOOL-012 that each number comes from Agent E2's rows, for this tool only.
- The message is cut off at "The web version shou". The reading is the coordinator's: the web version should have a guided flow and live, rich interaction, which the tabs of the workbook cannot give. The author's word is the sentence as written.
- The workbook's infographics become live drawings: their numbers follow the inputs. The drawing with fixed numbers is the model of their style.
- Public cloud prices come from public price lists by program, are refreshed on the first day of each month (the next is 2027-01-01), and the page shows the date of the last update. No screenshot of a price page is kept.
- No file upload and no RVTools on this page. The visitor types over the defaults.
- No workbook cell or sheet reference on the page, and no word "example" after a field; the defaults stay.
- Built in isvara's pull request for this ruling. Not in force until that pull request merges and QA has checked the page.

## The TCO calculator: even boxes, the price sentence, no Takes from and Gives lines

The author, 2026-12-08, in the project thread: "Why are the 6 boxes have inconsistent size and placement?

This sentence is wrong:
Average the price of Amazon Web Services (AWS), Azure and Google for 1 vCPU, 1 GB of RAM and 1 TB of disk. These vendors price in a straight line, so this works. Your price needs to be lower, and your cost covered.

Change to:
The average the price for a typical VM (4 vCPU, 16 GB of RAM, 1 TB of disk) + around 15% of services.
Taken from Amazon Web Services (AWS), Azure and Google. 
These vendors price in a straight line. No discount for larger or smaller size."

Then, in the same thread: "Remove all the 'GIVES" and "Takes" lines as they are verbose.

Examples:

Takes from nothing: this step starts the flow.
Gives Public cloud price of your standard VM, a year: US$1,874 · Price of a vCPU, a year: US$159 · Price of a GB of memory, a year: US$40 · Price of a TB of disk, a year: US$1,200."

**Result:**
- The six boxes of the map get one height and the same top alignment.
- The sentence says 1 TB and around 15%. The workbook and the page use 500 GB of disk and services of 15% (AWS), 5% (Azure) and 5% (Google). The coordinator reports that the author chose to keep the workbook, on a decision card. The sentence therefore says 4 vCPU, 16 GB of RAM, about 500 GB of disk, plus 5 to 15% for services, and keeps the author's other lines.
- Every step drops its "Takes from" line and its "Gives" line. The formula of each number stays.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner is redrawn as a graphical flow

The author, 2026-12-09, in the project thread, with three screenshots of the page: "See attached. Overall it's confusing as too many texts and numbers, not enough graphics. The overall flow should be more prominent.
Remove the text "Five steps: describe the host, size one VM for each class, set your mix, read the six limits, and see how many VMs fit. Aim for 90 to 110% on the limit that binds."
Replace with a graphical flow below, showing the overall 5 steps below:

FOLLOW this 5 steps.
Step 1: Class of Service
Gold, Silver, Bronze is defined here. Explain graphically a CoS impacts both ESXi and VM. A silver VM should expect corresponding overcommit ratio at the ESXi level.

Step 2: ESXi Host Total Capacity.
Step 3: ESXi Host Usable Capacity.
Clearly show the 3 models side by side. The Allocation Model has overcommit, which depends on the Class of Service.

Step 4: Consumption Modelling
Make it clear the 3 OOTB combination (mostly gold, mostly silver, mostly bronze) are customizable.
Step 5: Summary.
It showsmany VM fit. Move the attached widget to the bottom as it's a summary.

Gold, Silver, Bronze have color in real world. Reflect accordingly. Change the background color if you need to.

The calculator. Too many AI-Speak and LLM-lese. Many cards have verbosity.
The starting text "Tools / 07 - Capacity Planner" is not even needed.
Remove all the "takes" and "gives" lines as they don't provide any useful information.
Examples:
Takes from Nothing. This is where you start.
Gives The usable threads, the max CPU reservation and the usable memory of one host.

Title should be: How many VMs can
It should go across the screen, not wrap around. Full width.
Shift the attached card, with the giant number 39, to the bottom as it's a summary.

Remove the card "If the host ran one class". While useful, it creates noise.
The card "sources of the numbers" and "In the guide" are duplicative. Combine them as "Reference".

Remove "Reset to the catalog numbers" button.
Remove the line: Ask about this plan →, Copy as Markdown, Print report

Make sense? Agree?"

**Result:**
- R-TOOL-015 in isvara's [tools.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md) is rewritten: the five steps are Class of Service, ESXi host total capacity, ESXi host usable capacity, Consumption modelling and Summary, drawn as pictures, with a map of five boxes under the title.
- The message ends the title with "How many VMs can". Claude read it as the page's title, "How many VMs can fit on a host?", on one line across the page.
- Step 1 draws a card for each class with the VM and the host it implies. Step 3 draws the allocation, reservation and utilisation models side by side, the allocation drawn once for each class and stretched by that class's overcommit. Step 4 keeps the three example mixes as buttons and the counts stay editable. Step 5 is the card with the number of VMs, moved to the bottom.
- Gold, Silver and Bronze wear the colours of the metals in both themes. The class cards and the count cards take a tint of that colour.
- Removed: the trail above the title, the sentence under it, every "Takes from" and "Gives" line, the card "If the host ran one class", the Reset button, and the buttons Ask about this plan, Copy as Markdown and Print report. This overrides R-TOOL-009 for this page. The two cards "In the guide" and "Sources of the numbers" become one card, Reference.
- The reservation and expected peak of each class sit in a fold in step 1: they are inputs, and a reader who sets them needs them.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner gets a sixth step, the cluster

The author, 2026-12-09, in the project thread, with a screenshot of step 2, ESXi host total capacity, showing hosts in the cluster and hosts kept for HA: "The last 2 rows are not about a host. It's about the cluster. Cluster should be Step 6. It's simple as it's simply about adding Availability to Capacity.
Visualize accordingly. Clearly color the 2 purpose: availability pillars and capacity pillars of operations

Makes sense?"

**Result:**
- "Hosts in the cluster" and "Hosts kept for HA" leave step 2, which keeps the cores, the speed and the memory of one host. They become step 6, Cluster, which comes after the summary.
- Step 6 is drawn as a sum: the hosts that run VMs (capacity) plus the hosts kept for HA (availability) make the cluster. The two pillars of operations, capacity and availability, each have a colour of their own.
- The summary at step 5 is for one host; step 6 shows how many VMs the cluster holds. The map has six boxes.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 2: title, threads per core, clock note

The author, 2026-12-09, in the project thread, with a screenshot of step 2: "The 2 green rectangle serves no purpose. Remove it.

Change line title to "ESXi host total physical capacity"
The line "One physical host, before the hypervisor takes its share." is AI-speak. Remove it.
Add CPU thread under CPU Cores. Default value is 2x.
Remove "Physical" from "Physical memory".
After the field 2.5 GHz, add an explanation "This is the base nominal clock speed. Turbo Boost and Hyper-Threading can impact the actual available CPU cycles""

**Result:**
- Step 2 is titled "ESXi host total physical capacity", in the step and in its box of the map. The picture of one host and the sentence under the title are removed.
- A new field, "CPU threads per core", sits under "CPU cores", with the default 2. The page now takes the threads of a host from this field, as cores times threads per core. Before, the maths fixed it at 2.
- "Physical memory" becomes "Memory".
- Under the field "CPU speed" the page says: "This is the base nominal clock speed. Turbo Boost and Hyper-Threading can impact the actual available CPU cycles".
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 3: hypervisor and buffer

The author, 2026-12-09, in the project thread, with a screenshot of step 3: "Change the line "What is left after the hypervisor, read three ways." to "Specify the numbers you want to set aside for hypervisors (ESXi, vSAN, NSX, NSX EDP, vSphere Replication).

Change "Hypervisor CPU overhead" to "Hypervisor CPU".
Change "System CPU reservation" to "Hypervisor CPU".
Change "Hypervisor memory overhead" to "Hypervisor Memory"

Add "Buffer".
Usable Capacity = Total Physical - Hypervisor - Buffer.
It needs to appear in the graphical "bar". Different color.
The bar should have 3 regions:
Hypervisor | Usable | Buffer.
So buffer and hypervisor are on the opposite site. Hypervisor at the bottom, buffer at the top.

Buffer is an additional cushion added as part of overall capacity planning. It's used to control the usable capacity."

**Result:**
- The sentence under the title of step 3 is the one above.
- Labels: "Hypervisor CPU" (threads), "Hypervisor CPU" (GHz, the old "System CPU reservation"), "Hypervisor Memory".
- A new setting, "Buffer": a cushion added in capacity planning, which sets the usable capacity. Usable capacity is total physical capacity minus hypervisor minus buffer.
- The bar has three regions in three colours: Hypervisor at the bottom, Usable, Buffer at the top.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 3: second CPU bar, no hint, buffer in percent

The author, 2026-12-09, in the project thread, with a screenshot of step 3: "You miss 1 bar. The CPU has 2 bars.

In the first line.
Hypervisor CPU
ESXi + vSAN + NSX
Remove "ESXi + vSAN + NSX".
Buffer should be in %, not absolute amount."

**Result:**
- Step 3 shows two bars for the CPU, one in threads and one in GHz, as the fields do, and one for memory.
- The small text "ESXi + vSAN + NSX" under the first Hypervisor CPU field is removed.
- The buffer fields are percentages of the total physical capacity. The CPU buffer applies to both CPU bars.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 2: two columns

The author, 2026-12-09, in the project thread, with a screenshot of step 2: "Does it make sense to leave a big white space? I think it's better to have 2 columns. 1 for CPU, 1 for memory."

**Result:**
- Step 2 has two columns side by side: CPU (cores, threads per core, speed with its note) and Memory.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, the map of six steps: fewer words, bolder arrows

The author, 2026-12-09, in the project thread, with a screenshot of the map of six steps in which the heading "Follow the six steps", the line "Step 1", and the word "host" in the names of steps 2 and 3 are underlined: "The summary row is too verbose. It has 6 cards, so texts must be minimized. Remove all the texts I underlined.
ESXi host total physical capacity --> ESXi Total Capacity.
The above makes it shorter. The big, actual card can remain in full as it occupies the entire width.

For examples, no need to say Step 1, Step 2. Simply make the arrow larger or bolder instead."

Then, on the plan to strip the map to its name and figure: "why remove the icon? They are useful. It is the texts that are too many"

**Result:**
- The map loses its heading "Follow the six steps" and the "Step n" line of each box. The icons stay.
- In the map, step 2 is named "ESXi Total Capacity" and step 3 "ESXi Usable Capacity". The step cards below keep their full titles.
- The arrows between the boxes are larger and bolder.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 3: the three model cards

The author, 2026-12-09, in the project thread, with a screenshot of step 3: "The 3 cards should have 3 components also (hypervisor, usable, buffer) also. It's showing 1 number only, which is confusing.

Inside the allocation card, it should be grouped by Class of Service."

**Result:**
- Each of the three cards (Allocation, Reservation, Utilisation) shows its bars in three regions, hypervisor, usable and buffer, with the three numbers, as the bars above the cards do.
- In the Allocation card the lines are grouped by Class of Service: Gold, Silver, Bronze, each with its CPU line and its memory line.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 3: the bars of the model cards

The author, 2026-12-09, in the project thread, with screenshots of the three cards: "The total in the bars do not make sense. Total is hypervisor + usable + buffer. The grey part should not exist. What's the grey part for?

In allocation, if you show all 3 classes of service at the same time, then the relative length of the bar should be meaningful. Bronze CPU should be 3x of gold, while Bronze memory should be 1.4x."

**Result:**
- The bar of each line is the total: hypervisor plus usable plus buffer. It has no grey part.
- In the Allocation card the three classes share one scale for the CPU and one for the memory, so the lengths compare. The three regions of a class are all stretched by that class's overcommit. With the catalog's defaults, Bronze CPU is three times Gold CPU and Bronze memory is 1.4 times Gold memory.
- Every number of the Allocation card is in the unit of its line (vCPU for the CPU, GB for the memory).
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 4: title of the bar and narrower class cards

The author, 2026-12-09, in the project thread, with a screenshot of step 4: "Since the full screen horizontal bar is actually a count of the VM, it should be visually clear it's a count. Have a title, something like "Total number of VMs".

Overall, the visual is 3 cards, then a long horizontal bar, then 3 cards. It looks like Gold is paired with Allocation, Silver is a peer to Reservation. One solution to break the visual mapping is to make the first row shorter. So the Gold, Silver, and Bronze cards become narrower."

**Result:**
- The long bar of step 4 has a title, "Total number of VMs", with the total next to it.
- The Gold, Silver and Bronze cards of step 4 are narrower than the three model cards under them, so that no class card sits above a model card.
- Not in force until the isvara pull request merges and QA has checked the page.

## The capacity planner, step 3: the Gold bars of the allocation card

The author, 2026-12-09, in the project thread, with a screenshot of the allocation card: "The gold should be equal length as that's the first thing user sees . The silver and bronze can vary accordingly."

**Result:**
- In the Allocation card the Gold CPU bar and the Gold memory bar have the same length. Silver and Bronze are drawn longer or shorter in proportion to Gold of the same resource, so Bronze CPU stays three times Gold CPU and Bronze memory 1.4 times Gold memory with the catalog's defaults.
- Not in force until the isvara pull request merges and QA has checked the page.
## The Book's tables: column widths, merged rows and header rows

The author, 2026-12-09, in the project thread, with three screenshots of the Naming Complexity table and its follow-on tables, pink lines marking where column 1 should end: "Review the columns width in various table.\n\n# Problem 1:\n1 column is wraps around too many but the other has too much space. Attached are example. I'd readjust the column 1 width to around the pink line.\n\n# Problem 2:\nrow are not merged. In the attached example, the row "choices" span 3 rows. The 3 rows should be merged."

Then, with three screenshots of tables whose header row is bold on some tables and plain on others: "Some tables have heading format, but others don't. I think the source MS word has Table Heading styles, so it seems like a translation issue."

**Result:**
- Column 1 of a Book table is as wide as its labels need, about 16 to 26 percent of the table, and the last column takes the rest. Every table on the Book pages follows one rule.
- A label that Word merges down several rows is one cell on the site, spanning those rows. The fix is in Agent E2's converter, never in the Word books.
- A first row that the Word books style as Table heading is a header row on the site, bold and shaded like the others.
- Not in force until the pull requests of Agent E2, isvara and this repository merge and QA has checked the pages.

## The two workbooks: one copy

The author, 2026-12-12, in the project thread, when asked whether the repository's copy of the Cost and Price workbook should match the copy in the store: "there should only be 1 copy actually."

**Result:**
- The two workbooks (Capacity Planning worksheet and Cost and Price calculator) have one copy: the one in the media store under `downloads/`, which the author uploads (R-DEPLOY-005, "Use the vercel copy only.").
- The copies under `build/website/site-logic/calculators/workbooks/` in the isvara repository are removed, with the uses that read them: the upload script's list of workbooks and the download route's local-disk fallback.
- Not in force until the isvara pull request merges and QA has checked it.

## The bars of step 3 in the capacity planner: the total is the reference

The author, 2026-12-17, in the project thread: "The top bar charts is confusing. For example, it's showing 101 threads as if that's the total. While it's technically correct, usable capacity does not exist in isolation. Total should always be the reference. So the total length = total capacity. In this case, usable only refers to the green part. Follow the bottom ones, as they do it better. This means the CPU Threads, CPU GHz, and memory should follow the UI of Reservation or Utilization. 3 numbers, not 1. Placed below the bar. Rename "CPU GHz" to "CPU Compute Cycles". GHz is a unit."

**Result:**
- Each of the three bars under the fields of step 3 is the total physical capacity from end to end, with no number above it for the usable part alone.
- Three numbers sit under each bar, for hypervisor, usable and buffer, as in the reservation and utilisation cards.
- The second bar is named CPU Compute Cycles; GHz stays as the unit after its numbers.
- Recorded in the isvara pull request that changes [`requirements/tools.md`](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md) and the wording file. Not in force until it merges and QA has checked the page.

## The count cards of step 4 in the capacity planner

The author, 2026-12-17, in the project thread: "At the most, the number of VMs per ESXi is 3 digits. Reduce the width of the field. Make the card 2 lines instead of 3. So the title (e.g. Gold) is on the same line with the field. Make the card wider is needed as there is space to lengthen. Same font size. Make the icon bigger, so it's easier to see. Make the calculated text "0% of the mix" easier to see. The grey + serif make it hard to read."

**Result:**
- Each card has two lines: the picture, the class name and a field of three digits on the first; the share of the mix on the second.
- The card is wider, the fonts of the name and the number stay the same size, and the picture is larger.
- The share of the mix is dark and bold, in the page's own font.
- Built in isvara pull request 299. Not in force until it merges and QA has checked the page.

## Threads for the L3 domain and the NUMA node in the VM CPU checks

The author, 2026-12-25, on the decision card of Q-E2-275 (cores or threads for the VM size check): "Threads everywhere". His reason, 2026-12-25: "Thread is where a vcpu runs. A single vCPU does and cannot run on 2 threads on a core."

**Result:**
- One unit, threads, for the L3 domain and the NUMA node in the VM size file, the NUMA file and step 2.3 of VM CPU slow in agent-e2. Each file names the unit and the reason.
- Broadcom counts cores per node unless `numa.vcpu.preferHT` is set; the files say so.
- Not in force until the agent-e2 pull request merges and QA has checked it.

## Agent E2 and loose terminology

The author, 2026-12-25, in the project thread: "Agent E2 should help simplify complexity caused by loose terminology"

The author, 2026-12-25, in the same thread, a second message: "2 threads on a core experience throughput degradation by around 37.5 percent. Agent E2 knows that. It distinguishes performance and capacity to avoid mixing up 2 sides of the same coins. Core and thread highly related but are not interchangeable"

**Result:**
- Recorded word for word. The requirement it changes is not yet written; the architect places it.
