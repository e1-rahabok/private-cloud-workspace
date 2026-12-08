# Interview, round 9

The author's input from 2026-12-06, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## How the tools page is organised

The author, 2026-12-06, asked how tools should be organised on isvara.io's tools page: along Day 0, 1 and 2, along the pillars of operations management, or with several tags. The architect proposed one primary axis (the job a reader is doing) plus tags, and asked four questions ([design report](https://github.com/e1-rahabok/private-cloud-workspace), `reports/2026-12-06-tools-organization-design.md` in the project files).

The author answered: "Question number 1, yes. Question number 2, yes. Question number 3, day 1, day 2, day 0. There is no day 3. Question number 4. Yes, it is the same."

**Result (design only; no requirement and no build until the author says go):**
- Question 1: third-party tools are listed on isvara.io, on their own page.
- Question 2: the pillar tag uses the framework's five pillars (availability, performance, security, capacity, value).
- Question 3: the lifecycle tag has Day 0, Day 1 and Day 2 only; there is no Day 3. The design sets the display order ([tools-organization.md](../design/tools-organization.md)).
- Question 4: the vCommunity Management Pack is the same product as PCM-Adapter, so it belongs with this site's own tools.

## Home page: the Applications heading and the first card's title

The author, 2026-12-06, looking at the wording folder, asked: "I look at the wording folder. It only has a few files. What's the easiest way to edit texts on each page?" and, on the home page, ruled: "For example, on the home page, see these text: Applications / Two applications for your private cloud. The above should simply be gone as they are not necessary. The first card has 2 line for title. PCM / Private Cloud Manager. It's not necessary. Simply shift Private Cloud Manager as the title. That's all"

**Result:**
- The home page's application part loses its small label "Applications" and its heading "Two applications for your private cloud" (or "An application for your private cloud"). The cards stay.
- The first card's small line under its title goes. "Private Cloud Manager" is the card's only title. The second card gets no small line either, so both titles sit at the same height.
- Changes: requirements/pages/home.md and requirements/site.md (R-SITE-021) in isvara; the home wireframes; home.md of the wording folder. The page `/applications` keeps its own heading: the ruling names the home page.

## Moving the next pages into the wording folder

Claude, 2026-12-06, in the project chat, asked: "Want me to start moving the next pages into the wording folder, one page per PR?" The author answered: "Yes"

**Result:**
- The move of R-WORDING-006 goes on with one page for each pull request, starting with the header, menu and footer (`frame.md`) and then the pages the author changes most often, in the order Claude proposed in the same thread: tools, the capacity planner, learn, practice.
- Changes: no requirement changes; R-WORDING-006 in isvara already sets one pull request for each page. Each pull request leaves the page's visible text as it was.
- Not in force until each pull request merges.

## Spec-driven Development page: a technical architecture infographic in place of "Powered by"

The author, 2026-12-06: "https://isvara-next.vercel.app/how-its-built add a section of the website technical architecture. Replace the "powered by" section with an informative infographics showing how technical components work together."

**Result:**
- The "Powered by" section of the tutorial's contents page (four cards: Next.js, Vercel, Redis, GitHub) goes. In its place the page holds one infographic of how the website's technical parts work together.
- Changes: R-CONTENT-022 and the new R-CONTENT-030 in isvara's content.md; the page spec how-its-built.md; the wireframes; the draft words in [`design/wording-drafts/how-its-built.md`](https://github.com/e1-rahabok/isvara/blob/main/design/wording-drafts/how-its-built.md); the list of facts the drawing states, [`design/architecture-facts.md`](https://github.com/e1-rahabok/isvara/blob/main/design/architecture-facts.md). The roadmap line is in M4.

## A live vCenter connection for Your own vCenter, on premises only

The author, 2026-12-06, in the project thread: "Which milestone adds a connection to a live vCenter for the Your vCenter application? Naturally this is only for the on premise deployment. If no milestone then add at the end"

