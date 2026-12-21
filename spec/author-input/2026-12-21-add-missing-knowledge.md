# Add missing facts to Agent E2 knowledge

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## A fact that a diagram, flow or specification needs is added to the knowledge

The author, 2026-12-21, asked to confirm the order of the Guest OS loop on the Level 1 performance diagram (same Business Application first, then the same vSphere VM folder), which Agent E2 did not state: "confirm. From now onwards, add to Agent E2 knowledge if it's missing. The reason is Agent E2 file and directory are not complete yet. I'm designing, with you, now."

**Result:**
- When a diagram, flow or specification needs a fact that no Agent E2 knowledge file states, the same piece of work adds the fact to the right knowledge file, with its source. Flagging the gap for the author alone no longer closes the piece of work.
- When the fact comes from the author, the knowledge file names the author's ruling as its source. When it comes from a vendor document, the file names the document and its version.
- A change to a knowledge file keeps the existing process: it goes through QA before it merges. The knowledge files are read by Agent E2, so they are not documentation only.
- The rule is in [lab-vercel-domain.md](../../method/lab-vercel-domain.md), section Domain.
- First use: the Guest OS sibling search order, added to agent-e2's `vcf-operations/dashboards/business-applications.md`.
- Not in force until the pull request merges.
