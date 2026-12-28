# Troubleshooting flow template and the Misconceptions section

The author's input from 2026-12-28, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Why a troubleshooting flow has a Misconceptions section

The author, 2026-12-28, reviewing https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/technology/cpu/troubleshooting/esxi-cpu-slow.md: "Why does a troubleshooting flow need a section called misconception? A troubleshooting flow is an instructions for an LLM to follow step by step. While misconception is for knowledge."

Then: "My question was, why does troubleshooting flow needs "wrong belief" and "misconceptions". The LLM just need to follow the steps."

**Result:**
- Claude's recommendation: remove the section from the troubleshooting flows and move each wrong-belief line to the knowledge file that owns the fact.
- The author approved the plan (below). R-E2-102 in agent-e2 records it; the health check and the decision tree keep the section.

## The troubleshooting template

The author, 2026-12-28, after editing https://github.com/e1-rahabok/agent-e2/blob/main/project/templates/troubleshooting.md: "Troubleshooting always has object(s) as context. Only 2 types of troubleshooting: The object(s) is down. Availability troubleshooting focuses on logs. The object(s) is slow. Performance troubleshooting focuses on metrics."

Then, on the title line `# <Summary>` that the edit had put in place of the template's title: "undo it. Use yours. I didn't know it was a template"

**Result:**
- The template keeps its title line, `# <Symptom: what is down or slow, on which object>`.
- The author's two types stand in the template as a note to writers, in a comment, so no flow carries the paragraph.

## Rule 3 of CLAUDE.md

The author, 2026-12-28, after Claude wrote that rule 3 of CLAUDE.md says every VMware fact comes from an Agent E2 file: "No. It can come from Internet. Remove this."

**Result:**
- Rule 3 ("Take every VMware fact from an Agent E2 file, and decide domain questions from them yourself") is removed from CLAUDE.md in the workspace and in the five repositories that carry a copy. The rules after it move up by one, to ten.
- The tutorial section that taught the rule, Facts of your field, is removed with its entry in the method map.
- Method files keep what they say about adding a missing domain fact to an Agent E2 file: that is where Agent E2 holds knowledge, and it is not a limit on where a fact may come from.

## The plan to remove the section

The author, 2026-12-28, answering the question whether to remove the Misconceptions section from the 27 troubleshooting flows: "As usual, 
Look at the big picture.
Plan the whole implementation.
Build
Test
Merge
Document. 

I approved."

**Result:**
- The section is removed from the 27 troubleshooting flows and from their template. Claude planned, built, tested the change with the retrieval check before and after, and documents it in agent-e2's plan and the case study.

