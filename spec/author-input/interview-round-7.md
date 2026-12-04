# Interview, round 7

The author's input from 2026-12-01, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The richer MCP server

The author, 2026-12-01, in the project chat: "Did you forget the MCP functionality? Looking at the new capabilities and functionalities of the new Isvara, redesign the MCP so that it is richer and providing greater functionality. Does it make sense?"

**Result:** yes, with limits. The redesign is the requirements of isvara's [mcp.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/mcp.md), in milestone M7, where the MCP endpoint already is. The one choice that is the author's, whether the tool that asks Agent E2 stays open to anyone, is Q-ISVARA-13 in isvara's OPEN-QUESTIONS.md.

## Your own vCenter: a standalone application that administrators fork

The author, 2026-12-01, in the project chat: "Why does milestone 9 needs milestone 7? Your own vCenter should open a website by itself because it is a standalone application. It is a website to be deployed on-premise. Isvara.io has two web applications. The first one is your vCenter. The second one is PCM. Is it clear? Does it make sense? Anything else I miss?"

**Result:** yes. Your own vCenter runs by itself, so M9 needs M2 and not M7: SCOPE-20, DESIGN-35 and R-VCENTER-001, R-VCENTER-009 to R-VCENTER-013, with the roadmap arrow from M7 to M9 removed. Only the site's Demos menu entry waits for M7.

The author, 2026-12-01, on whether the application's zip reaches customers: "Zip of the MS Word files? Sure" (not taken as an answer to Q-WS-143 or Q-WS-144: it quoted no question, and its subject is the Word books).

The author, 2026-12-01: "The goal is to encourage VMware admin to learn vibe coding. So they should not be downloading an installer of any application. Instead, they should fork the repository source code and download to their private cloud."

**Result:** answers **Q-WS-143** (does the zip reach customers in release 1.0: no zip and no installer exists at all) and **Q-WS-144** (is the zip public or private: there is no zip; the source is what is shared). SCOPE-20, DESIGN-35 and R-VCENTER-010, R-VCENTER-011 and R-VCENTER-014 now say that an administrator forks the source, builds a folder of static files, deploys it in their private cloud and merges upstream changes into the fork. Nothing installable is published. What stays true from the earlier design: a folder of static files, no server code, works with the network cut, no third-party script or font, a sample nginx configuration, settings kept in the browser, and the hosted copy on isvara.io as the demo. What goes: the release zip, its checksum, the version file that served the zip, and "an update replaces the folder". The one input still needed is the licence of the source to be made public and the go to publish it: Q-WS-145.

The author, 2026-12-01: "Now I'm confused. Your feed center is part of Isvara repository. It is not a separate repository. Why can't you make the Isvara repository public without license? I've made the rest public without license"

**Result:** closes **Q-WS-145** (no separate repository, no mirror workflow, no mirror token): the source is isvara's [`fleet-console/`](https://github.com/e1-rahabok/isvara/tree/main/fleet-console), public with the isvara repository, and no licence file is added (Q-WS-147, closed by the author on 2026-12-01). SCOPE-20, DESIGN-35, R-VCENTER-009 to R-VCENTER-014 and R-SITE-021 now say so. Then, on the same day: "Go ahead make it public", for the isvara repository, after the gate of R-WS-025 (isvara's row in [public-readiness.md](../design/public-readiness.md)).

The author, 2026-12-01, on where the screenshots in the agent-e2 and PCM-Adapter documents came from: "My labs. Why you care? Close it."

**Result:** the notices of agent-e2 and PCM-Adapter record the screenshots as the author's own lab; the question is closed.

The author, 2026-12-01, once the Word and Excel files were in the store: "all you have to do is convert to PDF, using the copy already in vercel, via the vercel API".

**Result:** a session may write the store through the Vercel access the author gave, in memory only, never printed, logged or committed; R-DEPLOY-005 in isvara's [deployment.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/deployment.md) allows it beside the laptop run. R-WS-011 still holds: no repository holds a token. The author still gives the go for each upload.

The author, 2026-12-01, on which copy the conversion reads: "Use the vercel copy only." And on the figures: "All the images are in Agent E2 repository, or embedded inside the MS Word files. There is no external image source."

**Result:** the PDF conversion reads the Word files of the store and nothing else; the figures come from Agent E2 and the Word files, with no other image source (R-DEPLOY-005).

