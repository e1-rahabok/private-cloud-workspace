# 2026-12-22: the four levels of the performance diagrams

E1, in the thread "Update live Level 2 page to rebuilt flows":

> L0: Overall. Concept
> L1: Pillars of Operations. Example: Performance Management.
> L2: Object Type. Example: VM Slow.
> L3: Technology. Example: VM CPU Slow.

> Level 2 is mixing with "Level 3". A VM Slow is level 2. It then call the 4 tech slow: VM CPU Slow, VM Memory Slow, VM Storage Slow, and VM Network Slow.

Answers to four questions:

> Gap 1: Level 3 is object plus technology, not technology alone. ESXi CPU slow and VM CPU slow are different flows. Name each "Object Technology slow". — Agree

> Gap 3: Level 2 flows also point to each other. ... Decide: allowed sideways at Level 2, or only down to Level 3? — Both. Level 3 will be interconnected. So it can get messy as there are many more diagrams at Level 3.

> Gap 4: Windows and Linux slow. They are the guest layer of a VM. Level 2 or Level 3? — Level 2

Changes: the Level 2 page marks technology hand-offs as Level 3. The rename of the Level 3 flow files and titles in agent-e2 is approved; it needs a requirement and a hand-off before the build.

On renaming the Level 3 files (agent-e2), E1 wrote:

> BTW, go ahead rename them
