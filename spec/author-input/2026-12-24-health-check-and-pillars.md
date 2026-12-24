# Health, Health Check and Pillars of Operations, and the editable pillars drawing

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project thread:

> # Health vs Health Check vs Pillars of Operations
> They are 3 related concepts. That also means they are not identical.
> Pillars of Operations is what VMware Admin cares about
>
> # Diagram
> Draw the pillars of operations relationships diagram so it becomes editable (by me via UI).
>
> Mark or highlight that Health Check covers availability, performance, security, capacity and configuration.

A later message of the author, 2026-12-24, with a picture of the Health slide (Present Health: Availability, Performance, Security Compliance; Future Health: Capacity, Configuration, Inventory; "The sequence of a Health Check"):

> This diagram shows how Health (a definition or state) and Health Check (a process or action) in a single diagram. I added inventory as part of health check as it can give insight. Not something we can codify into AI yet, so need human context

Claude asked whether Inventory becomes a sixth check in the Agent E2 files or stays a human-context input shown in the drawing only. The author, 2026-12-24, in the project thread: "yes. Basically the issue is situational awareness. VCF Operations are oblivious to activities in the data center, lacking the operational context."

Claude pointed out that the slides name the pillar "Compliance" on the first slide and "Security + Compliance" on the second, and asked for one wording. The author, 2026-12-24, in the project thread: "Security. It's 1 word so it's consistent."

The author also shared three slides in order (the SP5 Framework, the Pillars of Operations, Health and Health Check). The author, 2026-12-24, in the project thread: "From the big picture to the details. Diagram 1: The SP5 Framework. Diagram 2: The Pillars of Operations. Diagram 3: Health (definition) and Health Check (action)."

Claude pointed out that the Health slide lists Configuration under Supporting Information, while Agent E2 counts Configuration as the fifth check. The author, 2026-12-24, in the project thread: "It is fine as a check is a process. It does not care whether a box is a supporting or not."

After Claude counted the other uses of the old name, the author, 2026-12-24, in the project thread: "Security is only as the title of the pillar of operations. Everything else, since it's the next level of details, we can use Security and Compliance."

The author, 2026-12-24, in the project thread, on the Mermaid render of the Pillars drawing: "This has been my main concern of Mermaid. It alters the meaning. It has 0 understanding of infographic. This is not acceptable. I don't mind color change, but those relative positioning & grouping have meaning."

**Result:**
- Agent E2 keeps the drawing's layout and arrows as text in `sp5-framework/concepts/overview`, with a link to the `.drawio.svg`, what a Health Check covers highlighted and a section that keeps the three concepts apart. No Mermaid chart is drawn for it.
- isvara.io gets the drawing as a `.drawio.svg` in the site's colours, so the author edits it in draw.io by drag and drop ([format record](2026-12-24-diagram-formats.md)).
- Inventory is highlighted too, as a human-context input shown in the drawing only. The five checks stay five; Inventory is not a sixth check.
- Security is only the title of the pillar in the pillars drawings and their text. Everywhere else, the next level of detail, "Security and Compliance" stays. Nothing is renamed outside the pillar title.
- The five checks stay five, with Configuration the fifth. Agent E2's Health Check files are not changed.
- The Pillars drawing follows the author's second slide: Value (Cost | Price), Configuration pointing to Inventory and to Sustainability, and no other arrows. Only the highlight and its key are new.
- Rule for infographics where position matters: the Agent E2 file carries the layout and the arrow table as text and links the `.drawio.svg`. Mermaid stays for flow charts, where order is the meaning. The author chose this on a decision card, 2026-12-24.
- Not in force until the pull requests that hold them have merged.
