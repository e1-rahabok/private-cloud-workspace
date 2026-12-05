# QA report: isvara PR 98, cadence map port

Verdict: **back to the implementer**. Two specification rulings wait for the architect.

Build tested: commit 0e23615, preview `isvara-next-git-claude-project-thread-rugrd7-agent-isv.vercel.app/infographics/cadence`.
Original: `docs/cadence-map/index.html` in e1-rahabok/private-cloud-explained (cloned, opened from disk).
Method: Playwright Chromium at 1,300 and 375 px. Screenshots in `/mnt/project-files/reports/cadence-qa-pr98/`.
Read first: Agent E2 [`ai-knowledge/glossary.md`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/glossary.md) (279 lines) and [`ai-knowledge/sp5-framework/concepts/proactive-operations.md`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/proactive-operations.md) (read lines 1 to 120, which hold lines 48 to 61 on review times).

## Rows

| # | What was done | Result | Proof |
|---|---|---|---|
| 1 | T-DIAGRAM-005a, own check: 32 elements (heading, timeline, 4 cadences, 4 rows, cells, 7 team bars on the Dashboard band plus 3 others, bracket) measured in the original and in the preview, as a share of each canvas | pass | Largest deviation 0.0 percentage points, none over the 3-point limit. Element lists equal in order and kind (32 and 32). |
| 2 | T-DIAGRAM-005b: original and port side by side at 1,300 px | pass for the drawing | `original-1300.png`, `port-1300.png`. Layout, colours of the four cadence cards, row labels, team bar gradients, dashed alert arrows, bracket and timeline dots match. |
| 3 | T-DIAGRAM-005b at 375 px | pass | `port-375.png`. Page width 375, no sideways scroll, smallest text 11 px. Cadences stack, each with its teams and its Book icon. The original at 375 px scrolls sideways (page width 1,280); the stacking is the allowed difference. |
| 4 | T-DIAGRAM-005c: 4 cadence cards, 4 rows, 7 team names on 10 bars, 2 alert arrows, 4 panels, a link on every box | pass | 18 of 18 boxes hold a Book link with icon. 13 distinct Book addresses requested from the preview: all answer 200 and all anchors exist (0 bad). |
| 5 | Popups: the 15 popup texts and the 4 panel texts, original against port | pass | 15 of 15 equal word for word. Panels equal; the port adds only "Read more in the Book: ..." and the text of the alert flow drawn as SVG. Tap, hover and Enter on a focused bar show the popup; focus ring is visible. |
| 6 | Alert panel drawing (original is two bitmaps, port is SVG) | **fail** | `original-alert-panel.png`, `port-alert-panel.png`. (a) The legend line "Review it tomorrow (could be a false positive)" is cut off at "false posit". (b) The decision diamonds changed from white with a grey outline to grey fill with grey text, so "Urgent?" and "ACK. When do I act on it?" read faintly. (c) Arrowheads are about twice the size of the original's. Workspace CLAUDE-PROJECT.md, section Conversions: a port that looks cruder than the original fails. |
| 7 | Review times, with Agent E2 | pass | Port cards read 5 seconds, 5 minutes, 1 hour, 1 day. Agent E2 `proactive-operations.md` line 48 (live screen about 5 seconds), line 49 (daily about 5 minutes), line 50 (weekly about 1 hour), line 51 (monthly about 1 day); also line 61 (live review time about 5 seconds). Matches E1's ruling (Live 5 seconds, Monthly 1 day). |
| 8 | Corrections listed on the page | pass with a remark | Page lists Monthly 0.5 day to 1 day, "5 sec" and "5 min" written in full, book icons, the Source link, the SVG alert panel, the stacking, and the left-out gallery. Each has a reason. |
| 9 | T-DIAGRAM-003a read literally on the page's text | **conflict, held** | Page text holds "10 minutes" once (NOC panel: "Think 1 minute, not 10 minutes"), "2 hours" once (alert panel: "Attend within 1-2 hours"), "0.5 day" once (the page's own correction note). The implementer scoped the test to the cards and the list lines, which changes the test. See ruling A. |
| 10 | T-DIAGRAM-003d, `npm run check:diagram-facts` run by QA on the branch | pass | Last line: "the times live 5 seconds, daily 5 minutes, weekly 1 hour, monthly 1 day and the pillars Availability, Performance, Security, Capacity, Value equal Agent E2's export; planted wrong values fail", exit 0. |
| 11 | Implementer's `test-diagrams.mjs` run by QA against the preview | pass | `BASE_URL=<preview> node tests/test-diagrams.mjs` printed "the pages of ... read as the scenarios say", exit 0. |
| 12 | Page writing: lines a reader sees that hold an unexplained code name, a slogan or a generated phrase | **fail** | (a) "Agent E2" appears on the page's difference list without an explanation. (b) Each line of "The text of every box" repeats its label ("Live 5 seconds. Live, review time 5 seconds.") and ends with a bare section name run on after a full stop ("...Level 1 Team", "...Alert"). (c) "IT Leaders. Starts at the Monthly cadence (on the Reports row, at the Weekly cadence)" contradicts itself. (d) The two headings "What differs from the author's original" and "The text of every box" are about 56 px, much larger than the page title (32 px). |
| 13 | Search for the replaced fact across repositories | pass | Part 2 of the Book holds other figures (ruling B). No other drawing or page of this repository states Monthly 0.5 day. |
| 14 | Whole change read | pass with a remark | 19 files, 1,828 added. No credential, no private address, no deleted test. One test narrowed (row 9). Console: a 404 for a Vercel preview script `/4736bd3f65d96357/script.js`, from the preview host, not from the change. |
| 15 | Draft rule | pass | Page shows "Draft", `noindex, follow`. |
| 16 | Pull request description | pass | Two attribution lines, Roadmap line, session link, footer present. Checks: `roadmap-ledger` shows one earlier failure and a later success; job `checks` was still in progress when QA read it. |

## Send back for

- Row 6: the clipped legend line, the diamond colours, the arrowhead size.
- Row 12: the four writing defects.
- Row 9: restore the literal text check only after the architect rules.

## Issues for the architect

A. T-DIAGRAM-003a, read literally, fails on the author's own panel text and on the page's correction note. The "10 minutes" in the NOC panel is a refresh interval, the "1-2 hours" is how fast to attend a red alert. Neither is a review time. Recommendation: scope the check to the four cards and the list lines of the four cadences, say so in the scenario, and keep the author's panel text equal to the original (row 5 proves it). The Monthly correction "0.5 day" quoted in the page's difference list is a second hit: reword the note or exempt it.

B. Book Part 2 (`part-2.md` line 49, table "Live NOC Screens") says: "Time spent to analyze: 10 seconds, Screentime: 10 minutes" for the live screen. E1 ruled Live 5 seconds, and Agent E2 says 5 seconds. The Book text is the author's and unchanged (CONSTRAINT-11). The door and the Book now disagree. A ruling is needed: list for the author's Book edit, or note it on the page.
