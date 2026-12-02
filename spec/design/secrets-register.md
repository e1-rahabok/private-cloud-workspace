# Secrets register and recovery record

Every secret the project uses, where it is kept and how it is replaced, and the platform settings needed to rebuild a deployment. It serves [R-WS-030](../requirements/workspace.md) and [R-WS-033](../requirements/workspace.md). It holds names and never values (R-WS-011).

## Secrets

[`tools/secrets_register.py`](../../tools/secrets_register.py) reads the five repositories and fails on a secret's name that has no row here (T-WS-030a). Each row gives where the secret is kept, what uses it, what breaks when it is gone, how to replace it, and its expiry. A token that can expire is created with an expiry of at most 90 days, and the date is set in the platform when the token is made: no file here can hold it, so a row says which platform shows it. Rights are the least that the use needs.

- **`AI_GATEWAY_API_KEY`**
  - Kept in: Vercel project variable of `isvara`; `/etc/pcm/pcm.env` on the lab VM, with the same existing key for each use (the author, 2026-12-02; R-WS-029).
  - Used by: Agent E2, PCM, isvara.io.
  - When gone: Answers fail.
  - Replace by: Create a gateway key, set it where it is kept, revoke the old one.
  - Expiry: none by itself; a monthly budget of the key is planned after release 1.0 (R-WS-029).
- **The uptime workflow**
  - Kept in: no secret. The workflow uses the built-in token of its run, with `contents: read` and `issues: write` (R-WS-028). The author's email address stays with GitHub and in no repository.
  - Used by: the scheduled uptime check of the workspace's repository.
  - When gone: no alert comes when a service stops; GitHub switches off a scheduled workflow of a public repository after 60 days without activity.
  - Replace by: re-enable the workflow in the Actions tab.
  - Expiry: none.
- **`VERCEL_OIDC_TOKEN`**
  - Kept in: supplied by Vercel to each deployment of `isvara-next`; never stored.
  - Used by: the parallel site, to reach the AI Gateway in place of a key (DESIGN-29).
  - When gone: The parallel site's answers fail; Vercel issues a new one at the next deployment.
  - Replace by: Redeploy.
  - Expiry: Vercel renews it; it lives for hours.
- **`BLOB_READ_WRITE_TOKEN`**
  - Kept in: GitHub secret of agent-isv/isvara and a Vercel variable.
  - Used by: Downloads, figures and the refresh.
  - When gone: Uploads fail; reading from the public base keeps working.
  - Replace by: New token of the store in Vercel, set in both places, then revoke the old.
  - Expiry: none set by Vercel; rotate at most every 90 days.
  - Accepted risk: on 2026-12-01 E1 pasted the live store's token once into the project chat, and PowerShell on the laptop saved it on two lines of its history. On 2026-12-02 E1 decided to keep the token and not rotate it ("You know this entire repo is just a demo. Keep the vercel token."), and to leave it on `isvara-next` ("leave it"), so T-DEPLOY-005c is not applied. The 90-day rotation above is not applied to this token until E1 says otherwise, and no session asks E1 about it again.
- **`UPSTASH_REDIS_REST_TOKEN`** (also read as **`KV_REST_API_TOKEN`**)
  - Kept in: Vercel project variable of `isvara`.
  - Used by: Visit counter, feedback, usage and the 2am board.
  - When gone: The counters stop and the game shows its sample board; no page fails.
  - Replace by: Reset the token in the Redis store, set it in Vercel.
  - Expiry: none set by the store; rotate at most every 90 days.
- **`ADMIN_KEY`**
  - Kept in: Vercel project variable of `isvara`.
  - Used by: `/admin/questions`.
  - When gone: The admin page closes (404).
  - Replace by: Set a new value.
  - Expiry: none; replaced by R-PROTECT-007's change when built.
- **`AGENT_E2_SECRET`**
  - Kept in: the public Agent E2's environment (Vercel); the caller's variable.
  - Used by: isvara.io's calls to Agent E2 (R-E2-024, R-E2-032).
  - When gone: isvara.io's calls get 401.
  - Replace by: Set the new value on both sides, then remove the old.
  - Expiry: none; rotate at most every 90 days.
- **`AGENT_E2_SECRET_PCM_DEMO`** and **`PCM_AGENT_E2_SECRET`**
  - Kept in: the same value in two places: the public Agent E2 holds it as `AGENT_E2_SECRET_PCM_DEMO`, the public PCM as `PCM_AGENT_E2_SECRET`.
  - Used by: the public demo's calls to Agent E2 (R-E2-032).
  - When gone: The demo's calls get 401.
  - Replace by: Set the new value on both sides, then remove the old.
  - Expiry: none; rotate at most every 90 days.
- **`TINYFISH_API_KEY`**
  - Kept in: not set. The tool that read it is retired (R-ASK-008); the name is still in isvara's code until that line is removed.
  - Used by: nothing in release 1.0.
  - When gone: Nothing.
  - Replace by: Not needed.
  - Expiry: not applicable.
- **`OPS_PASSWORD`** and **`VCFOPS_PASSWORD`**
  - Kept in: the author's laptop session only, read from the environment or a prompt; never in a file.
  - Used by: PCM-Adapter's screenshot tool and bulk instance importer against the lab's VCF Operations.
  - When gone: Those two tools ask again.
  - Replace by: Change the lab account's password in VCF Operations.
  - Expiry: the lab's own password policy.

## Owner checklist

The owner's own account settings are outside the project's scope: the project neither controls nor checks them. They are listed once for the owner (E1), asked for no answer, and block nothing.

- Two-factor sign-in or a passkey on GitHub, Vercel, the registrar of isvara.io and the project's bot mailbox. E1 said on 2026-12-01 that passkeys have been on for a few weeks.
- The registrar's transfer lock on isvara.io.
- A recovery method for each account that does not depend on the same device.
- One project setting, not an account setting: `NEXT_PUBLIC_WRITE_TO_EMAIL` on the Vercel project `isvara-next`, the address that the "Write to us" email button uses (R-WRITE-001 in isvara). It is a public address, not a secret. Until it is set, the email button has no address to write to.

## Recovery record

The build thread of M7 fills it, for each Vercel project: build settings, names of environment variables, domains, firewall rules and stores.
