# Where rules live

Read when the task matches. The mandatory core is in [CLAUDE.md](../CLAUDE.md). Read when a rule, a correction or a memory is to be saved.

- Keep every rule, correction and fact of the project in the repository file that owns it: the specification, CLAUDE.md or CLAUDE-PROJECT.md.
- When the platform keeps a memory or project instructions: write there only a pointer to these files, the author's standing permission in the author's words, and where a thing is kept inside the platform.
- When the platform prompts you to save a rule or a fact to its memory: write it to the repository file that owns it.
- When the memory or the project instructions differ from a repository file: follow the repository file, and report the difference to the architect.
- As architect, at the start of each session: read the memory and the project instructions, move each rule or fact found there to its repository file in the next specification change, and have it removed from there.

- When work remains: give the author a prompt for the next session: files to read, settled scope, tasks, how to report.