The author, 2026-12-01, asked why the reviews of the tutorial, the hosted copy of Your own vCenter and the infographic cannot wait: "Why can't this wait until the website is up so I can review side by side?"

**Result:** one final batch of reviews on the whole parallel site, beside the live site; no build waits for a review. R-CONTENT-018 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/spec/requirements/content.md) no longer holds the next course until the CPU course is read.
The author, 2026-12-01, on the milestones not done (M3.6, M4, M4.5, M5, M6, M8, M9): "Go get roadmap M3.6, M4, M4.5, M5, M6, M8, M9 done. Is there any information needed from me?"

**Result:** the order of work of [ROADMAP.md](../../ROADMAP.md) lets those builds run beside the open milestone, on the parallel site only; the exception is in section Rules of the milestones and in [the build plan](../design/build-plan-remaining-milestones.md).

The author, 2026-12-01, gave the alert address for R-WS-028 in the project chat. It is kept as the variable `ALERT_EMAIL` of the checking service and in no repository file.

**Result:** the alert address is given. Superseded on 2026-12-02: the alert goes by GitHub's email for an issue assigned to the author, so R-WS-028 names no variable and no repository holds the address.

The author, 2026-12-01, on the budgets and token expiry dates that the session had listed as still needed: "Don't worry about it. Go get your job done."

**Result:** the session sets the budgets of R-WS-029 and the expiry dates of R-WS-030 from their defaults and asks nothing; CONSTRAINT-1 still holds for a paid step of US$10 or more.

The author, 2026-12-01, on the laptop and token steps of a store write: "That token step was a complete waste of my time", and he asked how the runbook keeps a session from asking again.

**Result:** a store write runs in the cloud: a deployment of `isvara-next` whose build step uses the project's own token through a temporary link of the store, removed after the last upload; the author types no token and uses no laptop (R-DEPLOY-005, T-DEPLOY-005m; [the runbook](../design/settled-answers.md)). The author's own link of 2026-12-01 is that temporary link.

The author, 2026-12-03, on the cadence map of the parallel site: "you butchered the cadence map. It was ALREADY in HTML, why did you need to redesign it? Where in the spec did you write down you need to overhaul HTML input to a totally different diagram?"

**Result:** the specification never said to keep the original layout, and requirement R-DIAGRAM-001 forced every drawing into one grid of boxes. Each drawing now keeps the layout of the author's original (R-DIAGRAM-005 in isvara's diagrams.md), and the rule for every conversion of the author's input is in CLAUDE-PROJECT.md, section Conversions.

The author, 2026-12-03, on the cadence map's Technical details gallery: "The gallery is for you to use in the book pages. It's not meant to go together as 1 set in a page by itself. It's part of The SP5 Framework. I supplied the page to override the book as it's in HTML format."

**Result:** the gallery's drawings are figures for pages of the Book's SP5 framework part and not a page set of their own; the author's HTML page overrides the Book where they differ. Q-ISVARA-16 keeps its question on the four information panels, and Q-ISVARA-15 and 17 on which source wins are asked again with this answer in view.

The author, 2026-12-03, on the four open choices of the six drawings (Q-ISVARA-15 to 18 in isvara's OPEN-QUESTIONS.md): "1. Live is 5 second. Monthly is 1 day. Update Agent E2 as appropriate. Ensure knowledge is sync 2. You can port and link, but ensure you follow the original. Do not create ugly diagram. 3. Mine 4. Agree"

**Result:** the cadence map shows Live 5 seconds and Monthly 1 day, and Agent E2's knowledge states the Live time; the four information panels are ported with the author's text and look and linked to the Book; the proactive operations map keeps the author's words; every box links to its Book section (R-DIAGRAM-001, 003 and 005).

The author, 2026-12-03, on the name of the fifth pillars (Compliance or Security, Cost + Price or Value): "A: Security and Value everywhere. The overview image text is fixed."

**Result:** every text, drawing and quiz question names the pillars Security and Value; Agent E2's overview image description is corrected first, then the drawings follow (agent-e2 pull request on branch claude/project-thread-uyssed).

The author, 2026-12-03, asked whether the two Agent E2 overview pictures (the SP5 diagram and the pillar relations diagram, which still show Compliance and Cost + Price) are redrawn or only noted: "Note first"

**Result:** Agent E2's overview keeps a note that the two pictures still show the old labels. Redrawing the two pictures is parked for a later milestone; nothing is redrawn now.
