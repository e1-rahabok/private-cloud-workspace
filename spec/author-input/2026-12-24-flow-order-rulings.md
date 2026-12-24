# Flow order: alerts first, platform first, four technologies, closing steps at Level 2

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project thread, challenged Claude's reading of the order of VM slow and wrote:

> Alert is first. I explained this already. Find it. Add to the documentation.

> Technically correct, politically incorrect. VMware Admin needs to check the shared platform first before pointing back to Application Team.

> Partial. The 4 counters are not deep enough. They are for Monitoring, not Troubleshooting.

> So Level 3 goes back up to Level 2 and check the logs, event, task? I agree.

The earlier explanation, 2026-12-23, in [2026-12-23-vm-slow-step-order.md](2026-12-23-vm-slow-step-order.md): "It should be alert first. Easier to check for the past as alerts are event based and already analyzed."

The author, 2026-12-24, on the repository's setup: "Why so many files. Shouldn't the template or approach be documented in just 1 place. After all it's a fairly simple thing."

## Claude's reading (not the author's words)

- Alerts stay first in VM slow, for the reason the author gave on 2026-12-23. The reason is now in flow-standard.md.
- The four technology steps of VM slow all run, because the VM Performance (%) counters are for monitoring.
- A Level 3 flow has no events, tasks, log or known-bug step. It returns to its Level 2 flow, which reads them once.
- The step order has one owner, flow-standard.md. Other files link to it.
- Open: the author's ruling of 2026-12-23 puts the Guest OS flows at step 2, before VM Performance (%) at step 3. The ruling of 2026-12-24 says the VMware admin checks the shared platform before pointing back to the application team. Claude reads these as pulling in opposite directions and has asked the author which holds.
