# Tools organization

How the tools page of isvara.io groups and tags its tools, and how third-party tools are listed. This is a design; no requirement or build follows from it until a requirement file names it. The author's answers are in [interview-round-9.md](../author-input/interview-round-9.md). IDs are explained in the [glossary](../glossary.md).

## Summary

- The page groups tools by one axis, the job a reader is doing: plan and size, build and upgrade, watch and report, diagnose, improve and prove.
- Tags sit on top of the groups. A tool has one job and any number of the other tags.
- Day 0 (plan), Day 1 (design and build) and Day 2 (operate) form a tag. There is no Day 3.
- The pillars form a tag, with the value `any` for tools that cut across them.
- The four SLA types form an optional tag, stored from the start and shown as a filter later.
- Third-party tools are listed on a separate page, "Tools from others".

## Inputs from existing files

- The Tools page lists this site's own tools: capacity planner, failover capacity, TCO calculator, super metric builder, dashboard blueprint, advanced troubleshooting and the health check. [tools.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools.md) holds their requirements.
- A tool stays on the site only where Agent E2 holds its knowledge (SCOPE-9, DESIGN-2). A third-party entry is a link, so it needs its own requirement.
- [tools-review.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/tools-review.md) says a reader picks a tool when a need comes up and does not walk from step to step. It asks for a list by the question each tool answers.
- Agent E2 covers Day 2 only ([SCOPE-2](../brief.md)). The Book orders the process Day 2, Day 0, Day 1 ([purpose-driven-architecture](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/purpose-driven-architecture.md)).
- Agent E2 tags knowledge files with `pillar`, `object`, `technology` and `product` ([KNOWLEDGE-ENGINEERING.md](https://github.com/e1-rahabok/agent-e2/blob/main/KNOWLEDGE-ENGINEERING.md), section 8). The tool tags reuse those words.
- The `pillar` tag has five values: availability, performance, security, capacity and value ([overview](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/overview.md)).
- The SLA types are availability, performance, security and service ([sla-metrics](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/sla-metrics.md)). A provider object such as a cluster has no SLA.

## Axes compared

| Axis | Strength | Weakness |
|---|---|---|
| Day 0, 1, 2 | Familiar from Broadcom material | Most tools fall in Day 2; recurring tools span stages |
| Pillars | Matches the Book | Many tools cut across all pillars |
| SLA type | Fits contract talk | Few tools measure one |
| Persona | Helps a leader skip detail | A tool serves several personas |
| Task type | Sets expectations | Says how, not why |
| Job | A reader opens the page with a task | Five names to keep clear |

- The job is the primary axis: it gives each tool one place on the page, and every other axis becomes a filter.

## Tag schema

- A required facet must be present on every entry; the build fails without it.

| Facet | Required | Values |
|---|---|---|
| job (one) | yes | plan-and-size, build-and-upgrade, watch-and-report, diagnose, improve-and-prove |
| pillar (many) | yes | availability, performance, security, capacity, value, any |
| lifecycle (many) | yes | day-0, day-1, day-2 |
| source (one) | yes | this-site, broadcom, community, partner |
| cost (one) | yes | free, free-with-account, paid, part-of-vcf-licence, unverified |
| licence (text) | no | the licence name as the maker's page states it |
| kind (one) | yes | calculator, file-analyzer, script-or-module, dashboard-content, management-pack, reference-or-matrix, platform-feature, diagnostic, planner |
| vcf-version (many) | third party | 5.x, 9.0, 9.1, unverified |
| persona (many) | no | admin, architect, it-leader |
| object (many) | no | guest-os, vm, host, cluster, datastore, network, vcenter, whole-fleet |
| sla-type (many) | no | availability, performance, security, service |
| runs-in (one) | no | browser, vcenter-appliance, powershell, saas, desktop |

- Lifecycle labels follow Agent E2: "Plan (Day 0)", "Design and build (Day 1)" and "Operate (Day 2)".
- The lifecycle filter lists the values in numeric order, Day 0, Day 1, Day 2. The Book's reading order (Day 2, Day 0, Day 1) is for prose, because a filter list reads fastest in number order.
- Cost holds a value only from the maker's page. A price or licence the page does not state is `unverified`.
- A tool with source `this-site` links to the Book section or Agent E2 file it rests on.
- A third-party entry holds: maker, address, one factual line from the maker's page, `last_checked` date and `vcf-version`.
- `sla-type` is stored from the start. It shows as a filter once six tools carry it.
- The allowed values live in one file; a value outside it fails the build.

## Display

- Default view: grouped by job. Each tool shows once, under its one job.
- Each card shows the name, one line and up to three chips (pillar, cost, source), with "+2" for the rest. Opening a card shows every tag.
- Any chosen filter turns the page into one flat list of matches, each with its job as a chip.
- Values of one facet combine with OR. Different facets combine with AND.
- Search matches name, maker, one line and tag words. An empty result names the filter that removed the most tools and offers to clear it.
- The filters are in the address, so a view can be shared. Each chip is a link that sets its filter.
- Desktop: a left rail of facets with counts, a grid of cards on the right, this site's own tools first, and a link to "Tools from others".
- Phone at 375 pixels: one column of cards, a search box, five job chips in a row, and other facets in a bottom sheet with Apply and Clear. No sideways page scroll. A card shows two chips.
- A tool that needs a wide screen keeps the invitation of R-SITE-008, and its card says so in one line.

## Worked mapping

- The mapping holds for 26 tools: 9 of this site's, 13 from Broadcom and 4 from the community.
- Day values: 0 plan, 1 design and build, 2 operate.

### This site's tools

| Tool | Job | Pillars and day | Kind and cost |
|---|---|---|---|
| Capacity planner | plan-and-size | capacity, availability; 0, 2 | calculator; free |
| Failover capacity | plan-and-size | availability, capacity; 0, 2 | calculator; free |
| TCO calculator | improve-and-prove | value, capacity; 0, 2 | calculator; free |
| Health check | watch-and-report | performance, capacity, availability; 2 | file-analyzer; free |
| Super metric builder | watch-and-report | performance, capacity; 2 | script-or-module; free |
| Dashboard blueprint | watch-and-report | any; 2 | dashboard-content; free |
| Advanced troubleshooting | diagnose | availability, performance; 2 | reference-or-matrix; free |
| vCommunity Management Pack (PCM-Adapter) | watch-and-report | performance, capacity; 2 | management-pack; free |
| Your own vCenter | watch-and-report | any; 2 | file-analyzer; free |

### Broadcom tools

| Tool | Job | Pillars and day | Kind and cost |
|---|---|---|---|
| [Compatibility Guide and Interoperability Matrix](https://knowledge.broadcom.com/external/article/343230/using-the-vmware-product-interoperabilit.html) | plan-and-size | availability; 0, 1 | reference-or-matrix; unverified |
| [Configuration Maximums](https://knowledge.broadcom.com/external/article/317882/configuration-maximums.html) | plan-and-size | capacity; 0 | reference-or-matrix; unverified |
| Planning and Preparation Workbook | plan-and-size | any; 0 | planner; unverified |
| [VCF 9.1 Upgrade Planning Tool](https://vmware.github.io/vcf-upgrade-planner/) | build-and-upgrade | availability; 1, 2 | planner; unverified |
| [VCF Diagnostic Tool for vSphere](https://knowledge.broadcom.com/external/article/344917/using-the-vcf-diagnostic-tool-for-vspher.html) | diagnose | availability; 2 | diagnostic; unverified |
| [VCF PowerCLI](https://developer.broadcom.com/tools/vcf-powercli/latest) | build-and-upgrade | any; 1, 2 | script-or-module; unverified (Broadcom SDK licence) |
| [Terraform provider for VCF](https://www.github.com/vmware/terraform-provider-vcf) | build-and-upgrade | any; 1 | script-or-module; free (licence MPL-2.0) |
| [vSAN ReadyNode Sizer](https://vsansizer.vmware.com) | plan-and-size | capacity, performance; 0 | calculator; free-with-account |
| VCF Operations | improve-and-prove | capacity, value, security; 2 | platform-feature; licence unverified |
| VCF Logs | diagnose | availability, performance; 2 | platform-feature; licence unverified |
| VCF Installer and fleet management | build-and-upgrade | availability; 1, 2 | platform-feature; licence unverified |
| Brownfield vCenter import (VCF Operations console in VCF 9.0; VCF Import Tool script in VCF 5.2) | build-and-upgrade | any; 1 | platform-feature; licence unverified |
| VCF Inspector Fling | diagnose | availability; 1, 2 | diagnostic; free |

### Community and partner tools

| Tool | Job | Pillars and day | Kind and cost |
|---|---|---|---|
| [RVTools](https://www.dell.com/support/kbdoc/el-gr/000325532/rvtools-4-7-1-installer?lang=en) (Dell) | watch-and-report | any; 2 | file-analyzer; unverified |
| Live Optics (Dell) | plan-and-size | capacity, performance; 0 | file-analyzer; unverified |
| [Planning and Preparation Workbook, web version](https://vcdx181.com/2026/06/16/vcf-9-1-planning-preparation-workbook/) (Leonardo Coscia, on Marc Huppert's blog) | plan-and-size | any; 0 | planner; unverified |
| [Telegraf, InfluxDB and Grafana dashboards](https://grafana.com/grafana/dashboards/8159) (Grafana Labs page; no author named) | watch-and-report | performance, capacity; 2 | dashboard-content; unverified |

## Verification status of third-party rows

- Verified on the maker's page: VCF PowerCLI (version 9.1.2; Broadcom SDK licence; no price stated), Terraform provider for VCF (MPL-2.0; not archived; v0.19.0 and later for VCF 9.1.1), VCF 9.1 Upgrade Planning Tool (no publisher and no cost stated), VCF Inspector Fling (free download on the Broadcom Support Portal; built for VCF 9.1; the page does not say it is formally supported), the web workbook (built by Leonardo Coscia; marked beta; no cost stated), the Grafana dashboard (no author, licence or cost stated), RVTools 4.7.1 on Dell's page (no cost stated; VCF 9 support not stated), VCF Diagnostic Tool for vSphere (marked beta; version 2.3.1 fails on vCenter 9.1.1, fix planned in 2.3.2).
- Seen in search results only: the Compatibility Guide and Interoperability Matrix, Configuration Maximums, vSAN ReadyNode Sizer (its old address redirects to a Broadcom address), VCF Operations, VCF Logs, VCF Installer, Live Optics (Dell's page seen does not state cost or how to get an account).
- Not verified: the address of the Planning and Preparation Workbook on TechDocs, the licence terms of VCF Operations, VCF Logs and VCF Installer, and the VCF 9 syntax of the VCF Import Tool script (a Broadcom article covers importing a vCenter in VCF 9.0 through the VCF Operations console; its page loads by script and was not read).
- Every row not verified on the maker's page needs that check before the entry goes live.

## Tools that do not fit

- VCF Operations, VCF Logs and VCF Installer are products. They carry the kind `platform-feature`, link to Broadcom and have no review text.
- PowerVCF is not listed: its repository is archived by its owner (September 1, 2026) and points to VCF PowerCLI 9.x.
- pryorda/vmware_exporter is not listed: its README says the project needs a new home, and it names vSphere 6.0 and 6.5 only.
- Skyline Health, Ansible modules and PowerValidatedSolutions are not listed: no current VCF 9 status was found.
- Reading material from individuals is not listed. The Book is the reading material.
- RVTools and VCF Operations serve two jobs. The one-job rule takes the first use; the other shows through tags and search.

## Third-party listing

- Third-party tools are listed on their own page, "Tools from others", as a short curated list.
- The page states that the entries are listed and not tested, unless the author has used the tool.
- A listed tool is run for VCF operations, comes from Broadcom or a named practitioner, and has a public page.
- Each entry carries the maker, the address, one factual line from the maker's page and the date last checked.
- Cost and licence come from the maker's page, with its address. Where the text was not seen, the value is `unverified`.
- No ranking, no stars, no logos, no marketing words.
- One small file per entry in the repository, so a change shows in review.
- The link check runs weekly on the list. An entry not checked for 180 days shows "not checked since"; at 365 days it leaves the default view.
- A person checks the entries each quarter against Broadcom's current version list ([Agent E2's versions](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md): vSphere 9.1, VCF 9.1.1).
- The build fails on a missing required tag, a value outside the allowed list, or a third-party entry with no `last_checked`.
- A vendor renamed products in 2025 (Aria Operations became VCF Operations; Aria Operations for Logs became VCF Logs). Entries use the current name and keep the old name as a search word.

## Alternatives rejected

- Day 0, 1, 2 as the primary axis: most tools fall in one group.
- Pillars as the primary axis: RVTools, PowerCLI and Terraform sit in `any`.
- Tags only, with no groups: a new reader sees a flat list with no way in.
- A tool repeated under each tag: two cards suggest two tools and break the count in the page's structured data.
- Third-party tools mixed into the main list with no label: readers would take them as endorsed.

## Risks

- Tags drift. Control: one file of allowed values and a build check.
- Too many filters on a phone. Control: five job chips and one sheet; a facet shows only when three or more of its values are in use.
- Wrong facts in third-party lines. Control: the maker's address beside every line and `unverified` in place of a guess.

## Open question

- Show the SLA type filter from the first release or later? The design stores it now and shows it once six tools carry it.

## Sources

- [VCF 9.0 operations, Broadcom blog](https://blogs.vmware.com/cloud-foundation/2025/06/17/modern-infrastructure-operations-vcf-9-0/)
- [VCF Operations limits tracking, Broadcom KB](https://knowledge.broadcom.com/external/article/410653/vcf-operations-configuration-max-for-vcf.html)
- [Upgrade planning tool, William Lam](https://williamlam.com/2026/05/vcf-9-1-interactive-upgrade-planning-tool.html)
- [vCommunity Management Pack series, on Marc Huppert's blog](https://vcdx181.com/2025/11/23/vcommunity-management-pack-for-vcf-operations-2)
- [Live Optics for VMware, Dell](https://www.dell.com/support/kbdoc/en-ae/000299135/live-optics-optical-prime-vmware-guest-vm-performance)
- [vmware_exporter](https://github.com/pryorda/vmware_exporter)
- [VCF Operations capacity management, Broadcom blog](https://blogs.vmware.com/cloud-foundation/2026/01/18/effective-capacity-management-vcf/)
