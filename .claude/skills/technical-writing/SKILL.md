---
name: technical-writing
description: Use before writing or rewriting any text of these repositories that a person or a model reads. Picks one of three voices (personal, technical for people, technical for a model) and gives its rules, bad examples and the reader test.
---

# Technical writing

Rules for the text of the five repositories, in three voices. The rules for every document, such as headings, links and tables, stay in [writing/README.md](../../../writing/README.md).

## The choice of voice

| Text | Voice | Example |
|---|---|---|
| A chapter that explains an idea to a person | Voice A: personal | Build Your AI chapters |
| Technical text for a person | Voice B: technical, for people | The root documents of a repository, a flow, an install guide |
| Knowledge that a model gets in pieces | Voice C: technical, for a model | The metric and concept files in agent-e2's [`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge) |

- The Book is the author's own text. Never edit it. It is the example for Voice A.
- One text has one voice. When a flow needs an idea explained, link the file that explains it.
- A flow has two readers: the author checks it, and the model follows it. It takes Voice B, and each step also meets the rules of Voice C.
- Voice B and Voice C use the same words. They differ in shape, because a person reads a document from top to bottom and a model gets one piece of it.

## The cause of generated text

Most bad drafts are too short, and the reader has to guess the rest. The writer cuts the subject, the reason and the example to meet a word limit. Each sentence is then correct, and the paragraph says nothing.

- Decide what the reader must know or do after the paragraph. Write that first.
- Give each rule its reason in the same paragraph.
- When a limit does not fit the content, cut a whole idea. Never cut the words that connect two ideas.
- Rewrite from the facts. An edit of a bad sentence keeps its bad structure.
- A rewrite changes no fact: no number, condition, name, link or "can" is lost, and none is added.

## Bad patterns

Most of the bad lines come from one chapter about a slow car.

- **An idea does the work of a person**
  - Bad: A measurement puts a number on the problem.
  - Better: Drive the car and read the speed. It reaches 60 km/h, and last month it reached 100.
- **A rule without its reason**
  - Bad: A change never starts a flow.
  - Better: Do not start with last week's repair. You do not know yet what is slow, so you cannot tell if the repair matters.
- **A category in place of the things**
  - Bad: The same for every kind of thing.
  - Better: End every flow with the same two searches: the other recent changes, then the known faults of that model.
- **A term that nobody explained**
  - Bad: Changes and logs of known effect.
  - Better: Then read the repairs that you know can slow a car, such as a new gearbox.
- **A command without its object**
  - Bad: Read them in parallel.
  - Better: Read the speed, the fuel use and the engine temperature. The order does not matter.
- **A label, then a fragment**
  - Bad: Closing: the same for all.
  - Better: Write a sentence with a subject and a verb.
- **A figure of speech for a relation**
  - Bad: The counter pulls the score down.
  - Better: The score is low because CPU Ready is high.
- **"It" or "this" with two possible meanings**
  - Bad: It opens the engine flow.
  - Better: The step called Engine opens the engine flow.
- **A row of sentences with the same length**
  - Bad: Five sentences of six words.
  - Better: Join the ones that belong together with because, so, but or then.

## Groups and their members

This rule holds in all three voices. The author explains by grouping: the things that belong together stand together, and the difference between them is plain. The author's own example is the message that named these voices:

> Voice A: Personal. E1's explaining to you.
> Voice B: Technical. For Human.
> Voice C: Technical. For LLM.

- Put things in one group only when they answer the same question. Here the question is who speaks, and to whom.
- Give each member one line, in the same order of parts. The reader then compares the lines and sees what differs.
- Say the difference in the line itself. B and C are both technical, and the reader is what separates them.
- When two members read the same, merge them, or find the difference and write it.

## Voice A: personal