**Result:**
- No milestone held it. M9 leaves out "any connection to a visitor's own vCenter", and SCOPE-19 only notes that such a connection would need a requirement that keeps credentials out of the browser and uses a read-only account.
- The new last milestone M10 holds it, after release 1.0: the application, run on premises, reads a live vCenter with a read-only account. The public site on isvara.io never offers it and stores no credential. Release 1.0 is still done when the author has reviewed M9.
- The design is open and listed, not decided: Q-WS-151 (how it signs in), Q-WS-152 (where the connector runs) and Q-WS-153 (its relation to the VCF vCommunity Adapter). Requirements R-VCENTER-015 to R-VCENTER-017 in isvara's your-own-vcenter.md hold the fixed part. No build starts until the author says go.

## One quiz of the week, no daily question

The author, 2026-12-06, in the project thread: "Why do we have Quiz of the week, today question and quiz? They are redundant as the topic is the same. Just have quiz of the week."

**Result:**
- "Today's question" goes: its page, its menu entry on the phone, its card on Practice, its box on the phone home page, its counts and its checks. `/practice/daily` redirects to the quiz of the week.
- Claude's reading of the rest of the ruling: the quiz round on a topic stays, because the reader picks its topic and the mastery map is filled from its rounds, which the quiz of the week does not give. If the author wants the round and the map gone too, that is a separate ruling.
- Changes: R-PRACTICE-001, R-PRACTICE-006 (now "There is no daily question"), R-PRACTICE-009 and R-PRACTICE-013 in isvara's practice.md; R-SITE-008 in site.md; the page specs, the wireframes and the plan lines; M6 in ROADMAP.md.
- Not in force until the pull requests merge.

## Home page: applications row, Tools row, quote and quiz row

The author, 2026-12-06, looking at the home page, ruled: "The 2 applications should be on their own, 50% of screen width. Move "Quote of the week" + Quiz of the week together forming another row." and then: "Move Tools section up, below the Application row or section. So it's above the book" and then: "The book should be by itself, so it has the full screen width."

**Result:**
- Order on the home page's desktop part: the two application cards on a row of their own, then the Tools row, then the quote of the week and the quiz of the week together on one row, then the Book on a row of its own at the full width, then Download and Spec-driven Development.
- Claude's reading of "50% of screen width": each application card takes half the width of the page's content, and the two are of equal height. The quote and the quiz likewise take half each, of equal height.
- The quote's link "CIO brief:" showed no words after the colon; it shows "CIO brief: the eleven corrections on one page", as the requirement already said.
- Changes: requirements/pages/home.md and requirements/site.md (R-SITE-002, R-SITE-021) in isvara; the home wireframes; wording home.md; the home page's layout.
- Not in force until the isvara pull request merges.

Later the same day the author ruled, on the same page: "Remove the tiny title \"Tools\". Replace the text \"Two tools to start with\" with just \"Tools\". Make 2.5 cards. The last card simply convey there are more tools, and it's a link to the Tools home page." Then: "Remove the download card altogether. It already appears 2x. BTW, is it download or downloads?" and, asked whether the label becomes Downloads, "yes". Then, on the footer: "\"Downloads  Manual  Spec-driven Development  Write to us  Team\" Add a divider or something so they are visually separated."

**Result:**
- Tools row: the heading is "Tools" with no small label; two cards and a third at half their width that says there are more tools and links to `/tools`. Claude's reading of "2.5 cards": the third card is half as wide as each of the other two.
- The Download box leaves the home page. Spec-driven Development takes the rest of its row, or the full row when alone.
- The label "Download" becomes "Downloads" in the menu, the palette, the page's breadcrumb data, requirements, wireframes and tests. The address `/download` stays. Verbs ("Download everything", "Download PDF") stay.
- The footer links get a thin vertical line between them; below 600 pixels they stand in two columns with the line between the columns only.
- Not in force until the isvara pull request merges.


## The Quiz card goes too; the mastery map stays and starts the rounds

The author, 2026-12-06, in the project thread: "It does not make sense. The map can include the quiz content right?" and "I meant you do not have to delete the map also"

**Result:**
- The separate Quiz card on Practice goes. The mastery map stays and is the way into a quiz round: a cell of the map starts a round of up to 10 questions on that topic and lens, and a link on each topic row starts a round on the whole topic. Claude's reading: the author ruled the Quiz card out, not the rounds on a whole topic; if the author wants those gone too, that is a separate ruling.
- Practice offers the mastery map, the quiz of the week and the 2am game.
- Changes: R-PRACTICE-001 in isvara's practice.md; the Practice page spec, its wording and wireframe; R-JOURNEY-005.
- Not in force until the pull requests merge.

