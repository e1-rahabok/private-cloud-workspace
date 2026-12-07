# Interview, round 10

The author's input from 2026-12-07, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The layout of a page of the Book

The author, 2026-12-07, sent a screenshot of `/read/part-1/performance-management` with red rectangles (one over the lines above the title, one in the empty space right of "On this page") and wrote: "Shift the "on this page" to the right, as there is empty space. See red rectangle. Remove the meta tags entirely. See red rectangle. Widen the table of content so it does not wrap to 2 lines. There is space on the left as the whole website does not fully occupies the whole laptop screen. Reduce the size of the page heading. It's way too big relative to children headings"

**Result:**
- The right column ("On this page", Ask about this chapter) moves to the right edge of the page frame; the frame is wider.
- The lines above the title are removed: the trail (The Book / the Part / the chapter), "Report a mistake or send a LinkedIn message", the line of courses that use the page, the line of diagrams, and "Last changed". Claude read the rectangle literally, so all five go.
- What this takes away, and where it is still reachable: a correction goes through "Write to us" in the footer (`/team#write-to-us`), without the page's address filled in; the dates stay in the page index and on `/whats-new`; courses are reached from `/learn`; a diagram is reached from its own address and `/learn`. The lesson of a course that the Book does not cover keeps "Know this area? Write to us". The lesson and "Next lesson" line, which shows only when the reader came from a course, stays.
- The left list ("The Guide") is 420 to 440 px wide from 1024 px up, so that no title of the Book or of a technical note wraps ("2.1 · A Day in the Life of a Cloud Admin" first of all).
- The page title is 33 px (before: 38 to 60 px). Claude's call: 1.5 times the 22 px third-level headings that most pages use directly under it; the second-level headings are 26 px and the fourth-level 19 px, so the title is between 1.2 and 1.8 times the heading under it on every page of the Book.
- Gaps the ruling leaves: the five drawings other than the SP5 drawing are reachable by their own address only, because the Book pages no longer link them and a link from `/learn` would put their text under the page-writing check, which it fails today (38 problems); and a page that has not changed shows no date anywhere. Claude records both as gaps for M4.5 and the roadmap, without a build.
- Changes: isvara's content.md (R-CONTENT-006, R-CONTENT-008), write-to-us.md (R-WRITE-003), journeys.md (R-JOURNEY-004, R-JOURNEY-006), diagrams.md (R-DIAGRAM-004), site.md, pages/read-page.md, visitor-experience.md and the article wireframe; this workspace's ROADMAP.md, isvara-plan.md, isvara-before-and-after.md and DESIGN-11.
- Not in force until the pull requests merge.
