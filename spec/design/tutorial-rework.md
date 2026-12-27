# Tutorial rework

The review of every chapter of the [tutorial](../../tutorial), the rules for the rewrite and the placement of the drawings. It serves [R-WS-042](../requirements/workspace.md). IDs are explained in the [glossary](../glossary.md).

The chapters had numbers when this review was written. Since 2026-12-27 they have none, and six steps lead to them (R-WS-052). The numbers below stand for the chapters in this order: The limits of small chats (1), The method, The map, Goals and scope, The interview, Constraints, assumptions, risks and dependencies (6), Requirements and acceptance criteria, Design, Seams and owners, Test plan and traceability, Checks (11), Slices and sessions, Working with the agent, Names and vocabulary, Trust in AI-written content, Case study log (16), Your first project, Signs of failure, From three roles to many agents, Making it public (20).

## Reasons for the review

The author found that the tutorial holds project history, repeats a list on its contents page, shows few drawings and still reads as generated text ([record](../author-input/interview-round-8.md), section The tutorial: pictures, no project history, plain language). A pass that fixes only the quoted lines leaves the pattern. This review reads all 20 chapters, the README and the teaching guide, and sets one rule for each fault.

## Rules for the rewrite

- **One example.** Every chapter uses the invented inventory export of the chapter Your first project: a script that writes a CSV of the virtual machines, and a dashboard that reads it. The reader sees one small system grow from map to released work.
- **No history.** A chapter holds no date, no amount of money, no count from this project's work, no quotation from the author and no story of what this project did. Chapter 16 holds the history, says so in its first lines, and no step of the method needs it.
- **Links to the real files stay.** A reader can still open this project's files as worked examples. They sit in one table in that chapter and in a line at the end of a chapter, and are no story.
- **Plain sentences.** The reader is a VMware administrator who is no developer. A sentence states a fact or gives an instruction, in the active voice, with the thing named before what it does. No sentence names a plan, a chapter or a section before saying what it holds.
- **Short.** A sentence has at most 40 words and a chapter averages at most 22. A chapter is as long as its steps need: about 20,000 words in all, down from about 48,000.
- **Pictures where they teach faster.** A drawing is drawn by [`tools/diagrams.py`](../../tools/diagrams.py), shows a mechanism, a choice or a sequence, and names nothing of this project.

## The contents page

- The page `/how-its-built` shows the six steps, each with a link to its page and to its chapters (R-WS-052).
- The cards of the steps are the one list of chapters on this page, so it has no sidebar. On every other page the sidebar lists the six steps, with the chapters of the current step.
- The page is a component of the site's code. It reads at 375 pixels as a column of steps with no sideways scroll.

## Findings and actions

| Chapter | Problem | Action |
|---|---|---|
| Start here | The nine steps and a chapter table repeat the sidebar; the intro is long | Short intro, the method drawing, the steps once, the VMware table |
| 1 Limits of small chats | Project anecdote in four places | Use the example; add the problems drawing |
| 2 The method | Decision-log story, counts, author quotes, the retired log | Drop the story; teach where each statement goes, with a drawing |
| 3 The map | Project anecdotes; a survey error table | Use the example; add a sample map drawing |
| 4 Goals and scope | Project goals, measures and quotes | Use the example; one short model of each part |
| 5 The interview | Survey counts; three project questions; analytics story | Use the example; add the three piles drawing |
| 6 Conditions | Long project lists, budget history, quotes | Use the example; add the four kinds drawing |
| 7 Requirements | A project requirement, counts, review-page history | The example requirement; add the anatomy drawing |
| 8 Design | Project designs, numbers, visitor-view and look stories | One design choice for the example; the attributes as a table |
| 9 Seams and owners | Project seams and decisions | The example's seam; add the seams drawing |
| 10 Test plan | Project plans, counts, oracle story | Levels, environments, data, entry and exit; add one drawing, the levels |
| 11 Checks | Project checks, counts, incident stories | The example check; add the check flow drawing |
| 12 Slices and sessions | Project incidents in every rule; mixed topics | The rules without stories; add slices and states drawings |
| 13 Working with the agent | Ten topics in 5,300 words; stories and quotes throughout | Cut to the setup, roles, replies, spending, models, writing; add a rules-home drawing |
| 14 Names | Renames, counts and the author's naming stories | The rules for names, with the example's names |
| 15 Trust | Project calculator story; long | Two risks and the measures; add the risks drawing |
| 16 Case log | 13,800 words of history, mixed with lessons | A short labelled log, one line a lesson, with the chapter that teaches it |
| 17 First project | Good plan; chapter opens with a generated-text paragraph | Rewrite directly; add the week drawing; keep the worked pair |
| 18 Signs of failure | Each sign carries a project story | Sign, question, prevention only |
| 19 Many agents | A project paragraph at the end | Drop it; keep the conditions and the order |
| 20 Making it public | Opens with project history; amounts of money | The rules, why and the check; add the public gate drawing |
| Teaching guide | Chapter plan is right; wording generated | Rewrite; point to the drawings |

## Placement of the drawings

| Chapter | Drawing | Shows |
|---|---|---|
| Start here | tutorial-six-steps | The six steps (R-WS-052) |
| 1 | tutorial-problems | Five problems and what fixes each |
| 2 | tutorial-routing | Where each kind of statement goes |
| 3 | tutorial-map | A sample map with today and planned apart |
| 5 | tutorial-piles | Three piles of questions; one reaches the person |
| 6 | tutorial-conditions | The question that sorts a statement into its kind |
| 7 | tutorial-requirement | The parts of a requirement |
| 9 | tutorial-seams | Parts, seams and owners |
| 10 | tutorial-levels | Test levels by cost and by what each catches |
| 11 | tutorial-check | A check reading both sides of a seam |
| 12 | tutorial-slices | A thin slice against building layer by layer |
| 12 | tutorial-states | The four states of a milestone |
| 13 | tutorial-rules-home | Where rules live and what memory holds |
| 15 | tutorial-risks | Two risks and the measure for each |
| 17 | tutorial-week | The seven days of the first project |
| 20 | tutorial-public | The audit rows before a repository goes public |

Existing drawings stay where they are: the three sessions and approval and review (13), the specification chain (10) and many agents (19).

## Checks

- [`tools/tutorial_check.py`](../../tools/tutorial_check.py) fails project history outside the case log, sentences over the length limits, the patterns of `tutorial_phrases` in [flagged-phrases.yaml](../../writing/flagged-phrases.yaml), and a marked chapter without its drawing.
- [`tools/style.py`](../../tools/style.py) and [`tools/docs.py`](../../tools/docs.py) keep checking the headings, the tables and the text under each drawing.
- QA reads every chapter as its reader; no pattern finds a slogan.

## Chapters without a drawing

Chapters 4, 8, 14, 16 and 18 hold no drawing: each is a list or a table that a picture would only repeat. The chapters that must hold a drawing are listed in `DRAWN` of [`tools/tutorial_check.py`](../../tools/tutorial_check.py), which fails a listed chapter with no image. The same file holds the length limits and reads the `tutorial_phrases` list of [`writing/flagged-phrases.yaml`](../../writing/flagged-phrases.yaml), which seeds with filler such as "from end to end", "swap in your own" and "it takes about". [`tools/docs.py`](../../tools/docs.py) runs the check on every pull request, and so does the workspace's CI.

## One example

The invented inventory export is a design choice of this rework, not a requirement of its own: it gives every chapter the same small system, so a reader learns the method and not a new subject in each chapter.
