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
- Files: the PNG, SVG and script were in `images/pillar-diagrams/`; the chart moved to Agent E2 on 2026-12-21 ([record](2026-12-21-level-1-in-agent-e2.md)).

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

## Review on the live page, and sign-off

The author, 2026-12-21: "Diagram is correct now. Update documentation and merge."

Between the pull requests above and this sign-off, the author reviewed the drawing on a live page and commented on it. Each comment, word for word, with what Claude did:

1. "Add 2 more cards: Kubernetes and Applications. Both are greyed out, like Datastore". Two thin cards added. Their one-line texts are Claude's wording.
2. On the Kubernetes card: "add a pair of arrows to Guest OS". Kubernetes to Guest OS "Is OS slow?"; Guest OS to Kubernetes "which object is hit". Both labels are Claude's wording.
3. On the Applications card: "Add an arrow to Guest OS". Applications to Guest OS "Is OS slow?". No reverse arrow.
4. On "which application is hit": "change to \"Siblings\"".
5. On the loop of Guest OS: "remove". The loop and its label are gone.
6. On the loop of VM: "remove". The loop and its label are gone.
7. On "which port groups?": "change to \"Sibling + Rules\"".
8. On the loop of Port group: "remove". The loop and its label are gone. This reverses the author's earlier "add a loop" comment on that card.
9. On "who drops packets": "change to \"Victims, Villains\"".
10. On "(victim VMs, villain VMs)": "change to Victims, Villains".
11. On "find victim VMs, then villain VMs": "change to Victims, Villains".
12. On "who drives the IOPS": "change to Victims, Villains".
13. On "VM green: look in the OS": "change to: Is OS slow?".
14. One "remove" landed on the blank page background; Claude changed nothing.

**Result: the drawing as signed off**
- Into VM, "Victims, Villains" from ESXi host, Resource pool, Datastore and Port group. VM to Guest OS "Is VM slow?"; Guest OS to VM "Is OS slow?".
- Into Guest OS, "Is OS slow?" from Business Application, vSphere VM Folder, Kubernetes and Applications. Guest OS to Business Application "Siblings"; Guest OS to Kubernetes "which object is hit".
- "Sibling + Rules" on ESXi host to Cluster, Resource pool to Cluster, VM to ESXi host (as "Parent Saturation, Sibling + Rules"), VM to Port group, and both arrows between Distributed switch and Port group.
- Distributed switch to ESXi host "host NICs side"; the arrow back is removed.
- No loops remain.
- Wording that is Claude's and not yet backed by an Agent E2 file: the texts on the Kubernetes and Applications cards, "which object is hit", and "Siblings".

## No record of each comment

The author, 2026-12-21: "No need to record comments. We're in development stage."

**Result:**
- During development, a pin comment on a drawing is not recorded one by one.
- A pin comment that states a rule is still recorded word for word, unless the author says otherwise. Core rule 11 stands.
- The rule is in [project-chat-and-threads.md](../../method/project-chat-and-threads.md).
- Not in force until the pull request merges.

## Labels and the arrows from parent to children

The author, 2026-12-21, in the project thread: "remove the grey background color from the text in the connector. Remove self loop from Resource Pool. Rename the arrow from switch to port group to \"Victims, Villains\". Basically, when drilling down from parent to children, it's about finding out which children causes the issue, and which children had the issue."

**Result:**
- The connector labels of the chart have no grey background.
- The loop on Resource pool (`rp-rp`, "sibling pools: shares, across hosts") is removed from the chart, the Relationships table and the Metadata list. The chart has 29 arrows.
- The arrow from Distributed switch to Port group (`dvs-pg`) reads "Victims, Villains".
- Rule read from the last sentence: an arrow from a parent to its children asks which children cause the issue and which children had it. Other parent-to-child arrows keep their labels until the author names them; they are listed in the pull request.
