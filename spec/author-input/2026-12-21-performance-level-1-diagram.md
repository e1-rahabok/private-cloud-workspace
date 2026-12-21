# Performance Level 1 diagram

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Causes of cluster imbalance

The author, 2026-12-21, comment on the drawing: "More than DRS Balance. There is Host - VM Affinity, Resource Pool, EVC causing the imbalance."

**Result:**
- The arrow from Cluster to ESXi host lists DRS balance settings, VM-host and VM-VM affinity rules, resource pools and EVC.

## Datastore and ESXi host

The author, 2026-12-21, comment on the drawing: "2-way relationship, so show 2 arrows. IOPS & Throughput is from Datastore to ESXi, Latency is from ESXi to Datastore."

**Result:**
- Two arrows between Datastore and ESXi host: IOPS and throughput from Datastore to ESXi host, latency from ESXi host to Datastore.
- Claude also added an arrow from VM to ESXi host, "VM demand adds up", because the host's demand is the sum of its VMs' demand (Agent E2, `vsphere/architecture/provider-consumer.md`). Other pairs are left as they were until the author names them.
- Files: [images/pillar-diagrams/](../../images/pillar-diagrams).

## Direction of the arrows below the VM

The author, 2026-12-21, comment on the drawing at the arrow from Guest OS to Business Application: "Wrong direction. We drill down from Business App to Guest OS." A second comment, at the arrow from VM to Guest OS: "wrong direction."

**Result:**
- Both arrows are reversed: Business Application to Guest OS, and Guest OS to VM. Claude read the second comment as the same rule (drill-down runs from the top to the bottom of the stack), and wrote it in the header of the drawing.

## Many relationships are two-way

The author, 2026-12-21: "Many of the relationships are 2-way. You need 2 arrows, as the context passed is different. For example: ESXi slow drills down to children VMs looking for the villain VM. A VM slows drills down to parent ESXi looking for saturation. Makes sense? If yes, review the whole relationship based on the Agent E2 knowledge."

**Result:**
- An arrow runs from the object you look at to the object you look at next. Its label says what you look for there. This reading fits the author's earlier ruling on Datastore and ESXi host.
- Every pair has two arrows, each with its own label. Sources: `vsphere/object-types/cluster/cluster-vm-contention.md` (cluster, hosts, pools), `vsphere/object-types/resource-pool/resource-pool-design.md` (pool limits and hosts), `vsphere/architecture/provider-consumer.md` (ESXi and VMs), `vsphere/technology/storage/troubleshooting/vm-storage-performance-checks.md` (datastore and VMs), `vsphere/object-types/vm/vm-performance.md` and `guest-os/system/guest-os-performance.md` (VM and Guest OS), `sp5-framework/performance/business-application-kpi.md` (application and Guest OS).
- Port group and distributed switch pairs rest on `catalog/objects.yaml` and `vnic-rx-drops.md`; Agent E2 does not state the reverse questions there. Listed for the author to confirm.

## Labels between Business Application, Guest OS and VM

The author, 2026-12-21, comment on the drawing, pinned at 40% from the left and 87% from the top: "replace with 'Is OS slow?'". A second comment, pinned at 39% from the left and 75% from the top: "replace with \"Is VM slow?\"".

**Result:**
- The label on the arrow from Business Application to Guest OS, "which OS is slow", is now "Is OS slow?".
- The label on the arrow from Guest OS to VM, "from the OS to its VM", is now "Is VM slow?".
- Arrow directions are unchanged. Both labels fit with no overlap.

## Label from Resource pool to VM

The author, 2026-12-21, comment on the drawing, pinned at 33% from the left and 58% from the top: "replace with (victim VMs, villain VMs)".

**Result:**
- The label on the arrow from Resource pool to VM, "which VMs starve", is now "(victim VMs, villain VMs)". Arrow direction unchanged; the label fits with no overlap.

## Label from Distributed switch to Port group

The author, 2026-12-21, comment on the drawing, pinned at 86% from the left and 32% from the top: "change to \"which port groups?\"".

**Result:**
- The label on the arrow from Distributed switch to Port group, "port groups", is now "which port groups?". Arrow direction unchanged; the label fits with no overlap.

## Loop on Port group

The author, 2026-12-21, comment on the drawing, pinned at 95% from the left and 49% from the top: "add a loop. Sibling port groups, especially the one in the same ESXi hosts."

