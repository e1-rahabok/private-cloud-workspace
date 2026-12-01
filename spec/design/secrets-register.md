# Secrets register and recovery record

Every secret the project uses, where it is kept and how it is replaced, and the platform settings needed to rebuild a deployment. It serves [R-WS-030](../requirements/workspace.md) and [R-WS-033](../requirements/workspace.md). It holds names and never values (R-WS-011).

## Secrets

The build thread of M4 completes each entry from the workflows, the deploy files and the Vercel projects, and `tools/secrets_register.py` checks it. The expiry of each token is still to fill, at most 90 days for a token that can expire.

- **`AI_GATEWAY_API_KEY`**
  - Kept in: Vercel project variable; lab `pcm.env`.
  - Used by: Agent E2, PCM, isvara.io.
  - When gone: Answers fail.
  - Replace by: Create a gateway key, set it, revoke the old one.
- **`UPSTREAM_SYNC_TOKEN`**
  - Kept in: GitHub secret of the isvara fork.
  - Used by: `sync-from-original.yml`.
  - When gone: The weekly sync fails.
  - Replace by: New fine-grained token on one repository.
- **`AGENT_E2_READ_TOKEN`**
  - Kept in: GitHub secret of isvara.
  - Used by: `refresh-content.yml`.
  - When gone: The weekly refresh fails.
  - Replace by: New fine-grained token, read on agent-e2.
- **`BLOB_READ_WRITE_TOKEN`**
  - Kept in: GitHub secret of isvara and a Vercel variable.
  - Used by: Downloads and refresh.
  - When gone: Uploads fail.
  - Replace by: New store token.
- **Per-caller secrets of the public Agent E2**
  - Kept in: Vercel; each caller's variables.
  - Used by: R-E2-024, R-E2-032.
  - When gone: A caller gets 401.
  - Replace by: Set a new value on both sides, then remove the old.
- **`ADMIN_KEY`**
  - Kept in: Vercel project variable.
  - Used by: Admin pages.
  - When gone: Admin pages close.
  - Replace by: Set a new value.

## Owner checklist

The owner's own account settings are outside the project's scope: the project neither controls nor checks them. They are listed once for the owner (E1), asked for no answer, and block nothing.

- Two-factor sign-in or a passkey on GitHub, Vercel, the registrar of isvara.io and the project's bot mailbox. E1 said on 2026-12-01 that passkeys have been on for a few weeks.
- The registrar's transfer lock on isvara.io.
- A recovery method for each account that does not depend on the same device.
- One project setting, not an account setting: `NEXT_PUBLIC_WRITE_TO_EMAIL` on the Vercel project `isvara-next`, the address that the "Write to us" email button uses (R-WRITE-001 in isvara). It is a public address, not a secret. Until it is set, the email button has no address to write to.

## Recovery record

The build thread of M7 fills it, for each Vercel project: build settings, names of environment variables, domains, firewall rules and stores.
