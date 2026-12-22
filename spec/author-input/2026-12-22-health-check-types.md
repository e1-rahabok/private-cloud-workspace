# Two types of health check

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Question and answer

Claude asked the author, in the project thread: "Should Agent E2 change to one daily health check, with weekly and monthly as separate reviews? Today health-check.md says on request, weekly and monthly, and proactive-operations.md says twice a day."

The author, 2026-12-22, in the project thread: "There are 2 types of health check:
1. By system. This is daily, not weekly.
2. By human. This is done by each VMware System Admin. Ideally 2x a day, at the start of the working day, and before leaving office. Human adds weekly, monthly cadence."

## How this relates to the earlier answer

The same day the author wrote, in [the Level 0 record](2026-12-22-level-0-health-check.md): "There is only 1 Health Check. It's done daily, not on-demand and not weekly. So it's a periodic, predictable, snapshot of the environment." The later answer refines the earlier one. It does not overwrite it:
- The daily snapshot is the health check by the system. The earlier text read as the whole health check; the later text adds the second type, by a human.
- "Not on-demand" and "not weekly" stay for the check by the system.

## Result

- Not done yet: Agent E2's [health-check.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/health-check.md) and [proactive-operations.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/proactive-operations.md) do not state the two types yet. Their older lines on "on request" and on twice a day for the system's check are not changed. A pull request will change them to the author's words. Until it merges, nothing here is in force.
- In that change, Claude's readings are marked as such, pending the author.
- Open for the author: health-check.md also lists "on request (before a change, after a migration, on an estate seen for the first time)". The author's words say not on-demand. Claude will mark that line as a question in the same change, and will not delete it.
- Level 0 stays concept only (the author, 2026-12-22: "Level 0 is just concept."); this answer changes nothing in it.
- No requirement of this workspace changes. The review times of the cadence drawing (R-DIAGRAM-003) are unchanged.
