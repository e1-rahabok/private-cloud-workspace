# Level 1 boxes open the Level 2 flows in Agent E2

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The boxes of the Level 1 chart

The author, 2026-12-24, in the project chat:

> Shouldn't the box on Level 1 links to the corresponding files in Level 2. The box on Level 2 already connects to Level 3.
>
> https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/performance-level-1.md .
>
> For example, the VM box should link to https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/object-types/vm/troubleshooting/vm-slow.md
>
> Thoughts?

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-069.
- Each box with one Level 2 flow opens it with a click, by the same kind of link that a Level 2 box uses for its Level 3 flow. A check fails when a box and its flow differ.
- Guest OS has two Level 2 flows, Windows and Linux, and a box of the chart holds one link. Its box opens the list under the chart that links both. No box is added, so the drawing stays as the author signed it off.
- Datastore cluster, Business Application, Kubernetes and Applications have no Level 2 flow, so they stay plain.
- Why the specification missed it: the author asked for this on 2026-12-22 ([record](2026-12-22-level-1-links-and-route-to-isvara-io.md)). Claude built it as a list of links under the chart in Agent E2, and as clickable boxes on isvara.io only. No requirement named the boxes of Agent E2's own chart.

## isvara.io is updated later, once

The author, 2026-12-24, in the project chat, answering whether to go on:

> Yes. Do isvara.io later, after I'm done with Agent E2. So we update isvara.io in a single shot

**Result:**
- This change is made in Agent E2 only. isvara.io takes the changes of Agent E2 in one update, after the author says that Agent E2 is done.
