# Settled answers of the author

Every answer the author gave on 2026-11-28 to 2026-12-01, and the file that holds its outcome. A session reads this file and the files it names before it asks the author anything. The author's own words are in [the interview rounds](../author-input).

## Rule of asking

- A session asks the author only for input that no file below, no requirement and no question with an answer already holds.
- Before it asks, the session searches the brief, the requirements, the glossary, this file and the interview rounds, and quotes what they say.
- When a file answers it: the session acts on it and does not ask again.
- A step that the runbook of the book store marks "session" is done by the session, with no request to the author.
- A question to the author names what the thing is, why it is asked and which file was searched (the author, 2026-12-01: "In future, you simply get it from the spec.").

## Answers and where each is kept

- **GitHub plan**
  - Answer: The author will not pay GitHub; every repository is public so that Actions stay free (the author, 2026-12-01)
  - Kept in: [public-readiness.md](public-readiness.md)
- **Visibility of the repositories**
  - Answer: All five repositories are public, by the author's decision (the author, 2026-12-01: "public")
  - Kept in: R-WS-025 in [workspace.md](../requirements/workspace.md), [public-readiness.md](public-readiness.md)
- **The live store's token**
  - Answer: The token pasted once into the project chat stays; it is not rotated (the author, 2026-12-02: "You know this entire repo is just a demo. Keep the vercel token.")
  - Kept in: [secrets-register.md](secrets-register.md), `BLOB_READ_WRITE_TOKEN`
- **Merging**
  - Answer: The architect merges its own pull requests after QA's pass and green checks; the author is never asked to merge or to look at a branch
  - Kept in: [git-and-merging.md](../../method/git-and-merging.md), section Several repositories
- **Word, Excel and PDF files**
  - Answer: The author uploaded the Word files, the two workbooks and the five PDF files to the store; a session needs no new upload from the author
  - Kept in: The runbook below, [DEPENDENCY-10](../brief.md)
- **PDF files**
  - Answer: A session converts the PDF files from the Word copy already in the store, through the Vercel connector and API; the author supplies none
  - Kept in: R-DEPLOY-005 in isvara's deployment.md
- **Which copy**
  - Answer: The store's copy only, and the newer Part 1 file
  - Kept in: R-DEPLOY-005
- **Replace**
  - Answer: Replace the old files at their names, with no backup
  - Kept in: R-DEPLOY-005
- **Figures**
  - Answer: The figures come from Agent E2's converted books and from the Word files; no other image source
  - Kept in: R-DEPLOY-005
- **Store access**
  - Answer: A session may write the store through the Vercel connector and API; a token lives in the memory of one process, never printed, logged or committed
  - Kept in: R-DEPLOY-005, T-DEPLOY-005l
- **Hosting of the public Agent E2**
  - Answer: Vercel's container runtime in the team Agent ISV; no new host
  - Kept in: DESIGN-16 in the [system design](system.md)
- **Alert address**
  - Answer: Given on 2026-12-01; kept in no repository file. The alert goes by GitHub's own email for the issue that the checking workflow opens, to the author's GitHub address, so no variable holds the address (R-WS-028).
  - Kept in: R-WS-028
- **Budgets and token expiry dates**
  - Answer: The author, 2026-12-01, on budgets and token expiry dates: "Don't worry about it. Go get your job done." The session sets the values from the defaults of the requirements; the key budget and alerts (R-WS-029) wait until after release 1.0 (the author, 2026-12-02). A paid step of US$10 or more still waits for the author's go (CONSTRAINT-1)
  - Kept in: R-WS-029, R-WS-030
- **Per-host network columns**
  - Answer: Deferred as low priority
  - Kept in: Q-WS-140 in [OPEN-QUESTIONS.md](../../OPEN-QUESTIONS.md)
- **Licences**
  - Answer: Closed; no licence file is added
  - Kept in: Q-WS-147, R-WS-032
- **Order of work**
  - Answer: M3.6, M4, M4.5, M5, M6, M8 and M9 are built beside the open milestone, on the parallel site only
  - Kept in: [ROADMAP.md](../../ROADMAP.md), section Rules of the milestones
- **Reviews**
  - Answer: One final batch on the whole parallel site, beside the live site; no build waits for a review
  - Kept in: R-CONTENT-018 in isvara's content.md
- **Live site**
  - Answer: Never replaced before the author's approval of the switch-over; the live Blob store and domain stay
  - Kept in: CONSTRAINT-10 in the [brief](../brief.md)
- **Screenshot origins**
  - Answer: The author's labs; the question is closed
  - Kept in: [interview round 7](../author-input/interview-round-7.md)
- **Resolving finished threads**
  - Answer: The project chat resolves a finished thread by itself, with no announcement and no housekeeping post
  - Kept in: [project-chat-and-threads.md](../../method/project-chat-and-threads.md), and [interview round 8](../author-input/interview-round-8.md)

