# What it means for an ESXi host and a cluster to perform

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## A cluster is a set of hosts, and a host performs when its VMs face no contention

The author, 2026-12-27, in the thread that defines ESXi and cluster performing in the flows: "A vSphere cluster is a collection of ESXi from performance troubleshooting point of view. So the definition of a cluster performing an ESXi performing or not is identical. The metrics and formula are fairly similar, as a cluster is an aggregate of its ESXi hosts. The difference is documented in cluster performance (%) metrics and ESXi performance metrics. Both metrics are documented in Agent E2 and then implemented in PCM adapter.

Since the job of an ESXi is to serve its running VMs, the performance definition of an ESXi is performing or not is the VMs facing CPU contention. That is the definition. That's the WHAT. The why could reveal that it might not be due to the ESXi.

Agree? Make sense? if yes then update the flows"

**Result:**
- Claude agrees. The definition is R-E2-089 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md), held once in the knowledge file `vsphere/architecture/provider-consumer`.
- One difference from the wording: the author names CPU contention. The scores of the host and of the cluster also read memory wait, disk latency and the bad packets of the host network, so the definition says contention of a VM in any of these, and CPU Ready and Co-stop are the first rows.
- A host held at a low frequency runs its VMs slower with no contention. The definition does not cover it, so the flows keep it as a separate cause, read in the CPU flows.
- The flows from Level 1 to Level 3 are updated. The isvara.io snapshot waits until the author asks for it, after the flows are fixed.
- Not in force until the pull request merges.
