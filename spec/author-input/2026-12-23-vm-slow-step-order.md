# Step order of VM slow

The author's input from 2026-12-23, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-23, in the project thread on `vm-slow.md` in agent-e2:

> Step 1: Guest OS Flows should be at the top as the issue should be checked from the top. Guest OS and VM are used interchangeably, as documented in Agent E2. This is a link to either Windows or Linux, as each has their own file.
>
> Step 2: Your template starts with "Alert". So that should be Step 2.
>
> Step 2: VM Performance (%). Note this is overall monitoring, so we must still check the next step. Take note the bad counters, and pay more attention on that flow.
>
> Step 3 checks 5 things in parallel:
>
> * A: CPU. This goes into VM CPU Slow file.
> * B: Memory
> * C: Storage
> * D: Network
> * E: Others. This stays in this file. Examples are Tools, Virtual Hardware
>
> Remove "Guest OS version". What are you checking anyway? If there is anything relevant, place inside Window or Linux flow.
>
> Your own template says Catch all should be the last step. Follow it.
>
> Your own template says the box "Stop" is not needed. Remove it.
>
> Thoughts?

The author, 2026-12-23, 4:52 PM Singapore time, on the same thread, answering Claude's note that the template puts metrics first, then alerts, then Guest OS:

> It should be alert first. Easier to check for the past as alerts are event based and already analyzed.

The author, 2026-12-23, 4:54 PM Singapore time, on the same thread, on where the catch-all steps belong:

> There are known and unknown. Known log entries, events, tasks means the remediation action must be supplied so the Agent E2 knows what to do.
> Unknown means Agent E2 presents back some results to VMware Admin to manually interpret.
>
> Make sense?

The author, 2026-12-23, 5:11 PM Singapore time, on the same thread, on the chart Claude showed (the four boxes of the Level 3 flows marked with a red cross):

> The boxes marked with red X are not needed. The actual step itself is clickable. That's what you've built in the past, so why regression?

The author, 2026-12-23, 5:12 PM Singapore time, on the closing steps:

> Step 11: known bugs.
> Step 12: known vCenter events & tasks
> Step 13: known logs
> Step 14: unknown bugs, vCenter events, vCenter tasks, logs.

## Claude's reading (not the author's words)

- The numbers in the input repeat (two "Step 2"). Read as: 1 Active alerts, 2 Guest OS flows, 3 VM Performance (%), then the five parallel checks. The later ruling puts the alerts first, ahead of the Guest OS flows.
- "Others" holds three checks in this file: VMware Tools, Virtual hardware version, and the events and tasks of known impact.
- The Guest OS version step is removed from VM slow.
- Known first, unknown last. VM slow closes with known bugs, known vCenter events and tasks, known logs, then one step for the unknown, which the flow presents to the VMware admin to interpret.
- The author's numbers 11 to 14 assume the chart that still had the known-events check at step 10. With it moved to step 12, the steps run 10 to 13 with no gap. Same order.
- The known logs step reads the log entries that the known-bug articles name. No list of known log entries is written yet.
- The step of a technology is clickable and opens the Level 3 flow. The four separate boxes are removed. The Windows and Linux boxes stay, because one step cannot open two files.
- The Stop box is removed from VM slow. The other seven flows still have one.
