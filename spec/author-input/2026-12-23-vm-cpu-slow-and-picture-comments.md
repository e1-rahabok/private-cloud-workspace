# The author's order for VM CPU slow, and comments on the technology flow pictures

The author's input from 2026-12-23, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-23, in the project thread of the VM CPU slow flow:

> Step 1: why check for Usage? It should be Net Run. You did not check the actual source code.
>
> Step 9 - 12: already checked at VM Slow level. Remove it.

> Fix them also

(on the 13 other technology flows that repeat the events, log and Broadcom KB steps of their parent flow)

Comments on the pictures of the flows:

> `vm-storage-slow.png`: If it's low, then return no issue. End.

> `vm-storage-slow.png`: This should not be here. It should be in Guest OS

> `vm-memory-slow.png`: This should not be here. It should be at ESXi Host

The author's order for the VM CPU slow flow:

> # Step 1: Consumption (Triple See Method).
> Usage vs Run. If Usage is far lower than Run, it's an issue with CPU Clock Speed. Move to ESXi CPU Slow. Go to Step 2 also to check contention.
>
> # Step 2: Contention (Triple See Method)
> If all is green, then end. No issue at VM level. Go to Guest OS.
> If any of them is red, does not really matter which one, then check:
>
> # Step 3: Limit.
>
> # Step 4: Host Utilization
> If the host is busy, that's the root cause.
> If the host is free, the issue is not with the host. It could be with resource pool or VM. Check VM Share. Check Resource Pool CPU slow.
> If the host is somewhat busy, it's grey. It could be imbalance or spread out pockets of cores in the host. Spread out pockets means free cores are located on different compute tiles. One potential contributor is many large VMs relative to the EPYC CCD or Xeon Compute Tile. Check the VM size.
> You wrote:
> "If the host still has free cores by the row host-cpu-cores-free, the host has CPU for the VM, and the cause is on the VM."
> My response: I assume the row host-cpu-cores-free is on the threshold yaml file, as the rule says threshold is not hardcoded.
>
> # Step 5: Share
> Only applicable if host util is high.
> If there are much larger VMs, the VM may not get enough CPU time, as share is based on configured size. Example: 2 VM, 10 vCPU and 1 vCPU. Each wants to run 1 vCPU. There is only 1 physical thred. The 10 vCPU gets 10x the share.
>
> # Step 4: NUMA
> VM Size and NUMA are the same.
> Only matter if VM size is larger EPYC CCD or Xeon Compute Tile. Else no NUMA effect.
> Correction: Compare against the physical thread, not cores.
>
> # Latency Sensitivity
> Move this to ESXi host. This is a villain VM case, not victim VM. VM Slow is about villain VM.

## Claude's reading (not the author's words)

- Step 1 reads VM CPU Run (Net Run, the row CPU Run of the PCM-Adapter) against Usage. A gap with Usage far below Run hands off to ESXi CPU slow, and the flow goes on to step 2.
- Step 2 reads Ready, Co-stop and Overlap. All green ends the flow and hands to the Guest OS flows. Any one not green goes to step 3. "Red" is read as "not green".
- Steps 3 and 4 follow the author's text. A busy host is the root cause and goes to ESXi CPU slow. A free host goes to Resource pool CPU slow and to the VM size. A host in between goes to the VM size.
- The author's text says "Check VM Share" for a free host and "Only applicable if host util is high" for the share step. Claude reads the second as the rule: Share follows a busy host only.
- The two steps numbered 4 are read as step 4 Host Utilization and step 6 VM size and NUMA, merged because "VM Size and NUMA are the same". CPU affinity follows as step 7.
- The VM size and NUMA step compares the vCPU count with the physical threads of one L3 domain. The row monster-vm-cpu of the capacity catalog still counts cores; it is not used in this flow, and it is open for the author.
- Latency Sensitivity leaves VM CPU slow. It is a check at the ESXi host.
- Steps 9 to 12 and the events, log and Broadcom KB steps of the other 13 technology flows are removed. Stop boxes go from the Level 2 and Level 3 flows. The "low, return" comment on VM Storage slow becomes a hand-off back to VM slow. Paging leaves VM Storage slow for the Guest OS flows, and the ESXi hand-off leaves VM Memory slow.

