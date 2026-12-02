# Security and compliance review of the code

The architect's review of the code of the five repositories, written on 2026-12-01 at the author's question: does the code have security loopholes, will it pass a compliance check, and will it pass a certification such as ISO/IEC 27001 or PCI DSS. It serves [R-WS-036](../requirements/workspace.md) and [R-WS-037](../requirements/workspace.md), and extends the [best-practice review](best-practice-review.md) and the [security baseline](system.md#security-baseline).

## Scope of a certification

- ISO/IEC 27001 and PCI DSS certify an organisation, its processes and a defined scope of systems. No code base is certified.
- Code can meet the controls an auditor tests: ISO/IEC 27002 secure development (8.25 to 8.29), access control (5.15 to 5.18, 8.2 to 8.5), logging (8.15), cryptography (8.24), configuration (8.9), vulnerabilities (8.8); OWASP ASVS; PCI DSS v4.0 requirements 6 and 8; NIST SSDF.
- This review reads the code against those controls. It does not assess the organisation.

## Data in scope

Read from the code, not assumed.

- **Cardholder data:** none. No code reads, stores or sends a card number. PCI DSS has nothing to apply to, and isvara.io takes no payment.
- **Customer vCenter or VCF Operations credentials:** the VCF vCommunity Adapter holds them, in VCF Operations' own credential store (`define_password_parameter`). The adapter reads them at run time and sends them to vCenter and to guest operating systems (Windows user and password for guest calls). Neither isvara, PCM nor Agent E2 receives them.
- **Personal data:** isvara.io stores visitors' free-text questions and feedback text (written to a public Blob store), the 2am game handle (typed by the visitor), and a country count. PCM's action record stores a person's name or role in `actor_human`. Names of a customer's clusters and VMs stay in the browser and are swapped for stand-ins before any question leaves it.
- **Customer infrastructure data:** RVTools exports are read in the browser and never uploaded. The MCP `health_check` and `fleet_view` tools receive per-VM counters and estate inventory sent by the caller, and store none.

## Method and what ran

- Read: every public route of isvara, PCM's server, Agent E2's answer service and web lookup, the adapter's TLS and credential code, the Fleet Console's message handling, all workflows.
- Ran: `npm audit --omit=dev` (isvara), `pip-audit` (adapter and PCM, which found none), `bandit` at medium and high on all five repositories, `detect-secrets` on all files of all five, `semgrep` with the OWASP and JavaScript rule sets on isvara's `app`, `site-logic` and `user-interface`.
- Not run: `gitleaks` and `trufflehog` (not installable in this environment), so history was not scanned now; DESIGN-26 records a scan of 2026-11-28 that found none. `pip-audit` on Agent E2, which has no requirements file to audit (SEC-16). Semgrep answered with no finding, and I could not confirm that the registry rules loaded, so it counts as not run. No dynamic test (a scanner against a running site) was made.
- Results of the scanners: `npm audit` one moderate advisory (`@hono/node-server`, a fix is now available). `bandit`: 26 reports, none a vulnerability on reading: the SQL reports build a query from constant column names and bind every value, the SHA-1 reports hash for identifiers, the URL-open reports are SEC-8. `detect-secrets`: no secret; every hit is a field name, a test value or a hash.

## Findings

Severity: high loses money or lets a stranger act; medium a reviewer would flag; low is hardening. "Covered" means a requirement already specifies the fix and the code has not yet met it.

- **SEC-1 High. Ask can be used to spend the model budget.** `/api/chat` and the MCP tool `ask_isvara` need no sign-in, have no limit per address and no cap on the number or size of messages in a request. A loop of requests spends the gateway key. Covered: R-PROTECT-003, R-PROTECT-005, R-PROTECT-006 (M5). Until then the only brake is the spending limit of the gateway key; R-WS-029 would add a monthly budget and alerts, planned after release 1.0 (the author, 2026-12-02), so today no budget with a period or alert is in force.
- **SEC-2 Medium. Visitors' questions sit in a public store, with no deletion.** The question log is written with `access: 'public'` to Vercel Blob, and no code deletes a record. The key holds a time and 32 random bits. A question can hold a person's name or a company's detail. Covered in part: R-ASK-009 keeps questions 30 days; the code has no deletion yet.
- **SEC-3 Medium. The admin page takes its key in the address.** `?key=` is compared with `!==`, so the key reaches logs, history and referrers, and the comparison is not constant-time. Covered: R-PROTECT-007.
- **SEC-4 Medium. No script policy.** The Content-Security-Policy holds `frame-ancestors`, `base-uri`, `object-src` and `form-action`, and no `script-src`. A cross-site scripting hole would run unchecked. The site renders answers without raw HTML, which lowers the chance. Covered: R-PROTECT-009.
- **SEC-5 Low. Counters accept anyone's writes.** `/api/visits`, `/api/usage`, `/api/feedback` and `/api/2am/score` take unauthenticated writes without a limit. A script can raise the visit count, flood the capped lists or fill the 2am board. Covered in part: R-PROTECT-003.
- **SEC-6 Medium. The CI does not fail on advisories, though DESIGN-25 says it does.** [`.github/workflows/checks.yml`](../../.github/workflows/checks.yml) of isvara runs `npm ci --no-audit` and has no `npm audit` step. Not covered by code; DESIGN-25 and the code disagree. Fixed: the `npm audit` step runs in isvara's CI (R-WS-036).
- **SEC-7 Low. One moderate advisory is open and now fixable.** `@hono/node-server` up to 2.1.2 (path decoded twice; backslash read as a separator), in the MCP server's dependencies. DESIGN-25 says "no fix"; `npm audit` now offers one. Fixed: the package is at 2.1.11. The audit gate of R-WS-036 fails on a high or critical advisory only, so a moderate one such as this was fixed by the update itself, not held by the gate.
- **SEC-8 Medium. Agent E2's web lookup checks only the first address.** `public_web_lookup.py` tests the host of the URL it is given, then `urlopen` follows redirects, and resolves the name again at connection. A public page that redirects to the cloud metadata address or a private address passes. An unresolvable host counts as public. The baseline table says the lookup "refuses private and non-HTTP addresses"; that holds for the first address only. Server-side request forgery (ASVS V12.6, Top 10 A10). Fixed: R-E2-034 in agent-e2.
- **SEC-9 Medium. PCM accepts a write from any web page the operator opens.** `do_POST` takes any content type and does not check `Origin` or `Host`. A page on another site, opened in a browser on the VPN, can post a JSON body as `text/plain` to the VM's address, or reach it by DNS rebinding, and change cases and decisions. The VPN (ASSUMPTION-9) does not stop the operator's own browser. Cross-site request forgery (ASVS V4.2.2, V13.2). Fixed: R-PCMSEC-001 in private-cloud-manager.
- **SEC-10 Medium. PCM's audit record cannot name who acted.** `actor_human` is read from the request body (private-cloud-manager [`pcm/l2/l2.py`](https://github.com/e1-rahabok/private-cloud-manager/blob/main/pcm/l2/l2.py) line 329, [`pcm/l2/cases.py`](https://github.com/e1-rahabok/private-cloud-manager/blob/main/pcm/l2/cases.py) line 331, [`pcm/noc/agent_e2_panel.py`](https://github.com/e1-rahabok/private-cloud-manager/blob/main/pcm/noc/agent_e2_panel.py) line 124) and defaults to a setting such as `operator-1` (`noc.actor_default`); [`pcm/noc/noc.py`](https://github.com/e1-rahabok/private-cloud-manager/blob/main/pcm/noc/noc.py) line 76 writes it into the record unchecked. With no sign-in, the append-only record shows a claim, not a person (ISO 27002 8.15; PCI DSS requirement 10.2). Accepted for a demo; a customer site would need identity.
- **SEC-11 Low. PCM's server has no limits and no security headers.** It reads `Content-Length` bytes without a cap, passes the header to `int()` without a guard (a bad value drops the connection), sets no read timeout, and sends no `nosniff`, `frame-ancestors` or content policy. On Vercel the platform limits these; on the lab VM they stand. Fix: R-PCMSEC-003 in private-cloud-manager.
- **SEC-12 Medium. The adapter's default checks no vCenter certificate.** An Adapter Instance with the default, Trust on First Use, connects with `verify=False` and sends the vCenter user and password; the certificate is watched afterwards (`certificate.py`). The Enabled and Pinned modes verify. A documented choice ([TLS and security](https://github.com/e1-rahabok/PCM-Adapter/blob/main/docs/configuration-guide/tls-and-security.md)), and below ASVS V9.2 and PCI DSS 4.2.1. Fixed: a new Adapter Instance defaults to Enabled (R-ADP-027) and a pinned login stays pinned (R-ADP-028) in PCM-Adapter.
- **SEC-13 Low. Agent E2's answer service has no sign-in unless a secret is set.** With no secret, every call is accepted, correct for the loopback lab VM. Nothing fails when the public deployment starts without a secret. A request with `Content-Length` above the limit is drained up to 256 MB before the 413. Fix: R-E2-035 in agent-e2.
- **SEC-14 Low. Shared workflows are called at `main`.** Each repository's cross-repo and branch-cleanup workflows run `private-cloud-workspace/...@main`. A push to that branch changes the CI of four repositories at once. Protected `main` (R-WS-038, after release 1.0) is the control; it is specified and not yet applied.
- **SEC-16 Medium. Agent E2 declares no dependencies.** The repository has no requirements file or lockfile. CI installs `pyyaml==6.0.2` and `requests==2.32.3` pinned, and `python-docx` and `pypandoc-binary` unpinned. `requests` 2.32.3 predates 2.32.4, which fixed a credential leak through `.netrc` (CVE-2024-47081); the adapter pins `>=2.32.4` for this reason. A new lab VM or public service installs whatever versions exist that day, and no audit can read them (ASVS V14.2, PCI DSS 6.3.2, NIST SSDF PW.4). Fixed: agent-e2 declares its dependencies in `requirements.txt` with exact versions, and `pip-audit` reads it (R-WS-036).
- **SEC-17 Low. CodeQL flags the cross-repo workflow for cache poisoning.** [`.github/workflows/checks.yml`](../../.github/workflows/checks.yml) checks out each sibling repository at a branch named like the pull request's branch (R-WS-024), then runs scripts from those checkouts in later steps; CodeQL's rule "Cache Poisoning via execution of untrusted code" reports one step that runs after them, not every such step. Accepted risk: the workflow's token is read-only (`contents: read`), it uses no cache, the scheduled run takes each sibling at `main`, and only the author's own branches carry the branch name. The reported step can change when steps are added or moved, and the alert then shows as new; dismiss it in the repository's code scanning settings as "won't fix" with a link to this entry, in a laptop session. Not covered by code: a different design for R-WS-024 would be needed to remove it.
- **SEC-15 Info. Passing.** No cookie, no session, no account, so session and password controls have nothing to test. SQL values are bound. File downloads use an own-property allow-list (no path traversal). Static pages of PCM check that the resolved path stays in its folder. Answers are rendered without raw HTML. Prompt-injection defence has a regression battery. The adapter's dependencies show no advisory. Every workflow declares `permissions`, none uses `pull_request_target`, untrusted values reach shell steps through `env`. Fleet Console messages check origin and source. Agent E2's secrets are compared in constant time.

## Map to the standards

Bullets, one per standard. "Met", "partly" or "gap" is what the code does today, not what the specification says.

- **OWASP ASVS level 1** (the project's target, DESIGN-24):
  - Met: V5 input handling, V12 files, V10 components (apart from SEC-6, SEC-7), V6 stored secrets, V9 transport on isvara.io.
  - Gap: V4 and V13 access control and public interfaces (SEC-1, SEC-5, SEC-9), V14 configuration (SEC-4, SEC-6).
- **OWASP ASVS level 2** (not the target):
  - Gap beyond level 1: V2 and V3 sign-in and sessions for PCM (none by design), V7 error handling and logging with identity (SEC-10), V8 data protection and retention (SEC-2), V9.2 verified outbound TLS (SEC-12), V14.2 pinned dependencies and build checks (SEC-6).
- **ISO/IEC 27002:2022 controls** (code evidence only):
  - 8.25 to 8.29 secure development: partly. Tests, spec-first, review; no static analysis in CI yet (R-WS-031), no dependency gate (SEC-6).
  - 8.8 technical vulnerabilities: partly (Dependabot on; SEC-6, SEC-7).
  - 8.5 secure authentication and 5.15 access control: gap for PCM beyond the VPN (SEC-9, SEC-10).
  - 8.15 logging: gap (SEC-10; question log holds free text, SEC-2).
  - 8.24 cryptography: met where used (TLS only, no own cryptography); SEC-12 on the adapter.
  - 8.9 configuration and 8.20 networks: partly (SEC-4, SEC-11, SEC-13).
  - 8.12 data leakage and 5.34 privacy: partly (SEC-2; names swapped before the model).
- **PCI DSS v4.0:**
  - Applicability: no cardholder data is processed, so the standard does not apply to this code. If a card number were ever in scope, requirements 3, 4, 6, 7, 8 and 10 would apply and SEC-9, SEC-10 and SEC-12 would block.
  - Requirement 6 (secure development, 6.2 coding, 6.3 vulnerabilities, 6.4 public web applications): partly. Same gaps as ISO 8.25 to 8.29, and no web application firewall or equivalent check for isvara.io beyond the platform's (R-PROTECT-001).
  - Requirement 8 (identification and authentication): gap for PCM by design; N/A for isvara.io, which has no accounts.
- **NIST SSDF (SP 800-218):** PW.7 code review and analysis partly; PW.8 testing met (a test for every requirement); RV.1 vulnerability identification partly (SEC-6); PS.1 protect code partly (SEC-14 until R-WS-038 is applied).

## Needs outside the code

An organisation that seeks ISO/IEC 27001 needs these outside the repositories, and no pull request supplies them.

- A scoped information security management system: a scope statement, a risk register with owners, a statement of applicability, a management review.
- Written policies and procedures: access control, change, incident response, supplier and cloud-service management, business continuity, secure development.
- Records and evidence that people followed them over time, an internal audit, and a stage 1 and stage 2 audit by an accredited certification body.
- For PCI DSS, if card data were ever taken: a cardholder-data environment, network segmentation, quarterly scans by an approved vendor, and an assessment by a qualified assessor or a self-assessment questionnaire.
- The owner's account security, which the author put outside this project's scope on 2026-12-01.

## Verdicts

- **ISO/IEC 27001 certification:** no. It certifies an organisation. The code would help an audit of control 8.25 to 8.29 and 8.8; SEC-6, SEC-9 and SEC-10 would be findings.
- **PCI DSS:** not applicable today, since no card data is in scope. The code is not built to a PCI standard for authentication or logging.
- **A customer's security questionnaire for the lab VM:** partly. SEC-9, SEC-10, SEC-11 and the missing sign-in are what such a review finds first.
- **A web security test of isvara.io (an ASVS level 1 scan):** partly, with SEC-1 and SEC-4 the likely findings, both already specified.

## Decision of the author

- The author, 2026-12-01 (Q-WS-150): "No need login to PCM as it's just a demo." The target stays at ASVS level 1 (DESIGN-24), PCM gets no sign-in (ASSUMPTION-9), and the review reads PCM as a demo.
- SEC-9 stays a fix: an origin and content-type check needs no sign-in and stops a web page from writing for the operator.
- SEC-10 becomes a statement: the audit record keeps what it can without identity (the client address beside the claimed name) and says that the name is a claim. A customer who needs identity needs sign-in, which is outside release 1.0.
- SEC-12 stays a fix for new Adapter Instances only.
