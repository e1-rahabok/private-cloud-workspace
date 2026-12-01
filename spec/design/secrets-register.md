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

## Accounts

- Passkeys are on, since a few weeks before 2026-12-01 (E1's word, 2026-12-01). E1 did not name the accounts.
- Not confirmed: which of GitHub, Vercel, the registrar of isvara.io and the project's bot mailbox have them.
- Not confirmed: the registrar's name and its transfer lock. Both stay open in Q-WS-149.

## Recovery record

The build thread of M7 fills it, for each Vercel project: build settings, names of environment variables, domains, firewall rules and stores.
