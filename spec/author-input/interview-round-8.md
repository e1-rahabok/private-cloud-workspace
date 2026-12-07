# Interview, round 8

The author's input from 2026-12-03, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Resolving finished threads without saying so

The author, 2026-12-03, in the project chat, after the project chat said again: "From now on I resolve a finished thread as soon as its pull request merges." The author wrote: "You said that 3x already. How to make you stop saying it again in future? We're in SDD mode. This is basic working."

**Result:** a rule in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Sessions. The project chat resolves a finished thread by itself when its work is finished and each of its pull requests is merged or closed. It makes no announcement and posts no line about housekeeping. It posts only a result, a question, a failure or the state of the open threads. The author never has to ask for it.

## VMware expert role and domain checks

The author, 2026-12-03, in the project chat, on how Claude loads VMware knowledge. The author wrote: "Whose choice? Did the Claude readme say you are VMware VCDX, an expert in vSphere performance management and capacity management? How to ensure you load VMware skills as you have 0 knowledge, hence making all sorts of dumb mistakes all over the places."

The author wrote on the sources: "Yes. why do you need more? That's 2000 pages. I thought it's too much? Remember I do not want Fable."

The author answered the proposed rules: "Do you agree with the QA row and the first-message rule above? YES." and "Screenshot questions in the quiz: in or out? I recommend in. AGREE" and "Which other domain mistakes did you find today, so the QA row is tested on real cases? I EXPECT YOU TO DO THAT. If you cannot, be specific and ask me." (Superseded 2026-12-03, see the section Screenshot questions after release 1.0.)

On the fifth pillar names, the author wrote: "A: Security and Value everywhere. The overview image text is fixed."

