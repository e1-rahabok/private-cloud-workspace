# Sections of a flow file

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Metric facts live in the metric file, and a flow keeps only what a step needs

The author, 2026-12-27, reviewing VM CPU slow: "Why "Run and Net Run are fairly similar: vSphere names it Run, VCF Operations names it Net Run." is documented on this file? It should be documented on [run.md] as Performance or Capacity flow rely on metrics definition.

The goal is to make it easier for Agent E2 to perform troubleshooting, so I thought it should be as simple as following steps.

Why do we need the section "Order rationale", "Interpretation" and "Misconceptions"?

Shouldn't the rationale be documented in the section "Checks" itself? Why does Agent E2 need interpretation when he simply follow the "Checks"? The steps in the check already includes the interpretation right?

The meta-data is very long. I assume it's not used by LLM, but by code. LLM only reads the "Check" section. Correct?

Using the above as an example, review all the performance flow documentations."

After the review, on the proposal to do A (move the Run note and the duplicated metric text out of VM CPU slow), B (change the template and the rules) and C (apply it to all flow files in batches, measured before and after), the author ruled: "Approve. Go"

**Result:**
- A metric fact (a name, a formula, a threshold, a misreading of one metric) is stated once, in the metric or concept file. A flow step links it. R-E2-092 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md).
- A flow file has Symptom (or Question), Flow, Checks and Misconceptions, then Metadata. The reason of a step is a line `Reason:` in the step. Order rationale and Interpretation go, except where a file's content is its interpretation table. Misconceptions keep only the lines about the choice of steps. R-E2-093.
- The model reads the whole file above Metadata, not only Checks, so each removed section is measured: the retrieval check and the flow steps check run before and after each batch, and a drop stops the batch.
- The author's reading of the metadata is right: code reads it (`internal_derive`, `related`, `up_front`) and the model does not.
- Order: A first, then B, then C by batches (CPU, memory, storage, network, objects). A follows the pull request of R-E2-091, which also edits VM CPU slow.
- Not in force until the pull requests merge.
