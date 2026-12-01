# Secrets register and recovery record

Every secret the project uses, where it is kept and how it is replaced, and the platform settings needed to rebuild a deployment. It serves [R-WS-030](../requirements/workspace.md) and [R-WS-033](../requirements/workspace.md). It holds names, never values (R-WS-011).

## Secrets

Filled by the build thread of M4 from the workflows, the deploy files and the Vercel projects, and checked by `tools/secrets_register.py`.

| Name | Kept in | Used by | When it is gone | Replace by | Expiry |
|---|---|---|---|---|---|
| `AI_GATEWAY_API_KEY` | Vercel project variable; lab `pcm.env` | Agent E2, PCM, isvara.io | Answers fail | Create a key in the AI Gateway, set it, revoke the old | To fill |
| `UPSTREAM_SYNC_TOKEN` | GitHub secret of the isvara fork | `sync-from-original.yml` | The weekly sync fails | New fine-grained token, one repository | To fill |
| `AGENT_E2_READ_TOKEN` | GitHub secret of isvara | `refresh-content.yml` | The weekly refresh fails | New fine-grained token, read on agent-e2 | To fill |
| `BLOB_READ_WRITE_TOKEN` | GitHub secret of isvara; Vercel | Downloads and refresh | Uploads fail | New store token | To fill |
| Per-caller secrets of the public Agent E2 | Vercel; callers' variables | R-E2-024, R-E2-032 | A caller gets 401 | Set a new value on both sides, then remove the old | To fill |
| `ADMIN_KEY` | Vercel project variable | Admin pages | Admin pages close | Set a new value | To fill |

## Accounts

The answer to Q-WS-149 goes here: two-factor sign-in on GitHub, Vercel, the registrar of isvara.io, the mailbox of the project's bot, and the registrar lock.

## Recovery record

To fill by the build thread of M7, per project: build settings, names of environment variables, domains, firewall rules, stores.
