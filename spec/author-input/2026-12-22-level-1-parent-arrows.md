# Labels of the child-to-parent arrows on Level 1

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Reasons a child goes up, and types of parent

The author, 2026-12-22, in the project thread: "I'd need to do more edit to make it consistent. The arrow from a child to a parent needs to be more consistent as a child only goes up for a few things:

* parent saturation. A parent that is struggling will cause slowness to its children. Saturation can be caused by sibling who demand more and get more.
* parent rules. Some settings or configuration.
* parent's health. Instability. In the case of CPU, it's frequency drop.

There are 2 types of parent:

* active. It has resources/engine to run. Examples are ESXi host,
* passive. It has rules. Examples are Resource Pool, vSphere Cluster, port group, distributed switch.
* group. It's only for organisation and management. Examples: vCenter folder, business application, vCenter Data Center.

I'm unsure if a datastore is active or passive. Its filesystem is passive, but underlying it's a LUN or vSAN. The LUN is also passive, but its physical array is active. vSAN has engine to process & execute, albeit using ESXi as the proxy

Make sense? Thoughts? Propose a revised label on the arrow."

**Result:**
- Claude proposed one set of labels: Saturation, Rules, Health, in that order, listing only the reasons that apply to the parent.
- Active parent (has an engine): ESXi host, Datastore. Passive parent (has rules): Cluster, Resource pool, Port group, Distributed switch. Group parent: Business Application, vSphere VM Folder, vCenter Data Center; its only upward arrow is a lookup of siblings.
- Datastore is active: the box stands for what answers the VM, which is an array or vSAN on ESXi hosts.

## Agreement and Guest OS to VM

The author, 2026-12-22, in the project thread: "Yes. Agree. Guest to VM is a 1:1 mapping not a parent. It should be Contention & Rule."

**Result:**
- The proposed labels are accepted.
- Guest OS to VM reads "Contention, Rules": the VM is not the parent of the Guest OS, it is its 1:1 counterpart. Claude wrote the label with a comma, like the other labels; the author's "&" and singular "Rule" are read as the same two reasons.

## Resource pool to ESXi host, and wording

The author, 2026-12-22, in the project thread: "Resource Pool to ESXi, it is a parent, so make it consistent. Rules, saturation.

guest OS to VM, use yours.

Do not follow what I said word by word, including the punctuation. Use your judgement and understanding."

**Result:**
- Resource pool to ESXi host is a child-to-parent arrow and reads "Saturation, Rules", in the order of the other labels. The Definition no longer calls it an exception.
- Guest OS to VM keeps "Contention, Rules".
- Claude reads the author's wording as intent, not as exact text or punctuation.
