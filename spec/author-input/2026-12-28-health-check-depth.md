# Health check depth: deep for performance, shallow for capacity

The author's input from 2026-12-28, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-28, in the project thread:

"Update in The SP5 Framework: another difference between performance management and capacity management is the health check. In perf, the health check is deep, while in capa the health check is shallow. Use the explanation I provided in the last day or so (not sure where)"

The explanation the author means, found in earlier records:

- 2026-12-25 ([record](2026-12-25-health-check-and-troubleshooting.md)): "Health check is about prevention. You do not have a problem. You are checking every single settings, metricc, events to prevent a problem."
- 2026-12-27 ([record](2026-12-27-capacity-after-a-host-failure.md)): "Capacity focuses on the future health, not the present health. So long there is ample capacity, it passes the health check test. It does not go beyond that."
- 2026-12-27 ([record](2026-12-27-daily-check-reads-basic-counters.md)): "Daily check read basic counters such as Capacity Remaining (%)."

**Result:**
- The SP5 Framework file performance-vs-capacity in Agent E2 gains a section Health check depth: deep for performance, shallow for capacity, with the author's explanation above and the weekly What If process as the deeper capacity work.
- No new requirement: it states what the records above already ruled.
- Not in force until the pull request merges.
