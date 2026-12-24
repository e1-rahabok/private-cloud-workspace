# Three more Windows causes, and a wrong sign corrected

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in a project thread, answered Claude's check of a guide on slow guest operating systems. Each quoted line is Claude's finding, and the line under it is the author's answer. The same message has answers on Linux, which are recorded with the Linux work.

> Windows file filter drivers (antivirus, backup) add delay. Real, per Microsoft. The OSR link has no delay figures. Agent E2 covers it, in the wrong place.

"Add to Windows slow. Fix the wrong place."

> Windows driver work (DPC) blocks threads. Real. Gemini's two links are unresolved home PC threads. Better: Microsoft's driver guideline and its counter limits. Agent E2 covers it in the CPU queue flow.

"Add as extra reference in Windows CPU slow."

> Windows standby and modified page flushes. Microsoft confirms slowdowns from large cache flushes on file servers. I found nothing for standby flushes.

"Add only the large cache flush."

> Step 5 of Windows is slow says a high Avg. Disk sec/Transfer with low VM disk latency can point to a filter driver or antivirus. That counter starts below the filter drivers, so it cannot see their delay. Microsoft gives the opposite sign: the application reports slow IO while the Windows disk counters look normal.

"Fix Agent E2"

> Recommended changes to Agent E2, in order [...] 1. Correct that step. Add `fltmc instances`, which lists the filter drivers. [...] 3. Add VBS to the Windows configuration review.

"I agree"

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-072 (disk step and file filter drivers), R-E2-073 (large cache flush) and R-E2-074 (driver work).
- "Windows CPU slow" is the flow Guest OS CPU queue is high, which Windows slow opens for its CPU step. No file has the name Windows CPU slow.
- Windows slow keeps steps 1 to 6 with their numbers. The new steps follow the network step, one for each cause: file filter drivers, the large cache flush, virtualization-based security ([record](2026-12-24-windows-vbs-in-windows-slow.md)). The verdict stays last. The measurements come first and the causes after them, as in the [standard of a Level 2 flow](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md).
- The third item of the list that the author agreed to adds virtualization-based security to the Windows configuration review. It is written in R-E2-070.
- The large cache flush applies to a file server that receives writes from remote clients. The flow says so, and says nothing on standby flushes, because no source was found.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
