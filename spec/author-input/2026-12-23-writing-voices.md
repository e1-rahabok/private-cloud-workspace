# The voices of technical writing

The author's input from 2026-12-23, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The complaint and the question

The author, 2026-12-23, in the project chat:

> # AI-Speak and LLM-lese:
>
> An example:
>
> A flow is the order of checks for one thing, such as a slow car. It has three parts.
>
> * Problem: read the measurements first. Use one step for each measurement. Read them in parallel.
> * Cause: find what explains the numbers. Start with the warnings. Then check settings, then changes and logs of known effect.
> * Closing: the same for every kind of thing. Search all other changes and logs, then known faults.
>
> A step can open the flow of one part. The slow car flow has a step called engine. It opens the engine flow.
> A change never starts a flow. A measurement puts a number on the problem.
>
> # Analysis
> Do you agree? If yes, how do you fix it since you've tried it multiple times already. Probably 10x in the last few months. Can you acquire a Technical Manual skills first before making yet another attempt? Do you need Opus or Fable? Do you need high effort?
> Don't start first. Answer the question first.

## The voice of the Book

The author, 2026-12-23, answering Claude's request for paragraphs that the author considers good:

> The examples are in my book itself.  I made it personal, as technical manual tends to be dry and boring.  I made it sound like E1 himself is explaining face to face.
>
> An example is "When you architect your private cloud, what goals do you have in mind? I don’t mean the design considerations, such as availability and performance best practices. I mean the business results that your architecture has to deliver, viewed from the people who paid for the system, and by the people who will pay for the service. Set aside your opinion on the goal, as you neither pay for it nor use it."

The author then gave two more examples from the Book, "Cost and Price" and "SLA". They are the sections Cost versus Price and Service Level Agreement of [Part 1](https://github.com/e1-rahabok/isvara/blob/main/build/website/book/books/part-1.md).

## The flow files are no conversation

Claude had written that the author's personal voice fits the Book and does not fit the flow files. The author, 2026-12-23:

> I agree. I only cited from Part 1 of the book, which cover concepts. The flow flies should not be a conversation. It's closer to a step by step technical guide. Thoughts?

## The order to apply and to merge

The author, 2026-12-23, in the project thread:

> Go. Apply to the "Build Your AI" for Voice A and Performance troubleshooting flow for Voice B.
> Start a thread with Opus High effort if you need too. I'm good with Sonnet or Opus.

The author, 2026-12-23, one minute later in the same thread:

> and go ahead merge it, as it's just writing style and not VMware domain knowledge.

## Text for people and text for a model

Claude had put agent-e2's root documents and its [`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge) files under one reference voice. The author, 2026-12-23, in the project chat:

> Why do you think a documentation for human and for LLM should be written with the same English language style?

Claude had then described the root documents as "plain explanatory prose", with procedures in strict Simplified Technical English. The author, 2026-12-23, one minute later:

> Isn't this Voice B? If not, what's the difference?

The author, 2026-12-23, two minutes later:

> Voice A: Personal. E1's explaining to you.
> Voice B: Technical. For Human.
> Voice C: Technical. For LLM.
>
> BTW, above is also a good example of how E1 explains. I tend to organise information so they are grouped logically, yet the distinction between members are clear.

## The home of the voices

The author, 2026-12-23, in the project thread:

> Where do you think you should document these voices? I think https://github.com/e1-rahabok/private-cloud-workspace/tree/main/writing makes sense

**Result:**
- The voices moved from a skill to [writing/voices.md](../../writing/voices.md). The section below changes where Voice C stands.
- The voices are three (R-WS-050 in [workspace.md](../requirements/workspace.md)). Voice A is for chapters that explain an idea. Voice B is for technical text that a person reads, and has the two kinds of text that Simplified Technical English has: procedure and description. Voice C is for knowledge that a model gets in pieces.
- The file has a section on groups and their members, with the author's message as its example.
- Claude's reading for the flows: the author reviews them and the model follows them, so a flow takes Voice B, and each step also makes sense alone, as Voice C needs.
- The first version had a reference voice for people and model together. It is gone.
- No document of agent-e2 other than the flows is rewritten for this.
- The Build Your AI chapters take Voice A (R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md)).
- The performance troubleshooting flows of Agent E2 take Voice B (R-E2-065 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md)).
- Claude's reading of the merge order: it covers the skill, the chapters and the flows, and no review by the author stands before the merge. It covers wording only. A fact, a threshold or the order of a flow does not change under it.
- Claude's design, for the author to correct: a chapter of Build Your AI has at most 250 words and sentences of at most 25 words. The earlier limits of 150 and 15 words were Claude's too, and they forced out the reasons and the examples. The author's wish for short sentences and pictures (2026-12-21) stands.
- Not in force until the pull requests that hold it have merged.

## No duplicate, and no skill

The author, 2026-12-23, in the project thread:

> Review these 2:
> https://github.com/e1-rahabok/private-cloud-workspace/blob/main/writing/voices.md
> https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md
>
> Ensure they do not duplicate.
> Agent E2 is the only repo with markdown files for LLM. All other repositories do not need as they only serve human readers.
>
> Why do we even need this https://github.com/e1-rahabok/private-cloud-workspace/tree/main/.claude/skills/technical-writing? Isn't https://github.com/e1-rahabok/private-cloud-workspace/tree/main/.claude enough and better?

**Result:**
- [writing/voices.md](../../writing/voices.md) holds Voice A and Voice B. Voice C is only in agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md). A rule for every text is in [writing/README.md](../../writing/README.md).
- The skill folder is removed. It only pointed to the voices, and the task file [method/writing.md](../../method/writing.md) now does that. CLAUDE.md names the task file.
- Claude's reading: CLAUDE.md, CLAUDE-PROJECT.md and the requirement files keep their form, one rule for each bullet. The author and Claude both read them whole, so they are no text for a model in pieces.

## The cause of the duplicate

The author, 2026-12-23, in the project thread, after Claude had confirmed the duplicate and the skill folder that was not needed:

> you were on Opus High effort. Anything I could have done to avoid the mistake?

**Result:**
- The cause was Claude's: it wrote the rules for text for a model without removing the copy, and no check looked for a rule that stands twice.
- [where-rules-live.md](../../method/where-rules-live.md) asks for a search before a rule is written, and [quality-assurance.md](../../method/quality-assurance.md) fails a rule that stands in two files.
