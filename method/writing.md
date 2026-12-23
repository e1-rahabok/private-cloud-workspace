# Writing

Core: [CLAUDE.md](../CLAUDE.md). Read before writing text.

- Rule files: CLAUDE.md, CLAUDE-PROJECT.md and the requirement files. One rule or fact per bullet, trigger before action, exact names, no history.
- All other documents, commit messages and pull request text: follow the writing rules named in CLAUDE-PROJECT.md. Reread each changed line for slogans and "X, not Y".
- Text a person reads (a page, a message, a report to the author) uses only words that reader was given.
- It holds no ID, code name, milestone number or abbreviation that the reader was not given on the page.
- It explains each term where it first appears.
- It holds no slogan and no sentence about the text itself.
- Before it goes out: read it once as that reader, and rewrite each line the reader could not follow (author's record: [round 8](../spec/author-input/interview-round-8.md), section Quotes moved out of the rule files).
- A new ID prefix, term or heading must be guessable from itself and overlap no existing one. When a name stops being true: rename it in every file.

## In this project

- Before writing a chapter, a flow or a document: read [writing/voices.md](../writing/voices.md), choose the voice, and run its reader test before the merge (R-WS-050).
- Writing rules: [writing/README.md](../writing/README.md) and its list [writing/flagged-phrases.yaml](../writing/flagged-phrases.yaml), checked by [tools/style.py](../tools/style.py) (DESIGN-7, R-WS-006). Text for a model, only in agent-e2: its [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md).
- Rule files also include the child repositories' CLAUDE.md files and [`tutorial/templates`](../tutorial/templates).
