# A page waits for review on its pull request's preview address

The author's input from 2026-12-22, word for word. IDs are explained in the [glossary](../glossary.md).

## Question and answer

Claude's question in the project thread: "How should a page wait for your review while main is served as isvara.io? Vercel makes a preview address for every PR, and I recommend using that. Tell me if you want something else."

The author, 2026-12-22, in the project thread: "you decide. what is important is you actually show me the link so it can be reviewed. Without seeing the page I cannot review."

## Result

- Claude's decision, on the author's "you decide": a page that waits for the author's review waits on its pull request's Vercel preview address, and is not merged until the author says go.
- Every request for the author's review carries the working address of the page, one line for each page, with what to look at. Claude opens the address first and sees it answer without a sign-in.
- The rule is written in R-VCENTER-008 of isvara's [your-own-vcenter.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/your-own-vcenter.md) and in CONSTRAINT-10 of the [brief](../brief.md).