**Result:**
- [CLAUDE.md](../../CLAUDE.md), section Before acting: every thread starts as a VMware Certified Design Expert level specialist, reads the Agent E2 glossary and only the knowledge files that cover its task (the Word books are about 2,000 pages), and lists them at the top of its first message.
- Section Roles: each hand-off names those Agent E2 files.
- Section QA: one row per domain fact with the file, section and quoted line; a fact with no file behind it fails the build; a conflict between the file and the author's original goes to the architect.
- [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Domain: the Agent E2 file is read before a build and a QA row too, not only before a requirement.
- The pillar names are Security and Value everywhere.
- The quiz includes the screenshot questions; the architect thread writes that requirement. (Superseded 2026-12-03, see the section Screenshot questions after release 1.0.)

**2026-12-03, how to show a conflict between two sources.** On a plan to have the builder put two conflicting sources side by side with the exact lines quoted, the author wrote: "In future, no need to build. The builder does a poor job as it chops the context. Just show me links to both files, with text to search. Write down in your spec"

**Result:**
- [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Sessions: a question that depends on a conflict between two sources gives a link to each file and the exact text to search for in each, and builds no side-by-side page.

The author, 2026-12-03, on the pillars drawing (reported by the project chat): the new file `Ops Management.drawio` in agent-e2 (commit 5a0826f) replaces the old `pillar-of-operations.png`, which was missing Share. The file has Share and Buffer as separate grey boxes, and the boxes Compliance, Security, Sustainability, Inventory, Configuration, Value, Cost and Price, and tooltips on most boxes. The author also said that both finding flow diagrams are valid: the original is more detailed and Agent E2's is higher level on purpose; the finding flow stays as drawn.

**Result:** the file is the original of the pillars drawing, and its box set wins over R-DIAGRAM-003 and T-DIAGRAM-003a where they conflict; Security and Value stay the pillar names in prose (isvara's diagrams.md). The finding flow stays as drawn. Q-ISVARA-19 asks for the text of six boxes: three whose tooltips repeat another box's and three with no tooltip.

## Repeated promises of change

The author, 2026-12-03, in the project chat: "You've said "change from now on" a hundred times in the last few months. What is needed so you stop lying? Maybe trim your own rules? The rules in the repository are too long for you to differentiate mandatory and secondary rules?"

**Result:** a proposal for the author's review in [rules-trim-proposal.md](../design/rules-trim-proposal.md): the sizes of the rule files, the rules that repeat, contradict or are already checked by a tool, a draft of a short mandatory core, and a rule against promising a change. No rule is changed or deleted until the author answers.

**2026-12-03, open drawing items go to the side-by-side review.** On the open questions about the drawings (the text of six pillar boxes, the arrows without a tooltip, the unlinked boxes of the consumer and provider view, the frame at 375 pixels), the author wrote: "Document as items to review for me as part of my manual side by side review. I'll review them as one integrated set as the big picture matters more than the details."

**Result:** the items are Part B of isvara's [book-vs-agent-e2.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/book-vs-agent-e2.md), each with its page link and the source file with text to search. Q-ISVARA-19 is answered by that list. No build waits for them; each drawing stays a draft until the author's review.

**2026-12-03, the five pillars and the boxes under them.** On the rule that the pillars drawing shows no Compliance box, the author wrote: "No box title compliance is a wrong rule. There only 5 pillars of operations. Obviously, as the diagram gets details, additional boxes will appear. This thing is a logical drilling down of typical diagrams."

**Result:** the pillars of operations are five. The drawing drills down: the other boxes of `Ops Management.drawio`, Compliance among them, are the detail that appears as the drawing gets more detailed. No rule forbids a Compliance box. Recorded in isvara's [diagrams.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/diagrams.md), R-DIAGRAM-003.

## Reasoning before asking

The author, 2026-12-03, in the project chat, after threads asked about a Compliance box, about Share against Buffer, and about a difference between two finding flow diagrams. The author wrote: "Why are so mechanical ? You have written rules that load VMware domain expertise. Does that rules bring operations management, performance management, capacity management expertise and keywords?

You are asking level 101 question. You are thinking mechanically with 0 understanding of the rules you've written down"

**Why the specification missed it:** the rule named files to read and gave no order of reasoning. It loaded knowledge and left the thread to ask. CLAUDE.md's Stop and ask also treated "two documents disagree" as a reason to stop, so a detailed drawing and a higher-level one of the same model looked like a conflict.

**Result:** R-WS-040 in [workspace.md](../requirements/workspace.md) and the rule in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Domain: before any question, a thread decides as a VCDX-level performance and capacity specialist from the Agent E2 files (layer of each source, pillar of each box, lever and its layer, label against tooltip) and asks only for what the files lack. The rule lives in this one file; each repository's CLAUDE-PROJECT.md already sends work across repositories to it. The cases of that day are the test scenarios.

## Quotes moved out of the rule files

The author's words that stood inside rule lines, moved here word for word when the rules were trimmed. The rule lines keep a link to this section.

- The author, 2026-11-28: "Anything under $10 no need my approval" (was in spending)
- The author, 2026-12-03: "you butchered the cadence map. It was ALREADY in HTML, why did you need to redesign it?" (was in conversions.md)
- The author, 2026-12-03: "ensure you follow the original. Do not create ugly diagram." (was in conversions.md)
- The author, 2026-12-01: "Next time, always give context when you are asking", after a question about "the zip" that did not say which zip (was in replies-and-questions.md)
- The author, 2026-12-02: AI-written pages for people still held generated wording (was in writing.md)
- The author, 2026-12-02: "pick Level 400 but short", said earlier, recorded nowhere, and the opposite written as the rule (was in project-chat-and-threads.md)
- The author, 2026-12-03: "In future, no need to build. The builder does a poor job as it chops the context. Just show me links to both files, with text to search." (was in project-chat-and-threads.md)
- The author, 2026-12-02: "You decide. We're in SDD mode. You ask for requirements with full context not short form" (was in project-chat-and-threads.md)
- The author, 2026-12-03: "You said that 3x already. How to make you stop saying it again in future? We're in SDD mode. This is basic working." (was in project-chat-and-threads.md)
- The author, 2026-11-30 (was in project-chat-and-threads.md)
- The author, 2026-12-02 (was in lab-vercel-domain.md)

## Rulings kept in chat and lost to the specification

The author, 2026-12-03, in the project chat, on the quiz judge that was ruled "after release 1" in chat several times and never reached the specification, so that five rounds of judge work were wasted: "Move after release 1. I've been saying this again and again. Why you keep ignoring the spec? Always update the spec." and "That's why I said you wasted time and tokens. The Chat is a flaw in  Claude architecture as you forget about the spec"

**Why the specification missed it:** the rule to record the author's words existed, but only as one bullet in the Sessions section, and a thread that acts on a ruling relayed in chat has no step that makes it look in the specification first.

**Result:** rule 22 of the mandatory core in [CLAUDE.md](../../CLAUDE.md) and R-WS-041 in [workspace.md](../requirements/workspace.md): every ruling is written word for word into this folder and into the requirement or roadmap line it changes, in the same session and before any thread acts on it. A thread told a ruling checks the specification first and, when the ruling is missing, sends it to the architect to record and waits. No tool can read chat, so QA compares each ruling in a thread with the specification.

- **The quiz's model judge** (isvara R-PRACTICE-003, R-PRACTICE-012), 2026-12-03:
  - Words: "Why do we need the judge? What is the problem you are trying to solve? Agent E2  questions are proven"; "You already updated the spec that a judge is not needed. That's after release 1."; "Move after release 1. I've been saying this again and again. Why you keep ignoring the spec? Always update the spec."
  - Result: the judge moves after release 1.0 and no release 1.0 gate reads it; the free checks stay; no check or reading keeps a question out for arithmetic (unenforced in release 1.0), and Agent E2 corrects any question that needs a computed value.

## Infrastructure questions until release 1.0

The author, 2026-12-03, in the project chat, on threads that kept asking infrastructure questions while the author wanted to compare the new website with the live one by hand

**The author's words:** "You said no more infrastructure questions to me until release 1.0 is out so that we can focus on the manual side-by-side website comparison. Why did you keep on asking unnecessary questions before you deliver the new website for manual side by side review? Stop!"

**Why the specification missed it:** the earlier ruling was given in chat and no rule in the core or the roadmap held it, so a thread that did not remember it asked.

**Result:** rule 9 of the mandatory core in [CLAUDE.md](../../CLAUDE.md), and the milestone M4.6 line in [ROADMAP.md](../../ROADMAP.md): until release 1.0 is out, no thread asks the author about infrastructure, CI, repository settings, emails or tooling. It decides, or records the point for after release 1.0.

## Screenshot questions after release 1.0

The author, 2026-12-03, in the project chat, after being told that a quiz play is 10 questions drawn from the pool of 36 (R-PRACTICE-002).

**The author's words:** "If yes defer screenshot question to after release 1. Focus on delivering the new isvara site for my manual side by side comparison. I need to see the whole thing first. Details can follow later"

**Result:** the quiz and the daily question of release 1.0 hold the pool of 36 text questions of R-PRACTICE-009 and no question with an attachment. Showing the screenshot, chart or table of a question on isvara.io, the Agent E2 export step that carries a question's images, and the specification of both move to the list After release 1.0 in [ROADMAP.md](../../ROADMAP.md). No release 1.0 gate reads them. The rule that leaves attachment questions out of the pool (SCOPE-10, R-PRACTICE-009) stays as it is.


## Agent E2 is not a speaker of content

The author, 2026-12-03, in the project chat, after seeing the heading "What Agent E2 says about" on the parallel site.

**The author's words:** "The site has many instances of "What Agent E2 says about ". Agent E2 is just an AI Agent. It answers questions, that's all. It is not an influencer or guru that gives unsolicited advice. Even if it does, visitors don't care. What they care is the content. The overall website is already full of text and not enough infographic."

**Result:** R-CONTENT-027 in isvara's content.md, a bullet in [writing/README.md](../../writing/README.md) and three `page_phrases` in [flagged-phrases.yaml](../../writing/flagged-phrases.yaml). The infographic remark is a proposal list for the author, not yet a requirement.

## The home page's answer card, the "For leaders" label and the question's code block

The author, 2026-12-03, in the project chat, with two screenshots of the new site's home page and of the quiz of the week.

**The author's words:** "Why does the title say "The Answer"? Nothing is clickable. What is site functionality or feature you're trying to show off here? Misconception? Show me the spec that resulted in this nonsensical design. BTW, it's placed next to a quote, but unrelated to it. The title "For Leader" is way too obscure. CIO won't have time to search. Bad formatting on the question. That's supposed to be esxtop. So it should be monospace font."

**Result:** [R-SITE-002](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) in isvara: the author's answer is a line under the home page's title, the quote of the week stands in a box of its own, titled by itself, and the link to the page for CIOs reads "CIO brief: the eleven corrections on one page"; the menu and the page carry the name "CIO brief". [R-PRACTICE-013](https://github.com/e1-rahabok/isvara/blob/main/requirements/practice.md) in isvara: a question's fenced block shows in monospace on the quiz, the quiz of the week and the daily question.

## Never invent a requirement

The author, 2026-12-02, in a project thread, as quoted in the closed [pull request 286](https://github.com/e1-rahabok/private-cloud-workspace/pull/286).

**The author's words:** "DO NOT EVER COOK UP YOUR OWN REQUIREMENTS. EVERYTHING HAS BEEN DOCUMENTED IN THE REPOSITORIES. IF NOT, THEN ASK ME, THEN DOCUMENT, THEN BUILD. NEVER BUILD FROM CHAT"

**Result:** three lines in [replies-and-questions.md](../../method/replies-and-questions.md), section Before acting.

## Branches are Claude's responsibility

The author, 2026-12-04, in the project chat, after a thread asked the author to name which branches to delete.

**The author's words:**

> You broke your own rule. It is SDD. You ask me for requirements and scope. You design and build. So branches are 100% your creation and responsibility. Makes sense?
>
> Why you keep breaking your own rule? Didn't you trim it down? Is it still too much for Sonnet?

**Result:** a line in [git-and-merging.md](../../method/git-and-merging.md): no thread asks the author to keep, delete or judge a branch.

## Branches left behind by closed pull requests and test branches

The author, 2026-12-04, in the project chat, after a thread listed branches to keep and then asked which to delete. The author wrote (ruling above): "delete both." and asked: "How to prevent you from creating branches you don't clean up?" Offered a proposal by the thread, the author wrote: "You're The Architect. Do what you think makes sense"

**Result:**
- R-WS-043 in [workspace.md](../requirements/workspace.md) and DESIGN-28 in the [system design](../design/system.md): the branch cleanup also deletes a branch whose pull request is closed, merged or not, because the pull request keeps the commits; a branch ahead of `main` with no pull request is never deleted, and a run fails and names it once its last commit is a day old.
- This replaces the earlier line "Never delete a branch that is ahead of main" (the author's words of 2026-11-28, [round 6](interview-round-6.md): "Normally we delete only if they are not ahead."). A branch ahead of `main` is deleted only when a closed pull request holds its commits.
- [git-and-merging.md](../../method/git-and-merging.md) and rule 16 of CLAUDE.md: a session opens the pull request of every branch it pushes, a test branch included, and closes the pull request when the work ends without a merge.

## The tutorial: pictures, no project history, plain language

The author, 2026-12-04, in a project thread, on the tutorial's page at the parallel site, `/how-its-built`.

**The author's words:**

> The Spec-Driven Development tutorial lacks infographic. https://isvara-next.vercel.app/how-its-built. It is a lot of text.
>
> See attached. The list of 20 steps are duplicated on the home page. I think the home page should be infographic, instead of yet another list.
>
> Many texts are not even tutorial. It contains irrelevant information.
> For example:
> "A repository or a site that strangers can open needs rules that a private one does not. This chapter teaches the rules this project added after it found, on 2026-12-01, that four of its five repositories were public with no audit on record. Each section says what the rule is, why, and which check or prompt enforces it."
>
> The AI-Speak and LLM-lese is still very strong.
> For example:
> "A plan for a VMware administrator who has read this tutorial and wants to run the whole method once on their own work. It takes about a week of evenings. The plan runs the loop from end to end: your input, the architect's specification change, the hand-offs, the build, QA's report, the merge and the architect's report. The example is invented for this chapter; swap in your own."
>
> Thoughts? If you agree, review them all, and improve. You're in SDD mode.

The screenshot showed the contents page of the tutorial: a sidebar of the chapters and, beside it, the same chapters as a list.

**Result:** [R-WS-042](../requirements/workspace.md) and the findings of [tutorial-rework.md](../design/tutorial-rework.md). The tutorial gets pictures where a picture teaches better, the contents page shows the method as an infographic in place of a second list, project history leaves every chapter but the case log, and every chapter is rewritten in plain, direct language, with a check on the new text. The earlier pass fixed only the lines the author quoted; this one reviews and rewrites every chapter.

## The floating Ask button

The author, 2026-12-04, in the project chat, on the small "Ask E2" button that stays on every page of the parallel site: "Why do we need that floating  "Ask E2" small widget? The ask agent E2 feature is already accessible from the top menu. Why does it have to be floating on every single page?"

**Result:** the question reads as a rejection of the button. [R-SITE-022](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) in isvara: no Ask button floats over any page; Ask stays in the header, on ⌘I, in the select-to-ask action and in the right column of a page of the Book. The button came from the first design of the site and no requirement asked for it; the only text that names it is one line of the visitor experience page.

## The chapters of the Book

The author, 2026-12-04, in the project chat, with four screenshots of the parallel site: the sidebar of Part 1, the panel "The Book, in its own order" for Part 1, the same panel for Part 3 and the sidebar of Part 3.

> You did not update the headings properly. The old isvara.io got the hierarchy wrong. It treats subchapter as a chapter, so it ended up with many chapters. Performance is Part 1 Chapter 2, not 1.9.
>
> See Part 3 is also wrong.
>
> Are you able to fix? Use the MS word files as the authority and fix.

The screenshots showed Part 1 numbered 1.1 to 1.12, with Performance Management as 1.9, and Part 3 numbered 3.1 to 3.12, with Performance as 3.8; the panel listed the same pages in one flat list.

**Result:** [R-CONTENT-028](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md) in isvara and [book-numbering.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/book-numbering.md): a chapter is numbered by its place in its Part and a section by its chapter, as the Word books' heading styles set them. 41 differences are listed, in Parts 1, 2, 3 and 4 and the Executive Summary. The Word files were not readable in the cloud session, so the outline is read from the author's five PDF files, whose bookmarks are the Word heading styles.

## A small headings file for the Book

The author, 2026-12-04, in the project chat:

> The books will keep on changing in the future. To make it easier for your, you can assume vercel will have 1 small file that only has the headings. So it's tiny table of contents files. You can use it to save your time in the future. What should you do so you're aware of this facility?

The author, 2026-12-04, in the project chat, with a screenshot of the media store (folder `downloads/toc`, five Word files of 18 to 54 KB):

> The TOC is under a subfolder

**Result:** [R-CONTENT-029](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md) in isvara. The files are five table-of-contents Word files the author keeps in the media store at `downloads/toc/`, one for each book, with only the headings. They are the authority for heading hierarchy and numbering. A thread that touches a Book heading reads them before any full Word file or PDF, and the numbering check compares the site's outline with them. The repository generates no second table of contents. A rule in this repository's [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) makes every thread read them first.

## Quote of the week opens with the wrong line

The author, 2026-12-04, in the project chat, on the page of week 50 of isvara-next (screenshot):

> Shouldn't the quote start with the mistake? It should begin with the incorrect or wrong quote first to set the context properly.
> Then it should say "Wrong", then starts the correction.
>
> Make sense?

**Result:** R-SITE-012 in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) and its test T-SITE-012c. Each week's page and the home page's box show the wrong line struck through, then the label "Wrong", then the quote. A week that states a method has no wrong line and shows the quote alone. The author's request accepts the wrong lines of the schedule for these two places; the CIO brief keeps its own rule (R-SITE-014).

## A short spec for each page

The author, 2026-12-04, in the project chat, on how the isvara.io build is specified: "My view: yes, but short. One spec per page: purpose, sections in order, exact key wording, and rules. No pixel detail." and "No need the rule. Just the functionality so I know what to expect roughly. Right now, the whole build feels like magic. It's far from SDD that you promised me." The earlier line the coordinator quoted: "Shouldn't there be a spec for each page? Otherwise a regeneration of the whole isvara.io site can result in a vastly different layout and content."

**Result:** one short file for each page of isvara.io in isvara's [requirements/pages](https://github.com/e1-rahabok/isvara/tree/main/requirements/pages), with a coverage table in its README: purpose, sections in order, what the visitor can do, and where the content comes from. No new rule and no check, as the author said. The roadmap line is in M4.

## Capacity planner spec and CIO brief paths

The author, 2026-12-05, in the project chat, on the page specs (isvara#143) after QA:

> Capacity planner spec has layout wording and says “copy or print” while the page shows Copy link and Share.
> The CIO brief page shows raw paths like /read/part-1/... as visible text. That is a page defect.
>
> fix. Use the same Sonnet Medium

**Result:** the capacity planner's page spec states functionality only and matches the page (Ask, Copy as Markdown and Print report on a desktop; the invitation with Copy link and Share on a phone). R-SITE-014 and T-SITE-014b in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md): the CIO brief shows each link's section title on paper, never a path or an address, and the page test fails when a path shows as text.

## Why the page specs came late

The author, 2026-12-05, in the project chat: "The spec pages https://github.com/e1-rahabok/isvara/tree/main/requirements/pages are useful. Do you agree? If yes, why were they omitted before since your rule says Spec-driven development? What are the lesson learned here so it does not happen again?"

**Result:** the rule in method/requirements-and-tests.md names the page spec; R-SITE-023 and T-SITE-023a to 023c in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) make `npm run check:site-map` fail when a page has no spec. The cause is in the case study, day eleven.

## The website folders follow the order of professional software development

The author, 2026-12-05, in the project chat: "How should website development folder be structured so it reflects professional software development methodology? Shouldn't be Requirements --> Architecture --> Design --> Build --> QA? This means 5 top level folders, not 2."

"Is /spec meant to capture the requirements and design, that drives the implementation at /website? If yes, what is the flow? There are multiple subfolders under /spec so it's unclear to me. What's the dependency and relationship among them?"

"The folder fleet-console exists 2x. One is at the root folder. Why does it exist at the root folder?"

"https://github.com/e1-rahabok/isvara/tree/main/website has many subfolders. They don't seem logical to me."

"You're the website application architect. You know the best practice of web application development. Review and improve as you deem appropriate. You have my full approval."

**Result:** R-REPO-014 in isvara's [clean-up.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/clean-up.md) replaces R-REPO-013: the top level holds five folders in the order of the work: requirements, architecture, design, build and qa. The move is three small pull requests, moves only, each with QA's report.


## Try every tool before asking

The author, 2026-12-05, in the project chat, on being asked to set a Vercel setting that a builder later set with the connector: "So why did you ask me? How to prevent unnecessary ask to me? It's unnecessary since you can do yourself."

Then: "You keep on adding rules. It becomes bloated and you eventually follow none. How to prevent?"

Then: "That's not what I meant. You're doing Spec Driven Development. You decide. I'm merely trying to help you by telling you that you can't follow too many rules. What's your limit as Sonnet with Medium effort?"

**Result:** the decision is the architect's: 12 always-loaded rules at most, each short and testable. The core went from 22 rules to 12 (rule 4 holds the try-every-tool rule). tools/core_rules.py caps it at 12 rules, 28 lines and 658 words, with 7227 words for the core and the task files together, so a new rule means merging or removing one. Every rule merged, moved or dropped is listed in [core-cut-2026-12-05.md](../design/core-cut-2026-12-05.md). The detail is in method/replies-and-questions.md, section Before asking the author to act.

## No reports for the author

The author, 2026-12-05, in the project thread: "I don't want any report. Why do you think I need reports? I give requirements only, you do the architecture and design and build and test. At the end, there is a website, which I will verify manually. So where does the report come in this SDD software development cycle?"

**Result:** the author gives requirements and verifies the finished website by hand. Claude writes no report, audit or plan for the author. A QA verdict is a comment on its pull request, for the architect and the builder, and is not sent to the author. Project files hold no document written for the author.

## Software practice in the tutorial

The author, 2026-12-05, in the project thread: "Add knowledge like this to the SDD software development tutorial. VMware admin unlikely to know as they are not application developers."

"Like this" refers to the explanations the author had just been given in the project chat of journeys, Lighthouse and the checks that run on a pull request.

**Result:** R-WS-044 in [workspace.md](../requirements/workspace.md): the tutorial teaches the software terms an agent's reports use, each with a VMware analogy, in the chapter that holds the matching topic.

## Your own vCenter stays in the isvara repository

The author, 2026-12-05, in the project thread, asked whether Your own vCenter should be a separate repository so administrators can download and copy it: "VMware admin who comes to the website will value applications more. So the Your vCenter, which is a demo application, is something that they will play more with their own environment. I think it should be a separate repository so it can be downloaded and copied. Do you think it makes sense? Don't implement yet. Just analyze"

After the analysis the author ruled: "Keep as it is. Document as future enhancement after release 1"

**Result:** the 2026-12-01 ruling stands (R-VCENTER-011, R-VCENTER-014, DESIGN-35, SCOPE-20 do not change). The idea of a separate or mirrored repository is recorded as a later item in SCOPE-19 and in the roadmap's list after release 1.0.

## Home page: order of the sections

The author, 2026-12-05, in the project thread, after editing [requirements/pages/home.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md) in isvara: "I updated the https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md. Just rearranging the section. Is it clear to you? If yes, execute."

The edit set this order: the title, sentence, search and Ask as a two-column split; the big picture ("Parts of the product, with a link to the whole concept") as the second column; the two applications; the quote of the week "with the mistake it corrects shown in red above it" (before, "struck above it"); this week; the quiz of the week; the Book; Download and How it is built; the footer.

On a card asking whether the wrong line should be red only or red and struck through, the author chose "Red only, no strike".

**Result:** isvara's [R-SITE-002](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) takes the order of home.md; R-SITE-012 shows the home page's wrong line in red with no line through it, and keeps the strike on the page of each week. The columns of each row are Claude's design: first part 7 and 5 of 12 columns, applications and quote 7 and 5, quiz and Book 4 and 8. "This week" stays on the phone's home page only, as before.

## Wording kept apart from code

The author, 2026-12-05, in the project thread, after Claude answered that the way to change the site's wording was to describe the change: "That is both too slow and imprecise. My changes are limited to text (wording)."

The author, 2026-12-06, in the project thread, asking how to find the file of a page: "That assumes the file exist. How do I know which file is which? For example the home page is which file"

After Claude proposed a folder of wording files, one for each page, the author, 2026-12-06: "go"

**Result:** [R-WS-045](../requirements/workspace.md) and isvara's R-WORDING-001 to R-WORDING-006 ([wording.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/wording.md)): the wording of the site sits in one folder, one plain file for each page, so the author edits it in the GitHub web editor and a pull request of wording alone needs no roadmap line. Claude's design: the format, the checks and the order of the move are in the requirement. Not in force until the pull requests merge.

## The home page's main text

The author, 2026-12-06, in the project thread, on the home page's main text. From "Isvara, a field guide to running a private cloud" to "Private Cloud Management." And from "A Book on VMware Cloud Foundation and vSphere operations, written for administrators, with Agent E2 to answer questions from it. Most teams learn of a problem from a user complaint or an alert. The Book moves operations to a service level agreement measured on each virtual machine, so the team sees the problem first." to "something along the line of: Best practices for running a VMware-based private cloud for  enterprise. This site contains tools, application and AI Agent to aid VMware Professionals and IT Leaders in transforming a complaint-based and alert-driven IT operations. It provides practical steps to evolve to proactive operations, a necessary step toward automated, self-driving based on the 4 types of SLA. Fix any grammatical errors above."

**Result:** isvara's [home.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md) section Main text holds the title and the paragraphs, with the grammar fixed and no claim added. Claude's design: "SLA" is written out once as "service level agreement", as the old text did, so the page defines it. The site name and the page title tags keep "Isvara" because the author asked for the home page's main text only. Not in force until the pull requests merge.
## Home page: one set of links, Spec-driven Development

The author, 2026-12-06, in the project thread: "The home page should minimize duplicate. The top menus and the bottom menus overlap. They are showing the same links, and it becomes crowded.

Remove "About Us" and "How it's built" from the top.

Only keep the following from the bottom:
Downloads
Manual
Spec-driven Development
Write to us
Team

Change "How it is built" to "Spec-driven Development". Move "Powered by" inside it."

**Result:** isvara's R-SITE-001 and the footer of its design: the header loses About us and How it's built; the footer keeps Downloads, Manual, Spec-driven Development, Write to us and Team; the tutorial is named Spec-driven Development wherever its name shows, and "Powered by" becomes a section of its contents page. Claude's design: the address `/how-its-built` stays, so no link breaks. Not in force until the pull requests merge.

## The Cost and Price calculator comes back, as a guided flow, and is named the TCO calculator

The author, 2026-12-06, in the project thread: "https://isvara-next.vercel.app/tools is missing the Cost and Price calculator. Add it back. The current tool is confusing, not user friendly. It should use a flow to guide, so the widgets are related. VMware Admin must be able to see how the numbers are connected."

**Result:** SCOPE-9 no longer drops the cost calculator. isvara's R-TOOL-001 loses it from the dropped list, and R-TOOL-011 to R-TOOL-014 in [tools.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md) specify it as a flow of six steps in which each step shows the numbers it takes from the step before, with the formula and the values filled in. Claude's design: the page is at `/tools/tco-calculator` and the old address redirects to it, so old links work; the VMs per host come from the capacity planner's module; every price is a typed input with an example default from the author's workbook, marked as an example; the saving is a result and may be negative. The author's earlier review of the tool (isvara's [tools-review.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools-review.md), section 9) stands. Not in force until the pull requests merge.

## Home page: one-line title, the big picture as one infographic, full-width Search and Ask

The author, 2026-12-06, in the project thread:

"On the home page, the title "Private Cloud Management" should be 1 line, not 2. To make space, shift "The Big Picture" down, at the same vertical position with the text "Best practices for running a VMware-based private cloud for enterprises."

Replace the entire section of "The Big Picture" with a single, simple infographic. Similar to the infographic at https://isvara-next.vercel.app/concept, but far less word. It should show minimal text, such as just "The Book", "The Site", "The Brain", etc. Clicking on it will open the https://isvara-next.vercel.app/concept.

The Search bar and The Ask bar can then span the full width. This gives more space to type.

Is it clear?"

**Result:** isvara's [home.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md), R-SITE-002 and the wireframes of the home page. Claude's design: the labels are the six names of the concept page's drawing (The Book, The Workshop, The Site, The AI Brain, The Data, The Demo), the whole drawing is one link to the site's own `/concept`, and on a phone the page keeps its short set with no infographic, as before. Not in force until the pull requests merge.

The author, 2026-12-06, in the project thread, on the name and on the home page: "Add tools to the home page. It should have its own row full width of the screen. Show only 2 cards so there is ample space without the need to show many lines: the capacity planner card, and the TCO calculator card, which is a renamed cost and price. And then add a link to more tools that will open up the tools homepage."

**Result:** the tool is the TCO calculator in its name, address, card and words (R-TOOL-011 in isvara's [tools.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md)), and the home page gets a row of tools across its full width with two cards and a link "More tools" to `/tools` (R-SITE-002, T-SITE-002g in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md); the home wireframes). Claude's design: the row sits under the applications and the quote of the week; the page says once that TCO means total cost of ownership. Not in force until the pull requests merge.

## Advanced troubleshooting: an infographic

The author, 2026-12-06, in the project thread, on https://isvara-next.vercel.app/tools/advanced-troubleshooting#b2: "remove the presentation mode. So no need the "present" button and the timer. No need the "menu" at the bottom (see "premise", "incident", row).
 No need complex animation with zoom in and out as it's confusing. 
No need the big overall frame, the rounded rectangle, as it's no longer a presentation. Simplify to be an infographic that visitors manually click each box to read more."

**Result:** isvara's [R-TOOL-010](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md) and the page's spec. The page shows its boxes in four regions; a click opens one box in place and shows its detail; one box is open at a time; no camera, timer, Present button, contents row or outer frame. Claude's design: the speaker notes of the talk, reachable only in presentation mode, stay as a short "From the talk" list inside each open box, so no content is lost; the address `#b2` still opens the premise box. Not in force until the pull requests merge.

## Home page: a Tools row with two cards and a link to more tools

The author, 2026-12-06, in the project thread: "Add tools to the home page. It should have its own row full width of the screen. Show only 2 cards so there is ample space without the need to show many lines: the capacity planner card, and the TCO calculator card, which is a renamed cost and price. And then add a link to more tools that will open up the tools homepage."

**Result:** isvara's [home.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md), R-SITE-002 and the wireframes of the home page. Claude's design: the row sits last on the desktop page, under the Download and Spec-driven Development boxes; each card has a name and one short line and opens its tool; a link "More tools" opens `/tools`. The row is part of the desktop set; the phone keeps its shorter set, because the tools are best on a desktop. The TCO calculator is the Cost and Price calculator under its new name, at `/tools/tco-calculator`; its card shows without a link until its page is in the build.

## Historical decision notes in documents

The author, 2026-12-06, in the project thread: "Review the markdown files. I think it has a lot of historical documentation on author's decision. For example, some markdown files say that author or Iwan or e1  decided or said this on this date. I don't think they are relevant for VMware admin who are going to take the repository offline or study the repository. Is it useful for Claude Code? If it is not, remove all these historical notes and decisions as they not relevant for future. 

Thoughts? Make sense? If yes proceed to clean up."

**Result:** a rule in [writing/README.md](../../writing/README.md), section Rules for every document: a document states the rule and does not say who ruled it or when. The rulings stay in this folder, word for word, and a requirement names the ruling by its ID in its Source line. The inventory and its classes are in [spec/design/history-notes-inventory.md](../design/history-notes-inventory.md). The first clean-up removes the narration that nothing reads: names and dates of rulings in the roadmap, method files and design pages. Claude's finding: the records here, the question files with their answers, and the decision log of PCM stay, because checks and requirements read their IDs.


## The page-writing check: rebuild pull request 36 on main

The author, 2026-12-06, answering a decision card on isvara's pull request 36 (the page-writing check) and a second old pull request: "Rebuild 36, close 5".

**Result:** isvara's pull request 36 is 343 commits behind `main` and conflicts, because the site moved into [`build/website`](https://github.com/e1-rahabok/isvara/tree/main/build/website) and the wording folder now exists. The check is rebuilt on a fresh branch from `main`, in the folders of `main`, and its new pull request links pull request 36. Pull request 36 closes, with a link, once the new one has passed QA and merged. R-WS-039 keeps its requirements; its path to the 2am incidents follows the move. Not in force until the pull requests merge.

## Dependabot: grouped weekly updates, major versions ignored

Claude's suggestion, 2026-12-06, in the project thread: "keep security updates and group minor updates weekly. Ignore major bumps until you plan them."

The author, 2026-12-06, in the project thread: "Yes set up"

**Result:** DESIGN-25 in the [system design](../design/system.md) and R-WS-012 in [workspace.md](../requirements/workspace.md). Each repository's [`.github/dependabot.yml`](../../.github/dependabot.yml) runs weekly, groups minor and patch updates of each package system into one pull request, ignores major versions of npm and pip packages, and still opens a security update at once. Claude's design: GitHub Actions keep major versions allowed, because a new major is a tag change that CI judges at once. Not in force until the pull requests merge.
