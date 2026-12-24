# Conversions

Core: [CLAUDE.md](../CLAUDE.md). Read before porting a drawing, page or document.

- A finished drawing, page or document the author supplies is the reference. Keep its layout, order, grouping, colours, labels, arrows and panels.
- A page already in HTML is ported as HTML. A bitmap is redrawn as SVG with each element at the original's position. No new design replaces the original.
- The only differences are facts that a requirement names as corrected, each with its reason. A port that looks cruder or less tidy than the original fails QA (author's record: [round 8](../spec/author-input/interview-round-8.md)).
- Before the build, the architect writes the original's address and elements into the requirement. QA fails any element that moved, vanished or was invented.
- A diagram the author sketches (a draw.io file or screenshot) is correct in meaning: copy its words, groups, order and arrows; never merge two, add or drop an element; ask on a conflict. Its look is Claude's design, to a professional standard ([record](../spec/author-input/2026-12-23-a-given-diagram-is-correct.md)). A site check compares words and arrows.

- Which format a diagram takes, and why: [diagram formats](../spec/design/diagram-formats.md).
