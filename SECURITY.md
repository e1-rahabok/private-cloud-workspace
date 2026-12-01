# Security Policy

This repository holds the specification of Private Cloud Manager (PCM) and the checks that bind its repositories. It holds no running service and no credentials. Security reports are handled on a best-effort basis by the maintainer.

## Reporting a vulnerability

Do not open a public issue with the details of a vulnerability.

- Use GitHub's private vulnerability reporting: the **Security** tab of this repository, then **Report a vulnerability**.
- If that button is not shown, open an issue that says only "security contact requested", with no details. The maintainer replies with a private channel.

In your report, include:

- what you found, and the file or setting it is in
- the commit it applies to
- how to reproduce it, and what an attacker gains

Do not include real credentials or customer data.

## Scope

In scope:

- The workflows in [`.github/workflows/`](.github/workflows), which other repositories of the project call.
- The check programs in [`tools/`](tools) and [`contract-checks/`](contract-checks).
- A secret, a credential or a private address committed to a file or to history.

Out of scope: vulnerabilities in VMware Cloud Foundation, VCF Operations, vCenter or GitHub. Report those to their vendors.

## What to expect

There is no guaranteed response time. A fix goes to `main` in a pull request.
