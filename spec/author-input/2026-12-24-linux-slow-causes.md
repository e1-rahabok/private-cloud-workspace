# Linux slow: huge pages, network interrupts, audit rules and the clock

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author sent a list from another AI model of what can slow a Guest OS, with the words "Below is what Gemini found. Review it. I'm skeptical so check each against deep research." Claude checked each claim. The author then quoted parts of Claude's report and answered each. The answers on Linux, with the quoted lines:

> Linux huge page compaction stalls an application. Real, per kernel.org. Gemini's three links are weaker. Agent E2 covers it only in part.

"add to Linux slow"

> Linux network interrupt work (ksoftirqd) and io_uring. The first is real, from Red Hat excerpts. I found nothing for io_uring. Agent E2 reads system time and interrupts, but does not name this one.

"Add to Linux slowness"

> Recommended changes to Agent E2, in order

"I agree"

The recommended changes that the last answer agrees to, as Claude wrote them, for Linux and the clock (1 and 3 are for Windows):

> 2\. Linux memory: read memory pressure before the flow stops. Today it stops when there is no swapping, so it misses compaction stalls.
>
> 4\. Linux CPU: when system time is high, check audit rules and network interrupt time.
>
> 5\. Add one clock check: the clock source in Linux, and "TSC disabled as reference timer" in the ESXi log. Broadcom says clock reads in a VM can then be about 100 times slower.

The answers on Windows in the same message (file filter drivers, the disk step, driver work and the large cache flush) are recorded with the change to Windows slow, in a file of their own.

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-075 to R-E2-078.
- Linux slow gets four new steps, one for each cause: huge page compaction after memory, network interrupt work after the receive drops, then audit rules, then the clock source. The verdict stays last.
- Recommendation 4 said Linux CPU. The two checks stand in Linux slow instead of the Guest OS CPU flow. That flow opens only when the run queue is above the vCPU count, and one vCPU full of interrupt work does not raise the queue that far.
- The clock check splits in two. The clock source of Linux is a check of the Guest OS. The ESXi log is a check of the host, so it goes to the log step of ESXi slow. A step belongs to the object that its flow troubleshoots.
- The Broadcom article on the ESXi clock was read only as a search summary, and the summary names ESXi 5.5 to 6.7. Agent E2 marks this as still to check.
- io_uring stays out, because no source links it to this slowness.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
