# Document the Level 2 flow standard in Agent E2 and Isvara.io

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The request

The author, 2026-12-22, in the project thread: "Document this standard or approach. Add to Agent E2 and Isvara.io."

"This standard" is the order of the steps of a Level 2 flow ([step order](2026-12-22-level-2-step-order.md), [events, logs, tasks and alerts](2026-12-22-level-2-events-logs-tasks.md), [alerts and build](2026-12-22-level-2-alerts-and-build.md)).

**Result:**
- Agent E2: R-E2-061 in [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) and the page [flow-standard.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md).
- Isvara.io: Claude's reading is a chapter of the Build Your AI tutorial, after the chapter on the forms of knowledge. That makes the tutorial eleven chapters in place of ten.
- Not in force until the pull request that holds it has merged.

## The eleventh chapter

Claude asked the author, 2026-12-22: "Waiting on you: say whether Build Your AI gets an eleventh chapter after step 5. That changes your ten-chapter list of 2026-12-21. If yes, I write the isvara requirement and the chapter files. If no, tell me which chapter should hold it."

The author, 2026-12-22, answered: "yes"

**Result:**
- The tutorial has eleven chapters. The new chapter 6, the order of checks in a flow, follows chapter 5, one form for each kind of judgment. The old chapters 6 to 10 are now 7 to 11 ([tutorial-build-your-ai](../../tutorial-build-your-ai)).
- The chapter has no level number in its words (the author's reader rules, [Level 0 in the Book](2026-12-22-level-0-in-the-book.md)).
- Written into R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md) and R-SITE-026 where it names the number of steps. Not in force until built, checked by QA and merged.

## The chapter is generic

Claude wrote, 2026-12-22, that the chapter did not yet name the object-type and technology flows as such, and offered to add them.

The author, 2026-12-22, answered: "you got it wrong. This is a generic methodology. Nothing to do with VMware."

**Result:**
- The chapter and its picture use no VMware word. The example is a slow car, with a step called engine that opens the flow for the engine.
- Written into R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md). Not in force until built, checked by QA and merged.
