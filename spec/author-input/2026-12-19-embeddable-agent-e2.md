# Embedding Agent E2 in a larger system

The author's input from 2026-12-19, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md). The author said that rulings need not be recorded word for word; they are quoted anyway, as CLAUDE.md asks.

## Goal 2: Agent E2 as part of a larger source code

The author, 2026-12-19, in the review thread, wrote:

- "Goal 2. Agent E2, or parts of Agent E2 + PCM adapters, become parts of a larger source code. Think of as being shipped as part of a larger software. The software includes larger scope, and my source codes are natively integrated at the source code level. So it's not a function call over the network."
- "For Goal 2, I can even make a separate repository. There is no UI at all."
- "Content can drift. It's something I envisage and willing to maintain."

**Result:** the copy of Agent E2 for a larger program stays after release 1.0 (ROADMAP, after release 1.0). Release 1.0 gets the changes below, which make that copy possible without changing any answer.

## The two changes, the two documents and the mapping file

The author, 2026-12-19, wrote: "Implement these 2 changes only:

* "One problem in the code"
* "How to make it easier to understand and customize"

No need: How to decide with numbers instead of guesses.
No need to change the ai-knowledge content yet. For example, no need to change images with text.

Document with facts why "Why cutting Agent E2 into skills degrades the knowledge quality".
Document why we need the mapping file, and how to use it. Add it to the repo. The other repositories should use it. They become the examples of how to use Agent E2."

**Result:**
- "One problem in the code" becomes R-E2-039: the exact computations leave the agent module, so a host can import them alone.
- "How to make it easier to understand and customize" becomes R-E2-040: one file for each stage of the answer, and the benchmark-only modes leave the harness.
- The facts on cutting Agent E2 into skills, the reason for the mapping file and how to use it become one section of agent-e2's ARCHITECTURE.md (R-E2-042). The author's title says "degrades the knowledge quality". Cutting changes no knowledge. It changes what the model reads. The section is titled "Why cutting Agent E2 into skills lowers answer quality".
- The mapping file is the scope file, [`ai-knowledge/catalog/scope.yaml`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/scope.yaml) (R-E2-041). PCM, isvara.io and a larger program read it, and they are its examples (contract C6, R-E2-044).
- No change to [`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge) text, and none to images with text: both are out of this work. How to decide with numbers instead of guesses is left out.

## Where the scope file lives

The author, 2026-12-19, wrote: "What I meant is the functional knowledge, such VMware or CPU. The scope file seems to be part of ai-knowledge. You decide as you are the architect."

**Result:** the file sits at [`ai-knowledge/catalog/scope.yaml`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/scope.yaml), beside the catalog. It is a table of what Agent E2 answers, and holds no VMware fact (DESIGN-38).

## How the specification is written

The author, 2026-12-19, wrote: "My word does not have to go word by word. Spec-driven development is a must."

**Result:** this file, the requirements and the roadmap lines are written before any code (R-E2-039 to R-E2-044).

## The scope file as a contract

The architect proposed that the scope file is read by PCM, isvara.io and a larger program, so it is a contract between repositories, with a check that every flow has an entry and every entry names a real file. The author, 2026-12-19, wrote: "I assume this is part of your overall software architecture. I agree."

**Result:** contract C6, Agent E2 scope, with its check (DESIGN-38, R-E2-044).

## Smaller items and the draft file

The author, 2026-12-19, wrote: "You're the architect. You know better". On the draft scope file and its four open questions, for example whether "VM is down" is outside scope or thin: "show me the file at the end of the work so I will review." And: "I've replied to some. For the rest, I agree."

**Result:**
- The build writes `scope.yaml` from the draft in the project files (`plans/2026-12-19-agent-e2-scope-draft.yaml`), and keeps the draft's open questions as comments in it.
- The author reviews the file when the work is done, before the milestone goes to review (R-E2-041).
- The author agreed to the code changes and the two documents in M4, and to Agent E2 reading the scope file while it answers after release 1.0 (R-E2-043).

## vSAN, NSX and a VM that is down

The author reviewed the scope file. On the open question whether vSAN, NSX and "VM is down" are outside scope or thin, the author, 2026-12-20, wrote: "thin? You hallucinated." and "outside scope. Mark them as future roadmap".

**Result:**
- In [`scope.yaml`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/scope.yaml), vSAN and NSX move from `thin` to `outside_scope`. The `vm-down` entry stays in `outside_scope`.
- The three entries carry `roadmap: after release 1.0` (R-E2-041).
- The knowledge for the three is a line of the roadmap, section After release 1.0.

## Calling Agent E2 and copying Agent E2

The author, 2026-12-20, wrote: "My take is https://github.com/e1-rahabok/agent-e2/blob/main/ARCHITECTURE.md should be split. There is the Agent E2 architecture itself. It's covering this repository only. There is "consuming" Agent E2 and "white labelling" Agent E2. Consuming means using or taking the repository as it is. Not duplicating. Agent E2 is prominently featured. "white labelling" means taking parts of the source code only. Deep integration. Full control + full responsibility over the knowledge as it's duplicated. Agent E2 does not appear at all. Think of a better name for the above 2. PCM and Isvara do no 1. It consumes Agent E2 as a whole. 1. in PCM. This should be documented in PCM. 2. in Isvara. This should be documented in Isvara. Isvara has a "duplicate" copy of the "human-knowledge" as it needs to present them in a book. The copy in Agent E2 is for human-expert-review, while the copy in isvara is for human-learning. For other AI system that covers other knowledge, they typically want to white label. This should be a separate file. Call it "Copying Agent E2 Knowledge" or something like that."

On the architect's view and plan, the author wrote: "go. Merge"

**Result:**
- The two names are **calling Agent E2** (a caller takes Agent E2 as it is, through its service and its export, and Agent E2 is named) and **copying Agent E2** (a program takes a copy of parts of the code and the knowledge, owns them, and does not name Agent E2). "Consuming" is a VMware metric word (Memory Consumed) and "host" means the ESXi host (agent-e2's terms rule), so neither names a program that uses Agent E2.
- agent-e2's ARCHITECTURE.md covers that repository only. A new file, COPYING.md, covers copying Agent E2 (R-E2-042).
- PCM and isvara.io each document how they call Agent E2, in their own repository (R-E2-046). isvara.io's notes come through the export unchanged, at a pinned commit: Agent E2's copy is for an expert's review, isvara.io's for learning, and isvara.io edits none of them.
- [`harness/host_inputs.py`](https://github.com/e1-rahabok/agent-e2/blob/main/harness/host_inputs.py) becomes [`harness/pipeline_inputs.py`](https://github.com/e1-rahabok/agent-e2/blob/main/harness/pipeline_inputs.py), and agent-e2's text stops using "host" for a program (R-E2-045).
