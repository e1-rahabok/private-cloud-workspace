# Settled answers of the author

Every answer the author gave on 2026-11-28 to 2026-12-01, and the file that holds its outcome. A session reads this file and the files it names before it asks the author anything. The author's own words are in [the interview rounds](../author-input).

## Rule of asking

- A session asks the author only for input that no file below, no requirement and no question with an answer already holds.
- Before it asks, the session searches the brief, the requirements, the glossary, this file and the interview rounds, and quotes what they say.
- When a file answers it: the session acts on it and does not ask again.
- A step that the runbook of the book store marks "session" is done by the session, with no request to the author.
- A question to the author names what the thing is, why it is asked and which file was searched (the author, 2026-12-01: "In future, you simply get it from the spec.").

## Answers and where each is kept

- **Merging**
  - Answer: The architect merges its own pull requests after QA's pass and green checks; the author is never asked to merge or to look at a branch
  - Kept in: [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Several repositories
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
  - Answer: Given on 2026-12-01; kept as the variable `ALERT_EMAIL` of the checking service and in no repository file
  - Kept in: R-WS-028
- **Budgets and token expiry dates**
  - Answer: The author, 2026-12-01, on budgets and token expiry dates: "Don't worry about it. Go get your job done." The session sets the values from the defaults of the requirements. A paid step of US$10 or more still waits for the author's go (CONSTRAINT-1)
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
  - What: Run the conversion script of the fork on the store's Word files; check the page count and the cover (R-DEPLOY-005)
- **Archives and Office zip**
  - Who: Session
  - What: Build with `build-pack.mjs` and the Office zip script, then write at their names
- **Figures**
  - Who: Session
  - What: Run the upload script with `--figures-only --skip-existing` to `next/book-media/`; never overwrite a figure key
- **Store write**
  - Who: Session
  - What: Through the Vercel connector and API; when a script needs the token, it is one environment variable of that process, unset after the run
- **Check**
  - Who: Session
  - What: T-DEPLOY-005a compares the old keys before and after
- **Token on `isvara-next`**
  - Who: Session
  - What: Remove `BLOB_READ_WRITE_TOKEN` there after the figure upload
- **Switch-over**
  - Who: Author
  - What: Approves it after the side-by-side review (CONSTRAINT-10); only the author can

The author's go for an upload is the order of 2026-12-01 to build the milestones; a session does not ask again for each upload of the same edition. A new edition, or a file the author changes, needs a new word in the project chat.
