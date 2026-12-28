# Where rules live

Core: [CLAUDE.md](../CLAUDE.md). Read when a rule, a correction or a memory is to be saved.

- Keep every rule, correction and fact of the project in the repository file that owns it: the specification, CLAUDE.md or CLAUDE-PROJECT.md. Write no report for the author. QA verdicts are PR comments; project files hold large files and Word books.
- Before writing a rule, a rule file or a skill: search every repository for the rule. Change or link what exists.
- Platform memory and project instructions hold only a pointer to these files, the repositories' names, the author's standing permission in the author's words or the ID of the message that gave it, and where things sit.
- A memory line of that kind is a pointer: QA does not flag it.
- When the memory or the project instructions differ from a repository file: follow the repository file and tell the architect.
- As architect, at each session start: read the memory and the project instructions, and move each rule or fact found there to its repository file.

- When work remains: give the author the next prompt: files, scope, tasks, report format.
