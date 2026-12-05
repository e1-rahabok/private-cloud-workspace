# The new site for your side-by-side review

Site: https://isvara-next.vercel.app (the live isvara.io is untouched).
Checked: 2026-12-03, 08:26 UTC. Every address below answered with a page, after the latest deploy from main.
Not in this review: the switch-over of isvara.io, the live lab demo of the Private Cloud Manager, the full build of Your own vCenter.

## One question for you

- The paid service behind Ask (the Vercel AI Gateway) has a credit balance of zero.
- Ask costs a few cents per question. A top-up of US$20 covers this review and a rehearsal. Recommended.
- Until then, Ask loads and shows its four sample questions, but sending a question fails. Everything else below works without credit.
- What I need from you: your go and the amount.

## Pages to open

| Page | Link | What it is |
|---|---|---|
| Home | https://isvara-next.vercel.app/ | Search, three ways in, this week's quote with the quiz of the week, applications, big picture, download, how it is built. |
| The Book | https://isvara-next.vercel.app/learn | Thirteen topic courses and the grid. Start with the CPU course: /learn/cpu. |
| The SP5 framework in its order | https://isvara-next.vercel.app/learn/sp5-framework | The seven places of the Book that tell the framework in order. |
| Read the Book | https://isvara-next.vercel.app/read/exec-summary | Executive Summary and Parts 1 to 4, one chapter per page. Also /read/part-1 and so on. |
| Ask | https://isvara-next.vercel.app/ask | The question screen with four sample questions. Sending waits for the credit. |
| Practice | https://isvara-next.vercel.app/practice | The page that leads to the five ways to practise. |
| Quiz | https://isvara-next.vercel.app/practice/quiz | Rounds of ten questions from Agent E2's short questions, by topic and lens. All 36 questions are in. |
| Quiz of the week | https://isvara-next.vercel.app/practice/week | Five questions a week, the same for every visitor. |
| Daily question | https://isvara-next.vercel.app/practice/daily | One question a day. |
| Mastery map | https://isvara-next.vercel.app/practice/mastery | Your results by topic. |
| 2am game | https://isvara-next.vercel.app/2am | The incident game. |
| Quote of the week | https://isvara-next.vercel.app/week/2026-w50 | Week 50. Only this week exists so far. |
| What's New | https://isvara-next.vercel.app/whats-new | Entries by week. |
| For leaders | https://isvara-next.vercel.app/leaders | Your eleven SP5 corrections on one page. |
| Tools | https://isvara-next.vercel.app/tools | Five tools: capacity planner, super metric, dashboard blueprint, failover capacity, advanced troubleshooting. |
| Health check | https://isvara-next.vercel.app/health-check | Drop an RVTools file. |
| Applications | https://isvara-next.vercel.app/applications | The Private Cloud Manager and Your own vCenter side by side. |
| Your own vCenter | https://isvara-next.vercel.app/applications/your-own-vcenter | The vCenter screen with a fleet level, on sample data. |
| Six drawings and the I/O path | https://isvara-next.vercel.app/infographics/io-path | Also /infographics/sp5, proactive, cadence, alert-flow, pillars, consumer-provider. All seven load. |
| Manual | https://isvara-next.vercel.app/manual | How to use the site. |
| Download | https://isvara-next.vercel.app/download | The Complete Pack and each piece. |
| MCP | https://isvara-next.vercel.app/mcp | How an AI assistant connects to the site. |
| About us | https://isvara-next.vercel.app/team | The team and "Write to us". |
| Concept | https://isvara-next.vercel.app/concept | The idea behind the site. |
| How it is built | https://isvara-next.vercel.app/how-its-built | The tutorial, twenty chapters. |
| Security contact | https://isvara-next.vercel.app/.well-known/security.txt | Where to report a problem. |

On a phone, the pages built for a desktop show an invitation to copy the link and open it on a desktop. Read pages keep their layout.

## Known gaps (you will see these)

- Ask: sending a question waits for the credit (above). Agent E2's public host for Ask is also not set up yet.
- Daily question: a code block in the question shows its markup characters as plain text. Rendering fix still to do.
- Week 49: no quote page. Only week 50 exists.
- Home page: the parts that depend on your history ("Since your last visit", "Continue reading") need a visit first to show.
- Your own vCenter page already shows, on sample data. The full build is a later step.
- Fleet Console (/fleet) answers "not found" on purpose. Your own vCenter replaces it.

## Design calls I made, for you to read

- Quiz: no model judge, as you said. All 36 of Agent E2's short questions without an attachment are in. 56 questions carry a screenshot or file and 75 are too long, so they are left out. Screenshot questions come after release 1.
- Quiz of the week: each week's five questions follow the topic of that week's quote source file, with a fixed pick by week number. If the topic has fewer than five questions, five are drawn from all.
- What's New: every changed page shows as "Updated" by itself. A page shows as "Correction" only after you say so.
- For leaders: the struck lines are my drafts, so the page shows only your eleven lines. A struck line shows only after you accept it. Three lines (up/fast/safe, walk from where you stand, yin and yang) have no Book section yet, so they show without a link.
- Failover tool: the 90% amber line is labelled as Isvara's band edge, because no Agent E2 file gives that number.
- Quotes, page words: your quotes stay word for word, and the page-writing check treats them like Book text.
- Phone: read pages keep the desktop layout, wide tool pages show the invitation.
- Security contact file names isvara.io until the switch-over.

## What I need from you, in one list

- Credit for Ask: your go and the amount.
- The Book says 10 seconds to analyse a live screen in Part 2 (table "Live NOC Screens"). You ruled 5 seconds and Agent E2 says 5. The site follows 5. Correct the Word book in your final upload.
- Name a Book section for the three leaders lines above.
- Say which struck lines you accept for the leaders page (none are shown today).
- One strict run of the refresh with your two real Word files, in the final upload.

## Details that follow after you have seen the site

- The check that reads every page for generated wording (parked until the page builds settled).
- Speed limits, test debts, trimming rules.
- The live lab demo and the full Your own vCenter build.
- The switch-over of isvara.io, after your comparison.
