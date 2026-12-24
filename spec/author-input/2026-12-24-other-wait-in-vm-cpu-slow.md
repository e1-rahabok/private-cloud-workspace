# Other Wait in VM CPU slow

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project chat, with a link to agent-e2's [vm-cpu-slow.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/technology/cpu/troubleshooting/vm-cpu-slow.md):

> Step 2: you miss Other Wait. See Agent E2 documentation.

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-079 and R-E2-080.
- Why it was missed: the step copied the CPU rows of VM Performance (%). That score leaves Other Wait out, because an idle VM can show it with no real wait. The reason holds for a score that runs on every VM. It does not hold for a VM that a person already reports as slow.
- Step 2 reads four waits: Ready, Co-stop, Overlap and Other Wait. The VM is clear only when all four are clear.
- Other Wait does not go to step 3. Steps 3 to 7 look for a limit, a busy host, shares, size and affinity. Agent E2 documents no link between Other Wait and Ready or Co-stop, and names other causes: snapshots, vMotion, disk IO and network IO. So Other Wait opens its own flow, which already exists and which no flow opened.
- The limit is 1%, on the 20-second peak. It is the yellow limit of the author's dashboard in the Book, Part 2, section CPU Metrics, and of the VM Performance dashboard in PCM-Adapter. An earlier answer dropped 1% for an insight that runs on every VM, because it would catch idle VMs. Here the next flow tells the idle VM apart first.
- The Other Wait flow stopped when Run was low. A VM that is truly blocked also has a low Run. So the flow now also compares the ESXi build with the builds that count idle time wrongly.
- The flows of the ESXi host, the cluster and the resource pool do not change. They look for a shortage of CPU, and Other Wait is not one.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
