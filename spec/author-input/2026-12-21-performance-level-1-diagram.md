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