## Where it is written

- agent-e2: the flow files under [`ai-knowledge/vsphere/technology/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge/vsphere/technology) and [`ai-knowledge/vsphere/object-types/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge/vsphere/object-types).
- Not in force until the agent-e2 pull request that holds them has merged.

## Answer on the reading of "red" (2026-12-23, 21:36 Singapore time)

E1, word for word, answering Claude's reading "Red means not green":

> In this case, yes.

Effect: in VM CPU slow, step 2, any contention row that is not green leads to step 3. Already so in the flow file.

## Answer on Share and the host levels (2026-12-23, 21:39 Singapore time)

E1, word for word:

> Share follows a busy host only. Your text also says “Check VM Share” for a free host. A free host goes to Resource pool CPU slow and VM size.
>
> ESXi Host has 3 levels:
> Busy: 75% Thread Util.
> Not Busy: < 25% Thread Util.
> Somewhat Busy: 25 - 75
>
> We do not need to use Core Util at all.

Effect: VM CPU slow step 4 reads only the ESXi CPU Thread Utilization, with the rows flow-vm-host-busy (75% or more) and flow-vm-host-free (below 25%) in the performance catalog. Between them the host is somewhat busy.

## Answer on cores and vCPUs (2026-12-23, 21:40 Singapore time)

E1, word for word:

> The capacity row monster-vm-cpu still says cores. It is not used here.
>
> For VM, the terminology is vCPU. A VM is virtual. Does it explain?

Effect: VM CPU slow does not use the row monster-vm-cpu. It counts vCPUs of the VM against physical threads of one L3 domain.

## Answer on Net Run and Run (2026-12-23, 21:41 Singapore time)

E1, word for word, answering Claude's reading "Net Run read as Run":

> Net Run and Run are fairly similar. vSphere uses Run, while VCF Operations uses Net Run.

Effect: VM CPU slow step 1 may name the metric Run (vSphere) and Net Run (VCF Operations) as the same reading, compared with Usage. The adapter row is CPU Run (stat cpu|net_run).

## Answer on the imbalance check of ESXi CPU slow (2026-12-23, 22:19 Singapore time)

E1, word for word, quoting the old text of step 4:

> Old: “If ESXi CPU Core Utilization is below two times ESXi CPU Thread Utilization, some cores run two threads while other cores are idle.”
>
> use this one. Why do you need to change?

Effect: ESXi CPU slow, step 4 keeps the old rule on Core Utilization and Thread Utilization. The ruling "We do not need to use Core Util at all" applies to VM CPU slow.

## Answer on the frequency check of ESXi CPU slow (2026-12-23, 22:24 Singapore time)

E1, word for word:

> Step 5, frequency (kernel lowered the clock)
>
> I think the kernel, being a software, cannot lower the clock. It can requests, but not set the frequency. The on-die hardware Power Management Controller (PMC) / System Management Unit (SMU) executes the actual voltage and frequency changes.
>
> Functionally, if the CPU Usage (%) is lower than CPU Core Util (%), that means the clock speed has dropped. That will impact throughput, so it's not good.
>
> Make sense?

Effect: ESXi CPU slow, step 5 keeps the rule "ESXi CPU Usage (%) below ESXi CPU Core Utilization (%)" and says that ESXi requests the frequency and the processor's power controller sets it.

## Answer on virtual and physical CPU terms (2026-12-23, 22:26 Singapore time)

E1, word for word:

> VM is virtual, hence no such thing as CPU Core or CPU Thread. These 2 belong to ESXi.
> Agent E2 documents this separation clearly. Consumer vs Provider. Virtual vs Physical.
>
> Do you need Opus?

Effect: in the flows, a VM has vCPUs. Cores and threads are named only for the ESXi host.
