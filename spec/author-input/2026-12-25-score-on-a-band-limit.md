# A score on a band limit is in the worse band

The author's input from 2026-12-25, word for word. IDs are explained in the [glossary](../glossary.md).

## Question and answer

Claude's text in the project thread, from a read-only check: Agent E2's `score_band` uses `>=`, so a score of exactly 75 is green. `part_score` in Agent E2 and `kpi_score` in the adapter put a value on a limit in the worse band, so 75 is yellow for Performance. The adapter's `band()` for the colour of a KPI value used the better band.

The author, 2026-12-25, in the project thread: "This sounds like a bug. Fix it"

## Result

- Claude's reading: the rule of `part_score` and `kpi_score` stands for every band of a score. A value on a limit is in the worse band: Performance 75 yellow, 50 orange, 25 red; Cluster Risk and Cluster Consumption (higher is worse) 25 yellow, 50 orange, 75 red.
- Changed in Agent E2: `score_band` and its caller for a score where higher is worse, the scoring section of the performance KPI design, and tests on 25, 50 and 75 for the three KPIs.
- Changed in the adapter: `band()` of the periodic cluster check, its test, the line of R-ADP-010 that names the test, and the rule table in its documentation. The closure levels (20 and 40, 60 and 80) are inside the bands and do not change.
- Not changed: `score_time` counts the points strictly below or above a limit, as its words say ("below 75%").