## Runbook of the book store

Who does each step of getting a new edition's files into the one live Blob store. The rules are R-DEPLOY-005 and R-DEPLOY-003 in isvara's deployment.md.

- **Master Word and Excel files**
  - Who: Author
  - What: Already uploaded to `downloads/` on 2026-12-01; nothing to repeat
- **Newer file for a part**
  - Who: Author
  - What: Only when the author changes a file again: copy it to the store, then say so in the project chat
- **PDF files from the Word files**
  - Who: Session
  - What: Run the conversion script of the repository on the store's Word files; check the page count and the cover (R-DEPLOY-005)
- **Archives and Office zip**
  - Who: Session
  - What: Build with `build-pack.mjs`, then write at their names. The Office zip script comes after release 1.0
- **Figures**
  - Who: Session
  - What: Run the upload script with `--figures-only --skip-existing` to `next/book-media/`; never overwrite a figure key
- **Store write**
  - Who: Session
  - What: In the cloud, with no laptop and no token typed by the author: the session creates a temporary deployment of `isvara-next` through the Vercel connector, whose build step runs the upload script with the project's own `BLOB_READ_WRITE_TOKEN`; the source files come from GitHub and the store; the session cancels the deployment if it still runs and leaves it no alias after the run (cloud run, below)
- **Check**
  - Who: Session
  - What: T-DEPLOY-005a compares the old keys before and after
- **Token on `isvara-next`**
  - Who: Session
  - What: Leave `BLOB_READ_WRITE_TOKEN` there: the author kept it on 2026-12-02 (see the secrets register, accepted risk)
- **Switch-over**
  - Who: Author
  - What: Approves it after the side-by-side review (CONSTRAINT-10); only the author can

The author's go for an upload is the order of 2026-12-01 to build the milestones; a session does not ask again for each upload of the same edition. A new edition, or a file the author changes, needs a new word in the project chat.

## Cloud run of a store write

The author's words of 2026-12-01: the laptop and the token step "was a complete waste of my time"; a store write runs in the cloud, with the permission in writing here.

- A Vercel variable marked Sensitive is read by the build of a deployment and never by a session, so the token stays in Vercel and no session or file holds it (R-WS-011).
- The session creates a deployment of `isvara-next` that is not production and not aliased, with the upload script run by its build step, then reads the build log and cancels the deployment if it still runs.
- The build log never prints the token or a figure's content; the script prints keys and sizes only (T-DEPLOY-005l).
- The first run is a dry run that lists the keys it would write and writes none; the second run writes. The written keys are the ones R-DEPLOY-005 allows.
- Permission the session needs: the Vercel connector's tool `create_deployment` allowed, and the tool `cancel_deployment`. The connector lists no tool that deletes a deployment, so the session cancels a running one and leaves no alias; Vercel's own retention removes the rest (not yet proven, see below).
- The live store is linked to `isvara-next` for the run: a link, which gives the project its own `BLOB_READ_WRITE_TOKEN`. The author's link of 2026-12-01 is that link, and the author kept it on 2026-12-02 (secrets register, accepted risk): no session removes it.

Not yet proven; the first dry run settles each, and a session that finds one false stops and reports it to the architect:
- The connector can create a deployment of an existing project from a branch or a file set.
- The link stays after the last upload, by the author's decision of 2026-12-02. Should the author ever want it gone, it is removed in the Vercel dashboard (Storage, the store, Connect Project).
- A build step can reach the store and GitHub, and its time limit holds the figure upload; the script's `--skip-existing` lets a cut run resume.

Where the author grants the permission, once (written 2026-12-01 at the author's order; the author asked when he would be told):
- Step 1, verified in the platform's documentation: open https://claude.ai/customize/connectors, open the Vercel connector, sign in again if asked, and under its tool permissions set `create_deployment` and `cancel_deployment` to Allowed. An organization admin may cap a tool; then the setting is not offered, and the session reports it.
- Step 2, verified: the thread in which a session works runs in auto mode, and a tool call the auto check refuses shows a prompt inside that thread. The author answers Allow there; a word in the project chat does not reach the thread.
- Step 3, unverified: whether Step 2's Allow stays for later threads. Rules in a repository's [`.claude/settings.json`](../../.claude/settings.json) under `permissions.allow` are applied by cloud threads only in a project with one repository, and this project has five, so no such rule is written.
- Fallback when Step 3 is false: the author answers the prompt once in each thread that makes a store write; the session says so in its first line, with the tool name, and then waits.
- The session never asks the author to type a token, to use the laptop or to run a command.

## The two packet counters in the lab policy (Q-WS-85)

- Decided by Claude at the author's request, 2026-11-26: the adapter first reports state 3, not collected; Claude turns the two counters on in the lab policy only after the author approves, because it changes the lab. The question and its status are in [round 2](../author-input/interview-round-2.md#q-ws-85-the-two-packet-counters-in-the-lab-policy).
