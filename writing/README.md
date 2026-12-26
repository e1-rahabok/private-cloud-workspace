# Writing rules

The general writing rules of every repository of Private Cloud Manager, held once, here (R-WS-006 in [workspace.md](../spec/requirements/workspace.md); DESIGN-7 in the [system design](../spec/design/system.md)). They apply to documents, commit messages and pull request text.

## The files

- This file: the rules for every document.
- [voices.md](voices.md): how a text for a person sounds. Read it before you write or rewrite one (R-WS-050 in [workspace.md](../spec/requirements/workspace.md)).
- agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md): the rules that only a text for a model needs. Agent E2 is the only repository that has such text.

## Kinds of document

- Documents for people: plain prose for a reader on GitHub.
- Rule files: CLAUDE.md, CLAUDE-PROJECT.md, requirement files and templates. The author and Claude both read them, and each reads the whole file. One rule for each bullet, the trigger before the action, exact names. A requirement title may state a claim, as it states a behaviour.
- Knowledge files: agent-e2's [`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge), written for a model.
- Records kept as they were said, such as the interview's answers, are not rewritten.
- Pages a person reads inside a product, such as a website, are documents for people. They also hold no internal ID, code name or milestone number. isvara's build is to check its pages against the lists of [flagged-phrases.yaml](flagged-phrases.yaml) (R-WS-039); QA reads the pages of PCM's public demo as their reader.

## Rules for every document

- One fact per bullet or table row, so a mistake sits on one line.
- One word for one meaning: the same thing has the same name in every text. Name a metric with its object, such as "VM CPU Ready".
- One paragraph is one source line. GitHub joins wrapped lines into one sentence.
- Plain words and short sentences that state the fact itself: no filler, no praise, no hedging, no summary lines.
- No adjective where a number or a mechanism can stand. Name the thing before saying what it does: verbs such as covers, serves and uses with nothing named read as generated text.
- Full sentences. No slogans, no aphorism in place of the mechanism, no "X, not Y" where a plain statement says it. Judge a line with the lines around it.
- Quotation marks only for verbatim text.
- A document states the rule and does not say who ruled it or when. No "the author decided on <date>", "said", "ordered" or "approved on <date>", and no dated quote of a ruling, and no date used as a source label inside a sentence ("The author's drawing of 2026-12-23 sets two times." becomes "The drawing sets two times."). Neither the reader nor the model needs the date. The ruling, word for word with its date, lives in [spec/author-input/](../spec/author-input); a requirement names it by its ID in its Source line. Dated records keep their dates: author input, answered questions, a decision log, QA reports, and vendor document revisions.
- No tagline: a short line that sets one counted group beside another, such as "Six parts, one body of knowledge", "Many questions, one answer" or "One book. Three paths.", and no two verbs joined by "&" or chained with arrows ("Measure & operate"), reads as a poster. Write the fact: what the thing is, what it holds or what the reader does with it.
- A page for a visitor says what the visitor gets. It holds no credential of its author: no years of experience, no list of works, no praise of what the author built.
- Every file reference is a link, and every ID is given its meaning or a glossary link on first use.
- The flagged phrases of generated text, each with its plain replacement: [flagged-phrases.yaml](flagged-phrases.yaml).

## Rules for headings, tables and labels

The rules for titles, headings and tables hold for documents for people and for knowledge files. Rule files are exempt. The exceptions for knowledge files are in agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md).

- Titles and headings are noun phrases that name the topic, as in a reference book: "Sub-metric formulas" names a topic, where "How each sub-metric is calculated" asks a question.
- No questions, no openers How, Why, What, When, Where, Which or Who, no commands and no claims in a heading. A claim is a fact: it goes in a bullet under the heading.
- Agent E2 is named as the assistant that answers a visitor's question, and nowhere as the speaker of content. No heading, label or sentence says that Agent E2 says, thinks, knows, recommends or advises; a source is a link titled by the file (E1, 2026-12-03, R-CONTENT-027 in isvara). The phrases are the list `speaker_phrases` in [flagged-phrases.yaml](flagged-phrases.yaml), read by isvara's `check:agent-labels` in the page code and in the built pages.
- A title or heading says something that matters to the reader. It holds no count of pages, parts, steps or stages ("The guide in nine pages").
- A section that is part of another stands under it, one heading level lower. Two sections share a level only when neither belongs to the other.
- At most 8 words in a title and 9 in a heading; words in parentheses do not count.
- A colour in a drawing has one meaning, the same in every drawing of a set, and each drawing has a key that gives it. A part with none of the meanings is grey. Two parts share a colour only when they share its meaning.
- What a drawing can show stands in a drawing: an order, a loop, a choice, a before and after. The text beside it adds the reason and does not repeat it.
- Tables have short cells, about 12 words and at most 16, and at most 4 columns when cells hold text; a table of numbers can have more. A row with a long explanation becomes one bullet block: a bold item, one sub-bullet per field.

## The check

- [tools/style.py](../tools/style.py) checks the flagged phrases in every document, and the headings and tables in documents for people. With `--repo` it checks a child repository's clone.
- [isvara's check:page-taglines](https://github.com/e1-rahabok/isvara/blob/main/qa/check-page-taglines.mjs) reads the tagline rule and the phrase lists on every built page outside the Book's text, and fails the build with the page and the line.
- agent-e2's [rules check](https://github.com/e1-rahabok/agent-e2/blob/main/project/tools/rules_check.py) reads the rule on who ruled it or when, in its rule files, templates, plan and knowledge files. In the plan, a date that is not a ruling's passes.
- What no pattern finds, slogans, "X, not Y", hedging and praise, is left to review: read each changed line with the lines around it.