## The concept drawing: the Workshop comes last, and the Site uses the Book directly

The author, 2026-12-06, in the project thread, looking at the drawing "The Book and five more parts, all fed by one knowledge base": "\"The Workshop\" uses everything (The Book, The Site, The Demo), so place it at the end. The Site uses The Book directly also, not just via Agent E2. So your diagram is wrong."

**Result:** the drawing of the concept page, drawn by [tools/diagrams.py](../../tools/diagrams.py), and its copies on isvara.io's home page and concept page. The Workshop is the last box, with an arrow into it from the Book, the Site and the Demo; the old arrows from the Book to the Workshop and from the Workshop to the Site are gone. The Site's arrow from the Book stays and is labelled "the Book to read and download". Not in force until the pull requests merge.

## Home page: "Since your last visit" after release 1.0

The author, 2026-12-06, in the project thread: "Defer "Since your last visit" to after Release 1.0."

**Result:** R-SITE-024 in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md), with the milestone line "after release 1.0"; R-SITE-009 and R-JOURNEY-004 lose the box; the home page code, wording and wireframe lose it; ROADMAP.md holds a line in M4 and a line after release 1.0. Claude's reading: only the home page's box and its feature wait. What's New, the phone's "This week" and the visit date kept for the welcome strip and "Continue reading" stay in release 1.0.

## A faster method with the model kept at Sonnet

The author, 2026-12-06, in the project thread: "Why do you need to ask me for this? We're in SDD mode right? What else can you do to speed up while maintaining quality? Keep model at Sonnet." Before it, the author wrote "do it" on a suggested process change to cut QA rounds.

**Result:** method/roles-and-order-of-work.md: the implementer runs the local checks before the first push and lists a self-check in the pull request before asking for QA; rulings on the same page go in one pull request; pull requests on the same files merge in a declared order; QA starts when CI is green and sends its verdict as one numbered list; nothing merges on a failing check. Quality gates are unchanged: QA still runs every scenario and the implementer still merges after QA's pass. Not in force until the pull request merges.

## A ruling that moves work updates the roadmap: the architect decides it

The author, 2026-12-06, in the project thread: "Why do you need my approval for this? We're in the SDD mode right? You come to me for requirements, scope, money, etc. This seems to be a design decision?"

**Result:**
- The rule that a ruling which moves, defers, adds or drops work edits ROADMAP.md in the same pull request, and the check that an after-release-1.0 requirement is named in ROADMAP.md, are design decisions of the architect. No approval is asked.
- Changes: R-WS-046 in workspace.md; the roadmap line in M4.6; [method/roles-and-order-of-work.md](../../method/roles-and-order-of-work.md); [tools/roadmap_coverage.py](../../tools/roadmap_coverage.py); the section After release 1.0 of ROADMAP.md.
- Not in force until the pull request merges.

## The tutorial follows each change of the method

The author, 2026-12-06, in the project thread: "You are right. Process is my decision, not yours. I should not have asked. Every time you improve, do you also add to the SDD Tutorial? Does the tutorial also cover the actual rules set in claude.md?"

**Result:**
- Answer: no check tied the tutorial to the method, and the tutorial missed rules the method already holds. The architect decides the fix, and no approval is asked.
- Changes: R-WS-047 in workspace.md; the roadmap line in M4.6; [tools/method_tutorial_map.yaml](../../tools/method_tutorial_map.yaml) and [tools/tutorial_check.py](../../tools/tutorial_check.py); chapters 12 and 13 of the tutorial.
- Not in force until the pull request merges.

## The big picture's arrows are squeezed: widen it

The author, 2026-12-06, in the project thread, with a screenshot that marks a green rectangle from the right edge of the main text to the right edge of the page: "The arrow in the diagram is squeezed. Widen the diagram. Use the green rectangle as a guidance".