**Result:**
- A loop arrow on Port group, labelled "sibling port groups: same hosts, shared uplinks", drawn like the loops on VM and Resource pool.
- Weakly backed, listed for the author to confirm: Agent E2 says port groups on a host share its uplinks (`nic-teaming.md`, `netioc.md`) but does not state sibling port group contention in one sentence.

## Loop on Guest OS

The author, 2026-12-21, comment on the drawing, pinned at 56% from the left and 81% from the top: "Add a loop. Guest OS in the same business applications. If nothing found, check in the same vSphere VM Folder."

**Result:**
- A loop arrow on Guest OS, labelled "sibling Guest OS: same Business Application, then the same vSphere VM folder".
- Backing: Agent E2 backs the grouping by Business Application and by vSphere VM folder (`vcf-operations/dashboards/business-applications.md`). It did not state the order "application first, then folder" as a search method. The author confirmed it on 2026-12-21 ("confirm"), and the order is now in that file, in section Finding sibling Guest OS ([add-missing-knowledge record](2026-12-21-add-missing-knowledge.md)).

## ESXi host to VM label: victims first

The author, 2026-12-21, comment on the drawing, pinned at 44% from the left and 50% from the top: "victim + villain, not just villain. Troubleshooting begins with defining the problems. This includes finding which VMs are affected."

**Result:**
- The label on the arrow from ESXi host to VM, "find the villain VM", is now "find victim VMs, then villain VMs", on two lines so it stays clear of the Datastore box. Arrow direction unchanged.

## VM to Port group label

The author, 2026-12-21, comment on the drawing, pinned at 66% from the left and 55% from the top: "change \"vNIC drops\" to \"Sibling + Rules\"".

**Result:**
- The label on the arrow from VM to Port group, "vNIC drops", is now "Sibling + Rules". Arrow direction unchanged; no overlap.
- Gap in Agent E2, to add: that sibling VMs on one port group, and the port group's rules (traffic shaping, teaming), are what to check on a port group when a VM has network trouble. Agent E2 has the rules in `netioc.md` and `nic-teaming.md`, and one line on VMs sharing a port group in `network-characteristics.md`, but not this as a drill-down step.

## "Sibling + Rules" on three more arrows

The author, 2026-12-21, three comments on the drawing, each "change to \"Sibling + Rules\"": pinned at 25% from the left and 24% from the top; at 12% from the left and 32% from the top; at 79% from the left and 32% from the top.

**Result:**
- ESXi host to Cluster: "hot: cluster rules?" is now "Sibling + Rules" (sibling hosts, plus the cluster's rules).
- Resource pool to Cluster: "VMs wait: cluster rules?" is now "Sibling + Rules" (sibling pools, plus the cluster's rules).
- Port group to Distributed switch: "which switch" is now "Sibling + Rules" (sibling port groups, plus the switch's rules).
- Arrow directions unchanged; no overlap.
- The new label drops the older questions these arrows asked ("hot: cluster rules?", "VMs wait: cluster rules?", "which switch"). Listed for the author to confirm.

## More changes on the drawing

The author, 2026-12-21, comment pinned at 39% from the left and 50% from the top: "change to \"Parent Saturation, Sibling + Rules\"".
The author, 2026-12-21, comment pinned at 55% from the left and 23% from the top: "remove this relationship. Only keep Switch to Host."
The author, 2026-12-21, comment pinned at 62% from the left and 91% from the top: "Add a new card called \"vSphere VM Folder\", next to Business Application. It's also pointing to Guest OS"

**Result:**
- VM to ESXi host: "look for host saturation" is now "Parent Saturation, Sibling + Rules", on two lines.
- The pin at 55% and 23% sits on the label "uplinks (physical NICs)", the arrow from ESXi host to Distributed switch. Claude read the comment as: remove that arrow, keep the arrow from Distributed switch to ESXi host ("host NICs side"). Removed: ESXi host to Distributed switch. Kept: Distributed switch to ESXi host. The ESXi host and Port group pair (red) is untouched. To confirm by the author.
- New box "vSphere VM Folder" (thin: no performance score) to the right of Business Application, with an arrow to Guest OS labelled "Is OS slow?", the same drill-down direction as Business Application to Guest OS. The loop on Guest OS already names the folder. A reverse arrow from Guest OS to the folder is not added: to confirm by the author.
