# No dated author rules in rule files

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project chat:

> Why did you again fall back to "the author rule" and dates? You told me you don't need them.
> https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md is full of dated decision by the author.
>
> I prefer you to be AI and we do SDD mode. You must always in thinking mode, not mechanically takes my word as gospel. You're more than just a doer. If you need Opus or high effort, go ahead.

## What Claude made of it

- The rule stood in the [writing rules](../../writing/README.md) already ([round 8](interview-round-8.md), section Historical decision notes in documents; [no dates inside sentences](2026-12-23-no-dates-in-sentences.md)). It came back for two reasons.
- The first reason: agent-e2's rules check read the knowledge files only, and let a date in parentheses pass. The rule files were not read.
- The second reason: R-E2-061 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) told the flow standard to state the author's definition and to mark Claude's design as Claude's. The requirement now asks for plain rules.
- The rule files, the plan and the knowledge text of agent-e2 state each rule as a rule. The requirement keeps the source, and this folder keeps the words and the date.
- The rules check now reads the rule files, the templates, the plan and the knowledge text, and fails a line that says who ruled something.
- On thinking before writing: agent-e2's [CLAUDE-PROJECT.md](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md), section Working with the author, already names Claude as co-designer who challenges weak reasoning. No second rule is added.
- "If you need Opus or high effort, go ahead" is the author's word on the model for this work.
- Not in force until the pull requests that hold it have merged.
