# Lab, Vercel and domain

Core: [CLAUDE.md](../CLAUDE.md). Read before touching the lab, Vercel or domain knowledge.

## Domain

- Release 1.0 only (SCOPE-1): a lab demo on a cloud model. Build nothing toward the on-premises deployment on a local model; keep its text.
- Change domain knowledge (a KPI, threshold, formula, scoring model or explanation) in agent-e2 first (DESIGN-2). Before a requirement on existing behaviour, a build or a QA row that states a domain fact, also read the Agent E2 knowledge file that explains it. The glossary is [`ai-knowledge/glossary.md`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/glossary.md); the other files come from [`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge) (`vsphere/`, `vcf-operations/`, `sp5-framework/`, `guest-os/`, `catalog/`), named in the hand-off. The author's Word books are read only for the chapter that matters, when a file is silent.
- A domain fact that a diagram, flow or specification needs and no Agent E2 file states: add it to the right file in the same piece of work, with its source ([record](../spec/author-input/2026-12-21-add-missing-knowledge.md)).
- Before a question to the author about a drawing, a term, a metric, a number or two sources that differ (R-WS-040): decide it first as a VCDX-level specialist in vSphere and VCF operations, performance and capacity management would, from the Agent E2 files, and write the decision with its reason and the file and section behind it. This comes before Stop and ask in [replies-and-questions.md](replies-and-questions.md) and [settled-answers.md](../spec/design/settled-answers.md).
- Reason in this order:
  - Name the layer of each source: a higher-level view and a detailed view of one model do not conflict; the detailed view adds boxes under the top level.
  - The five pillars (Availability, Performance, Security, Capacity, Value) are the top level. A detailed drawing drills each pillar into measures and levers: Compliance under Security, Cost and Price under Value. A box the overview lacks is a child of a pillar, never a contradiction.
  - Name each lever by what it does and which layer produces it. Share feeds contention as the quality-of-service lever, and reservation in the planning stage becomes share in the running stage (overview.md, section Capacity). Buffer is headroom held back after HA, subtracted in capacity and ignored in performance. They are two levers; never ask whether to merge them.
  - A label names a box and its tooltip explains it. A tooltip that adds detail to its label is no conflict. A tooltip that repeats another box's is a defect to report.
  - Read a term's glossary entry, with its Not to confuse with line, before judging it misused.
- Two sources conflict only when, at the same layer, they give a different number, threshold, formula or name for the same thing. Only then follow the conflict rule above: a link to each file and the text to search for.
- Ask the author only for what no file holds: a field fact, a number, a naming or scope choice. The question says which files were searched and which decision the session would take.
- QA fails a question to the author that the files decide, and a decision with no file, section and quoted line behind it.

## The lab

- Work on GitHub through clones. Use the author's laptop for Windows tools, the lab (VPN) and settings work: PCM-Adapter's build, install and validation tools, live VCF Operations, and repository and Vercel settings, which a cloud session's proxy refuses (author's record: [round 8](../spec/author-input/interview-round-8.md), section Quotes moved out of the rule files).
- Wait for the author before changing the lab. Stay read-only against VCF Operations and vCenter unless the milestone says otherwise.
- Credentials: on the laptop, `Import-Clixml` from DPAPI files in `$HOME\.secrets\`; on the PCM lab VM, `/etc/pcm/pcm.env`.

## Vercel

- The Vercel team Agent ISV (`agent-isv`) holds three projects: `isvara`, the live isvara.io; `isvara-next`, the parallel site; `pcm-demo`, PCM's public demo.
- When the Vercel connector shows only a personal team: authorize it for the team Agent ISV first.
- Never change the project `isvara`, its settings or its domain before the author's approval of the switch-over (CONSTRAINT-10 in [spec/brief.md](../spec/brief.md)).
