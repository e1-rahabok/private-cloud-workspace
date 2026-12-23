# Conversions

Core: [CLAUDE.md](../CLAUDE.md). Read before porting or redrawing a drawing, a page or a document.

- When the author supplies a drawing, a page or a document to put on a site: the original is the reference. Keep its layout, order, grouping, colours, labels, arrows and panels.
- A page already in HTML is ported as HTML. A bitmap is redrawn as SVG with each element at the original's position. No new design replaces the original.
- The only differences are facts that a requirement names as corrected, each with its reason (author's record: [round 8](../spec/author-input/interview-round-8.md)).
- A port or redraw follows the original closely: one that looks cruder or less tidy than the original fails QA (author's record: [round 8](../spec/author-input/interview-round-8.md)).
- Before the build: the architect writes the original's address and its elements into the requirement. QA compares the built page with the original and fails any element that moved, vanished or was invented.
- An author's drawing is correct: copy it as drawn. Never merge two drawings; ask ([record](../spec/author-input/2026-12-23-a-given-diagram-is-correct.md)). A site check compares them.
