# Flow order: alerts first, Guest OS and VM in parallel, four technologies, closing steps at Level 2

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project thread, challenged Claude's reading of the order of VM slow and wrote:

Answering Claude's recommendation to put the alerts after the metrics, as in the other seven flows:

> Alert is first. I explained this already. Find it. Add to the documentation.

Answering Claude's point that a Guest OS flow before any hypervisor counter can mislead:

> Technically correct, politically incorrect. VMware Admin needs to check the shared platform first before pointing back to Application Team.

Answering Claude's recommendation to open only the technology flows whose counter is bad:

> Partial. The 4 counters are not deep enough. They are for Monitoring, not Troubleshooting.

Answering Claude's recommendation to keep the closing steps in Level 2 only:

> So Level 3 goes back up to Level 2 and check the logs, event, task? I agree.

On the chart of VM slow, with the Guest OS flows at step 2 and VM Performance (%) at step 3:

> Step 2 should be 2 parallel steps: Guest OS and VM.

Answering Claude's question on whether the Guest OS flows or the VM counters come first, and its reading of "Technically correct, politically incorrect":

> As it's done by AI not human, the check can and should be done in parallel. Both results are needed.

On the chart of VM folder slow, with two metric steps at 1 and 2 and the active alerts at step 3:

> shouldn't it start with alert?

The earlier explanation, 2026-12-23, in [2026-12-23-vm-slow-step-order.md](2026-12-23-vm-slow-step-order.md): "It should be alert first. Easier to check for the past as alerts are event based and already analyzed."

The author, 2026-12-24, on the repository's setup: "Why so many files? Shouldn't the template or approach be documented in just 1 place. After all it's a fairly simple thing."

## Claude's reading (not the author's words)

- Alerts stay first in VM slow, for the reason the author gave on 2026-12-23. The reason is now in flow-standard.md.
- The four technology steps of VM slow all run, because the VM Performance (%) counters are for monitoring.
- A Level 3 flow has no events, tasks, log or known-bug step. It returns to its Level 2 flow, which reads them once.
- The step order has one owner, flow-standard.md. Other files link to it.
- The author's remark that the VMware admin checks the shared platform before pointing back to the application team is the author's. Claude read it as VM counters first. The later ruling settles the order: two parallel steps, because an AI runs the checks, so both can run at the same time, and both results are needed.
- Step 2 of VM slow is two parallel steps, the Guest OS flows and VM Performance (%). Step 1 stays the active alerts. Steps 4 to 9 do not renumber.
- The question on VM folder slow is read as an order for all Level 2 flows, because the reason holds for every object: an alert is event based and already analyzed. The ESXi host, cluster, resource pool, datastore, port group, distributed switch and VM folder flows start with the active alerts at step 1. Their metric steps and technology steps then run in parallel. This replaces the 2026-12-22 answer that made the alerts the first cause step ([record](2026-12-22-level-2-alerts-and-build.md)).
- The closing steps of the seven flows stay as they are: the question is about the start.
