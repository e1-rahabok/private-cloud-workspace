# Merging documentation-only pull requests

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Documentation-only pull requests merge without asking

The author, 2026-12-21, in a QA thread, about pull requests that change documentation only, after their checks passed: "always merge as it's just documentation changes".

**Result:**
- A pull request that changes documentation only is merged by Claude once its checks have reported and passed. Claude does not ask the author, and does not wait for a QA pass.
- Documentation means Markdown pages and reports that no build, test or tool reads as input. A pull request that also changes code, a workflow, a tool, a test, a contract, a requirement or a generated file is not documentation only, and keeps the existing process.
- The rule is in [git-and-merging.md](../../method/git-and-merging.md), section Method.
- Not in force until the pull request merges.
