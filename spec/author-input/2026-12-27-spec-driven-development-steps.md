# Spec-driven Development in fewer steps, with more pictures

The author read `/how-its-built` on isvara.io and sent one screenshot of it: the page "start here", with the twenty chapters in the sidebar, nine steps in the text and the section Chapters.

The author, 2026-12-27, wrote: "Understand the purpose of https://isvara.io/how-its-built. It's also about educating the readers. It also targets infrastructure engineers, but is applicable to anyone keen to learn specification-driven development.

Review the content of https://isvara.io/how-its-built. It has 20-steps. Humans normally prefer less than 7.

Do you think it makes sense to enhance the visual so it's easier to digest the content?

If yes, go ahead."

**What Claude found:**

- The sidebar held 23 entries of equal weight. The front page numbered its cards 1 to 7 twice, "start here" had nine steps and the chapter on the method nine others. None of these numbers matched a chapter's number.
- The text is 38,000 words. No short path led through it.
- The colours of the chapter pictures changed their meaning from picture to picture.

**Result:**

- Six steps carry the tutorial: Set up the agent, Say what you need, Write the specification, Build one slice, Test before the merge, Correct and repeat. Claude chose them. Each has one short page with two pictures.
- The twenty chapters stay as the detail under the steps. They have lost their numbers, in their titles and in their addresses. No old address is kept, as the author ruled for Build Your AI on 2026-12-26: "Backward compatibility not needed."
- One colour has one meaning in every picture of the tutorial, as in Build Your AI: blue is you, orange is the AI agent, green is a written file.
- Written into R-WS-052 in [workspace.md](../requirements/workspace.md), and into R-CONTENT-035 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md).