It sounds like the author explaining something to you across a table. Read [Part 1](https://github.com/e1-rahabok/isvara/blob/main/build/website/book/books/part-1.md) before you write, for example Purpose-Driven Architecture, Service Level Agreement, and Cost versus Price.

1. Open with a question or a claim that the reader has an opinion on. The Book: "When you architect your private cloud, what goals do you have in mind?"
2. Say what the question does not cover, when readers often mix up the two. The Book: "I don't mean the design considerations, such as availability and performance best practices."
3. State the common wrong belief as people say it. Then say that it is wrong, and why. The Book: "Do you agree with the above? If you do, you're mixing cost and price."
4. Work one example with real quantities, from start to end. The Book computes an availability of 99.58% from 3 hours of downtime in 720 hours.
5. Give a plain verdict. The Book: "It is correct for availability. It is not correct for performance."
6. Talk to one reader as "you". Contractions are fine. Use "I" only in the author's own text.
7. Use one word for one meaning. The Book: "1 English word shall give 1 meaning, regardless of the perspective."
8. Mix sentence lengths. The limit is 25 words. A three-word sentence works after a long one.
9. Stay on one example through the chapter.
10. Never invent an experience, a customer or a number for the author. An invented example is an everyday one, such as a car, and a reader can see that.

## Voice B: technical, for people

It follows ASD-STE100 Simplified Technical English, issue 9. The number of the STE rule is in brackets. STE has two kinds of text, and so has this voice: a procedure tells the reader what to do, and a description tells the reader how something is or works.

### Procedure

1. Start each step with its name and its object type: "2. Limit (VirtualMachine)." Then write one bullet for each instruction, result or reason.
2. Write one instruction in each sentence [5.2]. Start it with the verb [5.3]: "Read the CPU Limit in the VM settings."
3. Write at most 20 words in an instruction [5.1] and 25 in a reason [6.3]. Text in parentheses counts as one word [8.5].
4. Put the condition first, then a comma, then the instruction or the finding [5.4]: "If VM CPU Ready is not green, → step 2."
5. Give every result that the reader can get its own line. The reader must never ask what to do next.
6. Name the object and the metric in full, each time: "VM CPU Ready" [1.11, 9.4]. Do not write "it", "this counter" or "Ready".
7. Use the same verb for the same action in all flows [9.4]:

| Verb | Action |
|---|---|
| Read | Get the value of a metric or a setting |
| Compare | Put a value next to a limit or another value |
| Search | Look for an entry in events, tasks, logs or articles |
| Open | Go to another flow |
| Stop | End the flow |

8. Use the active voice [3.6] and the simple present [3.2]. Write "can" for a possibility. Do not write may, might, could or should.
9. Write whole sentences, with their articles [4.2, 4.5]. Do not use contractions or semicolons [4.2, 8.1].
10. Write at most three nouns in a row, unless it is the name of a metric or a product [2.1].
11. Put the reason after the instruction, in a sentence that starts with "Reason:". Give no instruction in it [5.5].
12. Leave out the author, the story and the opinion.

### Description

1. Write about one topic in each paragraph [6.4], and say in its first sentence what the paragraph is about.
2. Write at most 25 words in a sentence [6.3] and at most six sentences in a paragraph [6.6].
3. Give the reason in the same paragraph as the fact.
4. Use paragraphs for an explanation, and a list only for items of the same kind. A page of bullets loses the words that connect one idea to the next.
5. Introduce a term before you use it, and use the same term after that [1.11].
6. Rules 6, 8, 9, 10 and 12 of the procedure apply here too.

### Limits of this voice

- The names of metrics, settings, events and products come from agent-e2's [glossary](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/glossary.md) and stay as they are. STE calls them technical nouns [1.5, 1.8].
- Search, open and compare are used as computer verbs [1.12]. The 900-word STE dictionary is not checked word by word, so do not call a text STE compliant.
- "→ step 3" and "→" before a flow link are read by code. Keep them.

An example, first as it was and then as a procedure:

> Limit (VirtualMachine). A limit caps CPU Usage (MHz), so Usage flat at or near the Limit in the Ready window → the limit caused Ready.

> 2. Limit (VirtualMachine).
>    - Read the CPU Limit in the VM settings.
>    - Compare VM CPU Usage (MHz) with the CPU Limit, for the time when VM CPU Ready was high.
>    - If VM CPU Usage stays at or near the CPU Limit, the limit is the cause.
>    - Reason: VM CPU Ready includes the time that a limit holds the VM back.

## Voice C: technical, for a model

The harness cuts a knowledge file at its headings and gives the model some of the pieces. The model does not see the page, so the order of the page cannot explain anything. The rules are in agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md), section Editing a knowledge file, and this skill does not repeat them all. The ones that make it differ from Voice B:

1. Each bullet makes sense alone. Write the name of the object and the metric again in each bullet. A person finds that repetitive, and a model needs it.
2. Use the fixed section names of the file's template, because code reads them.
3. Write no introduction, transition or summary. They take up the model's context and state no fact.
4. Write a misconception in the words that users type, because search finds it by those words.

## The reader test

Run it on every new or rewritten chapter and flow, before the merge.

1. Give the text to a fresh reader: a person or a model session that has seen neither the request nor the sources.
2. The reader writes one sentence for each paragraph or step: what it tells me to do or to believe. The reader marks each line that needs a guess.
3. Compare each sentence with the fact that the writer meant.
4. A wrong sentence or a guess fails the paragraph. Rewrite it from the facts, and give it to another fresh reader.
5. For a rewrite, compare the numbers, names, links and branches of both versions. A difference fails.

## Sources

- [ASD-STE100](https://www.asd-ste100.org/), issue 9, 15 January 2025. ASD owns the copyright and gives the document free of charge on request. Its text must not be copied or passed on, so this file states the rules in its own words and gives their numbers.
- [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/procedures-instructions/writing-step-by-step-instructions): one instruction in each step, and the place before the action.
- [Google developer documentation style guide](https://developers.google.com/style/procedures): the goal before the action, and one action in each step.
- [Plain language guide](https://digital.gov/guides/plain-language) of the United States government, which replaced plainlanguage.gov: write for one reader, and test the text with readers.
