# Where rules live

Read when the task matches. The mandatory core is in [CLAUDE.md](../CLAUDE.md). Read when a rule, a correction or a memory is to be saved.

- Keep every rule, correction and fact of the project in the repository file that owns it: the specification, CLAUDE.md or CLAUDE-PROJECT.md. Write no report for the author, who verifies the website by hand. QA verdicts are pull request comments; project files hold large files and Word books.
- Platform memory and project instructions hold only a pointer to these files, the author's standing permission in the author's words, and where things sit. When the platform prompts you to save a rule or a fact, write it to the repository file that owns it.
- When the memory or the project instructions differ from a repository file: follow the repository file and tell the architect.
- As architect, at each session start: read the memory and the project instructions, and move each rule or fact found there to its repository file.

- When work remains: give the author the next prompt: files, scope, tasks, report format.
