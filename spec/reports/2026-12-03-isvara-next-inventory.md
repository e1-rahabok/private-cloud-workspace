# isvara-next inventory, 2026-12-03

Site: https://isvara-next.vercel.app. Checked in a real Chromium browser at 1280 px and 375 px (touch). Linked pages crawled: 290 addresses.
Known: status, title, heading, text length, sideways scroll, console errors. Not checked: whether a page's content is correct, and sending a question in Ask.

## Working
| Page | Link | Notes |
|---|---|---|
| Home | / | Search, three ways in, applications, big picture, download, how it is built, quote of the week. Missing: quiz of the week, "Since your last visit", "Continue reading", today's question. Counted as partly working below. |
| The Book, grid and courses | /learn | 13 topic courses and the grid of points (109 pages under /learn). /guide and /map redirect here. |
| Read the Book | /read/exec-summary, /read/part-1 to part-4 and 55 chapter pages | Open at the right chapter. |
| Technical notes | /read/notes/... | Open. |
| Knowledge files | /knowledge/... | Open. |
| Tools | /tools and five tools | Capacity planner, super metric, dashboard blueprint, failover capacity, advanced troubleshooting. |
| Health check | /health-check | Loads. |
| 2am game | /2am | Loads. |
| Quiz | /practice/quiz | Topic and lens rounds. On a phone it shows the desktop invitation, as specified. |
| Mastery map | /practice/mastery | Loads. On a phone it shows the full map; the spec says an invitation. |
| What's New | /whats-new, /whats-new/2026-w49 | One week so far. |
| Quote of the week | /week/2026-w50 | Loads. /week/2026-w49 is 404 (only week 50 exists). |
| Applications | /applications | PCM and Your own vCenter compared. |
| Your own vCenter | /applications/your-own-vcenter | Fleet view on sample data. Planned for M9, already shows. |
| Manual | /manual | Loads. |
| Download | /download | Complete Pack zip and one piece each. |
| MCP | /mcp | Loads. |
| Team | /team | Loads; "Write to us" link works. |
| Concept | /concept | Loads. |
| Infographics | /infographics/io-path, sp5, proactive, cadence, alert-flow, pillars, consumer-provider | All seven load. |
| How it is built | /how-its-built, 20 chapters, teaching guide, templates and 7 templates | All load. |

## Partly working
| Page | Link | What is missing |
|---|---|---|
| Home | / | No quiz of the week, no first-visit or return parts, no today's question. |
| Ask | /ask | Screen loads with four sample questions. Sending a question not checked. Agent E2 link is M5 work. |
| Daily question | /practice/daily | Server error 500 on every load. Linked from the quiz page. |
| Fleet console | /fleet | Page is blank (framed, no content of its own). Spec: 404 after M6. |
| Phone rule | /tools, /health-check, /2am, /practice/mastery, /download, /manual | Show the full page at 375 px. Spec: one invitation card for desktop-built pages. No sideways scroll anywhere at 375 px. |
| Header and menu | every page | No Practice, Ask or Read entry by those names. Menu entries: Guide, Applications, Tools, Health check, 2am, MCP, Download, Team, Try the PCM demo. |

## Missing (404)
| Page | Link | Milestone in the site map |
|---|---|---|
| Practice index | /practice | M6 |
| Quiz of the week | /practice/week | M6 |
| Framework in its order | /learn/sp5-framework | M4 |
| For leaders | /leaders | M7 |
| Safety | /safety | M5 |
| Security contact file | /.well-known/security.txt | M7 (R-PROTECT-011) |
| Admin digest | /admin/questions | Expected to show 404 or a sign-in; no link leads to it |
| Bare /read | /read | Not in the site map; no link leads to it |

## Links that 404
- No link on any page of the site leads to a 404. All 290 linked addresses answer 200.
- One link leads to a 500: /practice/daily, from /practice/quiz.
- Every page logs one console error: /4736bd3f65d96357/script.js answers 404 with a text/html type, so the browser refuses it. The page still works.
