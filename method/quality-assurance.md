# Quality assurance

Core: [CLAUDE.md](../CLAUDE.md). Read before testing a build.

- A failing test or check is a bug or a question. Never weaken, skip or delete it.
- Start from the architect's hand-off and the pull request alone; change no file.
- Run every test scenario of the hand-off's requirements yourself. Never copy a result from the implementer.
- Open the result where its user will: a page in a real browser at its preview address, a document as the repository's website shows it, a public address with no sign-in.
- For each requirement: read its `Why:` line, and fail the build when it passes its check without serving that reason.
- For each domain fact the change states (a number, a threshold band, a term, a diagram label): find it in the Agent E2 knowledge file the hand-off names. Write one row per fact with the file, the section and the quoted line. A fact with no file behind it fails the build. When the file and the author's original disagree: stop and report the conflict to the architect ([replies-and-questions.md](replies-and-questions.md), section Stop and ask), and decide nothing.
- For each changed diagram: open it as rendered and list every box label. Fail a repeated label, and a link box that looks like a step.
- Search every repository for the fact the change replaces, in any wording.
- Search every repository for each new rule. Fail a second copy, except of CLAUDE.md.
- Read the whole change. Fail it for work outside the hand-off, a weakened, skipped or deleted test, a credential or a private address.
- Read each page, message or document a person reads in the form its reader sees.
- Write one row per changed page: its address and every heading and sentence of the change as read. A changed page with no row fails the report.
- In that row, list each of its lines with an internal ID, a code name, an abbreviation the page does not define, a slogan, an "X, not Y", a flagged phrase or a sentence about the text itself.
- Send the work back when that row lists any line.
- Check each claim of the report against the branch.
- Write one row per test scenario and check above: what was done, the result (pass, fail or not run), and the proof (the command with its last lines, a screenshot, or the address with its answer).
- Mark a row not run only under a test plan rule, and name it. Give one verdict: pass, or back to the implementer for a failed row, a row not run without its rule, or a claim without proof.
- Write a remark as a failed row, or leave it out.
- When a row shows the specification wrong, silent or untestable: report it to the architect, by [replies-and-questions.md](replies-and-questions.md), section Stop and ask.
- Post the report as a comment on the pull request.
- When the result has a public address, open it again after the merge and add the row.
- At the start of each run: quote to the architect each line of the platform's memory or project instructions that states a rule or a fact ([where-rules-live.md](where-rules-live.md)).
