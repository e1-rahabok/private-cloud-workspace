# Level 2 flows of Agent E2: the CPU flows first

The author's input from 2026-12-20, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Levels 1 and 2 of a pillar

The author, 2026-12-20, in the project thread, on the draft of the Level 1 diagram and then on Level 2, wrote:

- "Level 1 is not a flow. It's a relationship diagram."
- "The level 2 is also a flow chart. For example, VM CPU troubleshooting, ESXi memory troubleshooting."
- "Level 2 is not a single diagram. It's multiple files. For example, VM CPU troubleshooting. It contains metrics, settings and events. The threshold comes from the centralized yaml catalog file."
- "It should be 1 diagram each. So VM CPU and VM Memory are 2 separate flow charts. The eventual consumption is AI, so I don't need it pretty or colorful."
- "ESXi memory troubleshooting, VM memory troubleshooting and Guest OS memory troubleshooting are 3 separate flow. There should be connection. Typically lower layer can cause upper layer, but not the other way around. So the drill down always goes to the lower stack."

**Result:**
- Level 1 is a relationship diagram of the objects of a pillar. Level 2 is one flow file for each object and technology, in the form the repository already uses.
- A flow hands off only to a lower layer: Guest OS, then VM, then resource pool and ESXi host, then cluster.
- Merged for memory: agent-e2 pull request 596.

## The review of the VM CPU flow

The author, 2026-12-20, reviewed `vm-cpu-contention-high` and wrote:

- "Step 2 should be split into 2: 1. Limit 2. Share. Limit should say something like: check the Limit setting. If Limit < CPU Usage (MHz) then Limit was the cause for Ready, else it's a possibility as CPU Usage is averaged over 5 minutes, which mask micro burst. For Share, get the knowledge from the share. I think I wrote it down."
- "Step 3: overcommit is irrelevant. It's a risk, not a cause. It's potential, not actual. Replace with ESXi Thread Utilization and Core Utilization. See the knowledge for Agent E2 and add the check."
- "Step 4: what has snapshot got anything to do with CPU? It incurs extra disk read."
- "Step 5: this is ESXi troubleshooting, not VM."
- "Step 7 should be split into 3 separate steps. 1. Search vCenter events for performance related entries, especially on CPU. Chance is low as slowness does not typically caused an event. 2. Search VM logs and ESXi logs (on the VM object, not ESXi). vCenter log is not relevant as vCenter does not run any VM as it's a management plane. Chance is low as slowness does not typically result in log entries. 3. Search Broadcom KB articles for known bugs. Compared with logs and events, the website has higher percentage of performance content. Step 7 is a common last step for all troubleshooting. The difference is the actual keywords and log files to be searched. It may or may not yield result."
- "Why does Agent E2 need the last box (The Cause)? I think the cause, if found, should be in the box itself. It's the end of the flow. Does the LLM need it?"
- "Are you able to use it to review other flow charts? Do you need more examples from me? Step 7 is generic, which you can apply to all Level 2 flow charts."

**Result:**
- Review rules, written in agent-e2's `flows.md`: one cause for each step; a risk is not a cause; a step belongs to the object it troubleshoots; every check names a metric, a setting or an event; the last steps are events, logs and Broadcom KB; no end box that only names the cause.
- Claude's reading of "If Limit < CPU Usage (MHz)": a limit caps Usage, so Usage cannot exceed it. The step reads "Usage flat at or near the Limit". The author agreed to Claude's points 1 and 2 on the same day, and that reading was in point 2.

## The CPU flows first

The author, 2026-12-20, wrote: "Let's just do CPU flow first. So you have Guest OS, VM, ESXi, Resource Pool, and Cluster. 5 separate files. Do not do others yet. So do not do Point 3. I agree with your point 1 and 2. For the threshold, use the threshold used in the performance metrics. I'm unsure where Agent E2 documents it, but PCM adapter has it here https://github.com/e1-rahabok/PCM-Adapter/tree/main/Management%20Pack/app/metrics"

**Result:**
- Five CPU flows: Guest OS, VM, ESXi host, resource pool and cluster. No other technology and no other flow changes, except the hand-off lines that reach the new files.
- Thresholds come from Agent E2's catalog, which holds the same numbers as the adapter's metric files (checked: VM Ready, Co-stop, Overlap and Run, the Guest OS run queue, the cluster Thread Utilization and Imbalance rows). A flow names a catalog row, never a number.
- Not in force until the pull requests merge.

## The second review of the VM CPU flow

The author, 2026-12-21, reviewed `vm-cpu-contention-high` again, sent its address, and wrote:

> Step 5 should be 2 different steps: VM Size and NUMA.
> A VM size may be large enough yet within a NUMA boundary. So it can still experience Ready and Co-Stop. NUMA will make it more severe.
>
> Step 6 should say "a long downtime + stunned time after the memory precopy during vMotion" instead of just "vMotion". Reason is most vMotion is fast. Makes sense?
>
> There are VM level settings that can impact its performance. Find out from both Agent E2 repository and the Internet. For example:
>
> * VM Latency Sensitivity.
> * missing VMware Tools. It provides storage and network drivers. Useful in high loads.

**Result:**
- Step 5 becomes two steps, VM size and NUMA, in agent-e2's `vm-cpu-contention-high`.
- The vCenter events step names a vMotion with a long downtime or a long stun time after the memory precopy, not every vMotion.
- VM-level settings: Latency Sensitivity, CPU affinity and VMware Tools become steps, each with its source. What rests on Internet sources only is marked in the pull request.
- Not in force until the pull requests merge.
