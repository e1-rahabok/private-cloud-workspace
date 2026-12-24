# The Guest OS step of VM slow opens only Windows and Linux

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project chat, with a picture of the chart of VM slow, in which the Guest OS step has eight arrows:

> https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/object-types/vm/troubleshooting/vm-slow.md
>
> Step 2 Guest OS, ONLY connects or links to Windows and Linux. Delete all other arrows as Guest OS is a separate realm. The only reason why we include them in VM object is the 1:1 mapping

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md), in R-E2-066.
- The six arrows from the Guest OS step to CPU slow, Memory slow, Storage slow, Network slow, VMware Tools and Virtual hardware version go. The arrows to Windows is slow and Linux is slow stay. The arrow from the active alerts to the Guest OS step stays.
- VM Performance (%) alone leads to the six checks of the VM.
- The step numbers and the order of VM slow stay. The Guest OS step still runs beside VM Performance (%), by the ruling "Step 2 should be 2 parallel steps: Guest OS and VM" ([record](2026-12-24-flow-order-rulings.md)).
- "Both results are needed", in the same record, still holds. The flow reads the result of the Guest OS flow beside its own result, at the end, and the checks of the VM do not wait for it.
- The Windows and Linux flows can end by opening VM slow, for a reader who started there. When VM slow opened them, it is already running and is not opened again.
- Why the specification missed it: R-E2-066 said that both entry steps lead to every parallel check. Claude had turned "Both results are needed" into arrows.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
