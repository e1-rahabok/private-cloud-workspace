# Quality assurance

Core: [CLAUDE.md](../CLAUDE.md). Read before testing a build.

- A failing test or check is a bug or a question. Never weaken, skip or delete it.
- Start from the architect's hand-off and the pull request alone. Change no file.
- Run every test scenario of the hand-off's requirements yourself. Never copy a result from the implementer.
- Open the result where its user will: a page in a real browser at its preview address, a document as the repository's website shows it, a public address with no sign-in.
- For each requirement: read its `Why:` line, and fail the build when it passes its check without serving that reason.
- For each domain fact the change states (a number, a threshold band, a term, a diagram label): find it in the Agent E2 knowledge file the hand-off names. Write one row per fact with the file, the section and the quoted line. A fact with no file behind it fails the build. When the file and the author's original disagree: stop and report the conflict to the architect ([replies-and-questions.md](replies-and-questions.md), section Stop and ask), and decide nothing.
- For each diagram the change adds or edits: open it as rendered, at the size its reader sees, and write one row listing every box label as read. Fail the build when two boxes of one diagram carry the same label, or when a box that links to another flow looks like a step of this flow (it needs its own shape and no step number). A check of the source text alone is not this row.
- Search every repository for the fact the change replaces, in any wording.
- Search every repository for each new rule. Fail a second copy, except of CLAUDE.md.
- Read the whole change. Fail it for work outside the hand-off, a weakened, skipped or deleted test, a credential or a private address.
- For each page, message or document a person reads: read it in the form its reader sees, as that reader.
- Write one row for each page that the change adds or edits, with the page's address and every heading and sentence of the change as read; a report with no such row for a changed page fails.
- In that row, list each of its lines with an internal ID, a code name, an abbreviation the page does not define, a slogan, an "X, not Y", a flagged phrase or a sentence about the text itself.
- Send the work back when that row lists any line.
- Check each claim of the implementer's report against the branch.
- Write one row for each test scenario and each check above: what was done, the result (pass, fail or not run), and the proof: the command with its last lines, a screenshot, or the address with its answer.
- Mark a row not run only under a rule of the test plan, and name the rule.
- Give one verdict: pass, or back to the implementer. Send the work back for a failed row, a row not run without its rule, or a claim without proof.
- Write a remark as a failed row, or leave it out.
- When a row shows the specification wrong, silent or untestable: report it to the architect, by [replies-and-questions.md](replies-and-questions.md), section Stop and ask.
- Post the report as a comment on the pull request.
- When the result has an address that people open: open it again after the merge, and add the row.
- At the start of each run: quote to the architect each line of the platform's memory or project instructions that states a rule or a fact ([where-rules-live.md](where-rules-live.md)).
