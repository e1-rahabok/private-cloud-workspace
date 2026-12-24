# Arrows only for a result, and dotted numbers, in the flows

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project thread on the flow format, about the chart of VM CPU slow:

> Something is not right about the arrow. It gives the impression of "it causes", when in reality some of them are merely sequence.
>
> For example, Limit has nothing to do with Host Utilization.
>
> Obviously, when AI checks, it can check in parallel. It's not human who only has 1 brain and think sequentially.
>
> Think of a solution. How should we approach this? We have the diagram for E1 to review, and we have the text description. I attached an example, which does not use number. I don't know if this suits Agent E2 better.

The author, answering Claude's proposal of boxes of parallel checks with numbers and letters (2a to 2d, then 3):

> Option A can cause a problem. Say both 2a and 2d has a follow up, but not 2b and 2c. Do we call it 3a and 3b, or 3a and 3d? Or we have dotted number, such as 2.1 and 2.4, which will have 2.1.1 and 2.4.1?
>
> Thoughts?

> The problem it the numbers can end up long, such as 2.4.1.1.3.5

The author, answering Claude's recommendation of dotted numbers with three parts at most:

> using dotted seems logical. Capping is not. Any issue with Agent 2 if it ends up long, for whatever reason? Obviously we should flag it and prevent it. I am asking as I want the method to be foolproof.

The author, after Claude's answer on long numbers and the plan to show VM CPU slow first:

> I'm good. Go fix all levels

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-081 to R-E2-085.
- An arrow means one thing: a result leads to another step or to another flow. The result is written on the arrow. Steps that do not depend on each other stand in one box with no arrow between them.
- The steps have dotted numbers. The first number is the phase. A follow-up adds one part to the number of the step that opens it, so 2.1 and 2.4 have the follow-ups 2.1.1 and 2.4.1, and 2.2 and 2.3 leave no gap.
- The length of a number has no limit. The rules check flags a number of four or more parts and does not fail it, so that the writer looks again.
- "Any issue with Agent 2 if it ends up long": two issues were found. The code read "step 2.4.1" as "step 2" and gave no error. The model lost track of follow-ups of follow-ups when the text gave only the number. In a test on Gemma 4 31B with made-up flows of seven levels, it named the right steps in 3 of 24 runs with the number only, in 14 with the condition written out, and in 19 when it also went step by step. The length alone did no harm: 80 of 80.
- "I want the method to be foolproof" is read as: the code reads a number of any length, a follow-up without its written condition fails the rules check, and Agent E2 goes step by step before it answers.
- "All levels" is read as every troubleshooting flow of Level 2 and Level 3, in batches with VM CPU slow first, and no wait for a review between them. The Level 0 and Level 1 charts show questions and relationships. They are read against the meaning of an arrow and get no step numbers.
- isvara.io is not touched.
