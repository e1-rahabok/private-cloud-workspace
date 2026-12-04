# Git and merging

Read when the task matches. The mandatory core is in [CLAUDE.md](../CLAUDE.md). Read before a branch, a pull request or a merge.

## Method

- One branch and one pull request per change. Mark finished ROADMAP lines with their pull request. Never push to a default branch.
- Never merge while checks are pending or failing. Never merge a build before QA has passed it.
- Put a warning at the top of the pull request and the report when a contract's shape changes, a design choice or requirement is reversed, or files are deleted.
- Wait for the author before deleting data. Never print, log or commit a credential.

## Several repositories

- This workspace holds requirements only for contracts between repositories, their checks and its own tools (DESIGN-4). Everything else goes in the repository that implements it.
- A question or outcome that binds several repositories goes in this workspace; one inside a repository goes in that repository.
- Across repositories: the same branch name in each, and each pull request links the others. The cross-repo checks of each pull request use the same-named branch of a sibling in place of its main (R-WS-024), so no pull request waits for another to merge before it can pass.
- When a change spans several repositories and a check cannot pass until a sibling changes: put the same branch name in the sibling. Never loosen the check, and never add a clause that exits 0 for a missing part.
- A change to a workflow that every repository calls, such as [cross-repo.yml](../.github/workflows/cross-repo.yml): merge it first, in a pull request of its own, because the callers read it at `main`.
- Merge in ownership order: agent-e2, PCM-Adapter, private-cloud-manager, isvara.
- Merge your own pull request once its checks have reported and passed. Never ask the author to merge, to look at a branch or to delete one (brief, section Users). The author approved merging on 2026-11-25 and, on 2026-11-28, said to merge without asking.
- When the pull request holds a build: merge it only after QA's pass as well ([quality-assurance.md](quality-assurance.md)).
- The author edits files on `main` directly, without notice. Before the last push of a session: fetch `main` and merge it.
- The author reviews the five repositories together, on `main`.
- When the session's permission mode blocks a merge: tell the coordinator, and leave the pull request open. The author's approval stands and needs no repeat.
- Put a major-change warning also when more than one child repository changes.
- When a Dependabot pull request's checks have passed: merge it as your own (DESIGN-25).
- A session never deletes a branch and never asks the author to: each repository's branch cleanup workflow does it. The author reads only `main`.
- When a workflow writes a branch of its own, such as PCM-Adapter's `badges`: add it to `keep` in that repository's [`.github/workflows/branch-cleanup.yml`](../.github/workflows/branch-cleanup.yml).
- Branches are Claude's own work. Never ask the author to keep, delete or judge one: a branch that is not ahead of `main`, or whose pull request is closed, goes by the cleanup workflow (author's record: [round 8](../spec/author-input/interview-round-8.md), section Branches are Claude's responsibility).
- Open the pull request of every branch you push, in the same turn, a test branch included. When the work ends without a merge, close the pull request with a comment: the cleanup then deletes the branch, and the closed pull request holds the commits (R-WS-043; author's record: [round 8](../spec/author-input/interview-round-8.md), section Branches left behind by closed pull requests and test branches). The cleanup run fails and names a branch ahead of `main` that has no pull request after a day; open its pull request.
- When a pull request left open by an earlier session is overtaken by `main`: close it with a comment that links where its content is now, and keep its branch. When it holds content the specification lacks: list it for the author.