**Result:** T-SITE-002f in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) adds that, at 1,440 pixels, the big picture's card starts no more than 60 pixels right of the main text and ends at the right edge of the content, and that every gap between two boxes of the drawing is at least 40 drawing units wide. The home page's picture and its page test follow. Not in force until the pull requests merge.

## Search is complete in release 1.0

Claude proposed these search capabilities in the project thread, 2026-12-06: exclusion (`CPU -memory`); quoted phrases; AND by default with an explicit `OR`; typo tolerance; highlighted matches in snippets; field filters such as `chapter:` and `type:tool`; wildcards like `cpu*`; results in groups (Book, Tools, Tutorial, Applications); keyboard navigation; a no-results state with suggestions; recent searches; and answers from the AI agent if they fit the agent's scope for release 1.0.

The author, 2026-12-06: "All are release 1.0 as search has been around for decades. It's a universal basic features. Makes sense?"

**Result:**
- Every capability above is in release 1.0, in milestone M4. They are R-SEARCH-001 to R-SEARCH-012 in isvara's [search.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/search.md); R-CONTENT-013 points to them.
- Claude's call on the last capability: an answer from the agent does not fit inside the box in release 1.0, because an Ask answer is a job of seconds to minutes with a guard in front, costs money for each question, and belongs to M5. What fits is the row "Ask Agent E2" under every search (R-SEARCH-009). A short answer inside the box is listed after release 1.0 in ROADMAP.md.
- Changes: isvara's search.md, content.md (R-CONTENT-013) and visitor-experience.md; ROADMAP.md, a line in M4 and a line after release 1.0.
- Not in force until the pull requests merge; the build follows in separate pull requests.

## Home page: the Book box in two columns

The author, 2026-12-06, in the project thread, looking at the Book box of isvara.io's home page: "Remove the section tag 'READ' above the title. It serves no purpose. Rename "the five area framework" to "The SP5 Framework". It should drill down to https://isvara-next.vercel.app/read/part-1/sp5-framework#sp5-framework directly. Change "From an object" to "By Objects". Do for the other 2. Format to 2 columns. 2nd column relatively smaller. Move the "In order" line to a 2nd column altogether, as it's not a peer to the rest of the row."

**Result:**
- The small label above "The Book" goes.
- "The SP5 Framework" is one link to `/read/part-1/sp5-framework#sp5-framework`; the second link text "Its steps, in order" goes.
- The three starts read "By Objects", "By Technologies" and "By Operations" (Claude's reading for the other two: the same plural form).
- The left, wider column holds the framework row and the three By rows. The right, narrower column holds "In order" with the Executive Summary and Parts 1 to 4 as a list (Claude's reading of "2nd column"). The box shows from 768 pixels wide, as every section of the home page does; the phone does not show it. The Open the Book button stays.
- Changes: R-HOME line 4 of the Home requirements in isvara's [home.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md); the wording folder; the wireframes.
- Not in force until the pull requests merge.

## The monthly cloud price refresh stays in GitHub Actions

The author, 2026-12-08, in the project thread, quoting the pull request's note "For the monthly update to work, turn on “Allow GitHub Actions to create and approve pull requests” in isvara, under Settings, Actions, General": "I got $200 bill on all these Actions Linux. I don't want it since Claude or Vercel can do it and I already paid both."

Then, after the usage report showed US$0 billed, and the monthly refresh uses about 1 minute a month, the author chose on a decision card: "Keep it in GitHub Actions".

**Result:**
- The monthly refresh of the TCO calculator's cloud prices (R-TOOL-012) stays a GitHub Actions workflow. The behaviour stays: once a month at the start of the month, next update 1 January 2027, the page shows the date of the last update.
- Reason: the job costs about 1 minute a month (US$0.006, covered by the free allowance), so it is not the bill. The bill comes from the checks that run on every push (isvara's checks, journeys, lighthouse and CodeQL).
- The setting "Allow GitHub Actions to create and approve pull requests" in isvara, Settings, Actions, General, must be on for the workflow to open its pull request. Claude could not set it: the API refused the path ("Access to this GitHub Actions path is not permitted through this proxy").
- The Claude scheduled task and isvara's pull request 277 for it are gone.
- Other workflows are not changed. Reducing the heavy checks is an offer made to the author, not decided.
