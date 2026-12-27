# A flow says what to do, and theory lives in the knowledge

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the project thread, after reviewing and editing [vm-cpu-slow.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/technology/cpu/troubleshooting/vm-cpu-slow.md) directly on main (commits cc9337c and 9060807). The first paragraph is the open item Claude had reported, quoted by the author:

> Open: VM CPU slow

"I reviewed and made some changes. Review and let me know.

I saw non-step line such as "Latency Sensitivity is not a step here: it makes a VM take cores from the other VMs of the host, and this flow is about the VM that waits. ESXi CPU slow checks it."

Why do we need an explanation in a flow? Shouldn't the flow document be about "do this", and not explaining the theory or knowledge? The document is for Agent E2, not human. Explanation also belongs in the knowledge, not tasks. Thoughts?"

Then, answering Claude's reply that a short pointer to the other flow could do the job of that line:

> That job can be done by a short "not in this flow" pointer to the other flow, without the explanation.

"Then add a section called "Not in this flow" or something you think Agent E2 needs? Isn't that the purpose of Misconceptions section? Why does Agent E2 need 2 sections of "non flow"?"

Then, answering Claude's proposal to test the principle on the real model before a build and to decide where the pointer goes:

> No need. Build it. This is a simple fix.

**Result:**
- The author's edits to vm-cpu-slow.md stay as written. The unit test of Other Wait failed on them because its parser read the old indentation; the test's parser changes, no check is weakened.
- The author leans to one section for what a flow does not do, no new one.
- Not in force until the pull request merges.
- The principle is a requirement now: a flow says what to do, and a step holds no Reason or Example line. R-E2-101 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md), built in the batches of R-E2-094 with the retrieval check before and after. It replaces the rule of R-E2-093 that the reason of a step is a line Reason.
- Claude read "No need. Build it." as: skip the extra real-model test of the principle. The measured batches of R-E2-094 stay.
- The Latency Sensitivity pointer is still open on its card; lines that say a thing is not a step here stay until it is answered.

