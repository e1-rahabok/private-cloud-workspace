# Build Your AI: a section for codifying knowledge

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The request

The author, 2026-12-21, in the project thread, wrote: "On the Isvara homepage, I think this neuro-symbolic expert system, how to build one, the tutorial of how to convert from human knowledge to AI knowledge while providing mechanism for human expert to review and average human to consume. It should be more prominent on isvara.io. What do you think? Would it benefit other people who wants to learn how to codify knowledge, experience using neuro-symbolic codes, logic, and LLM so that they can run it locally with smaller LLM? We learned that there are 3 folder structure: AI human review, normal human consumption, and one only for AI LLM. What do you think? If you think it's a good idea, design so it fits into isvara website."

**Result:** Claude's opinion was yes, as a section one level below the hero. The design and mockup are in the project files, `designs/2026-12-21-codify-section/`.

## The places of knowledge

The author, 2026-12-21, wrote: "No, the 3 folders are: AI knowledge. Human knowledge is for reviews because that is with Agent E2 repository. The one for human is actually at Isvara repository, the HTML pages of Isvara, which is taken from the Microsoft Word and Excel with little transformation. Project sources are for knowledge extraction. It's an input not output. Does it make sense?"

**Result:**
- AI knowledge ([`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge) of agent-e2): read only by the model.
- Human knowledge ([`human-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/human-knowledge) of agent-e2): the expert's review copy.
- The learner's copy: the HTML pages of the isvara repository, made from the author's Word and Excel files with little change.
- Project sources ([`project/sources/`](https://github.com/e1-rahabok/agent-e2/tree/main/project/sources)): the input to extraction, never an output.
- Written into R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md).

## The layout and the address

The author, 2026-12-21, wrote: "On the website layout, you decide. It should open its own page so you have full screen. Maybe a short URL like isvara.io/Build-Your-AI so I can share it around"

**Result:**
- The section is a page of its own at `/build-your-ai`, at the full width of the screen. `/Build-Your-AI` and `/codify` redirect to it.
- A header entry "Build Your AI" after Tools, and a band on the home page between the application cards and Tools (R-SITE-026 in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md)).
- The author's word covers the section and the header entry. Not in force until built, checked by QA and merged.

## Pages and length

The author, 2026-12-21, wrote: "10 chapters? You meant 10 page? I assume you'll use infographics as human no longer enjoy reading long texts. Make sentences short."

**Result:**
- Yes: each chapter is one page.
- Each page is led by one infographic, with at most 150 words of text and sentences of at most 15 words (R-CONTENT-033, T-CONTENT-033e in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md)).
- Not in force until built, checked by QA and merged.

## No Book in the picture: the input is messy files

The author, 2026-12-21, wrote: "No need the book. Reason is most Human Expert are not authors. Their knowledge does not reside on a book. They have messy files. It's classic GIGO problem."

**Result:**
- The home band's picture and the page's picture hold three boxes: Messy files, Knowledge for the model, Review copy. The Book is not shown.
- The tutorial's chapter on the input is about cleaning messy files into a clean source note, because bad input gives bad output.
- Written into R-SITE-026 and R-CONTENT-033 in isvara's [site.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/site.md) and [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md). Not in force until built, checked by QA and merged.

## Voice and result table

The author, 2026-12-21, reviewed the built page and wrote: "Make the sentences more personal and direct. Instead of 3rd person, talk to "you". An example is "Codify your expertise and experience. Part of your personal branding. Make your presence felt in the age of Agentic AI by building your own agent". Something like that.

The column margin is not needed as it's duplicate. Replace with a sentence.
Fix the AI-Speak and verbosity."

**Result:**
- The page and the ten chapters speak to the reader as "you".
- The result table has three columns: Model, Setup, Final score. One sentence under it gives the margin.
- The wording is shortened and the flagged phrases of generated text are removed.
- Written into R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md) and the page's requirement file. Not in force until built, checked by QA and merged.

## Headings, result section and hosting sentence

The author, 2026-12-21, reviewed the built page with a screenshot and wrote: "See attached. The overall heading structure is bad. It's unclear which one is heading 1, as it's too small.

The paragraph "Codify your expertise and experience...." is wrapped too early.

The section "The result" has wrong meaning. It's an example of what is possible, not a guarantee. Rephrase the entire section.

Sentence like "Today the model runs through a hosted gateway. Your own GPU is the design target after release 1.0." is irrelevant. Nothing to do with what the readers want to achieve. The readers are not building isvara, or even VMware."

**Result:**
- The page's title is the largest text, and each section heading is a clear second level.
- The introduction runs at a wide measure.
- The result section presents the benchmark as one example of what is possible.
- No sentence on the page or in a chapter says where isvara's model runs or what the design target is. A reader builds their own agent, in any field.
- Written into R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md). Not in force until built, checked by QA and merged.

## Design and writing of the whole page

The author, 2026-12-21, wrote: "Overall it's badly designed and badly written. Maybe you want to try Opus?"

**Result:**
- The thread moved to Opus 5.5 on this word.
- The page opens with who it is for, a button to start the tutorial and a card with one example result.
- The result is a bar chart of each open model alone and inside Agent E2, against the frontier model as a dashed line. The table stays, folded under the chart, for readers who cannot see it.
- The ten steps are grouped in four phases, each step with one line on what it teaches.
- The examples are labelled by what each form holds, and the page says the forms work in any field.
- The ten chapters are rewritten from the reader's goal, in fuller sentences of at most 15 words.
- Written into R-CONTENT-033 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md) and the page's requirement file. Not in force until built, checked by QA and merged.
