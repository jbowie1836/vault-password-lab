# Vault password lab

Twelve imaginary services, one database password each. There are no live databases, and the original URLs use the reserved `.invalid` domain. The only live integration in the app is a **local development Vault**. Never use real credentials in this lab.

## Compare the two versions

1. [Before: inline passwords](https://github.com/jbowie1836/vault-password-lab/blob/442c3bca0339a6097fcc774ecda30f571416591e/app.py#L8-L19). A legacy password dictionary duplicates the credentials in database URLs. [The first scan](https://github.com/jbowie1836/vault-password-lab/actions/runs/48986180640) produced **12 alerts in GitHub Code Scanning** via Gitleaks. Its rule is named `generic-api-key`; these particular matches are synthetic passwords. GitHub's separate native Secret Scanning page showed no alerts for the sample.
2. [After: Vault client](app.py). The app reads a scoped token from the environment and requests the current KV v2 version of `secret/vault-password-lab/app`. It has no embedded passwords or fallback. [View scan runs](https://github.com/jbowie1836/vault-password-lab/actions) or [review closed alerts](https://github.com/jbowie1836/vault-password-lab/security/code-scanning?query=is%3Aclosed).
3. [Lab operator](lab.py). Generate fresh replacements, grant a five-minute read-only token without the default policy, read from the client, rotate all fields with version checks, read again, and revoke the token. The demonstration checks that a write, a sibling read and use of the revoked token each get HTTP 403. Only counts and test results are printed.

## Local demonstration

Use an isolated, disposable Vault dev server on `127.0.0.1:8200` with in-memory storage and a KV v2 mount named `secret`. This lab uses loopback HTTP, not a production setup. Provide `LAB_BOOTSTRAP_TOKEN` securely to the operator process for that dev instance only, then run `python lab.py` with Python 3.10+ from a trusted checkout. The operator requires permission to create the named policy and issue/revoke test tokens. Do not put the bootstrap token in an application, source file, CI secret or command history. See [the exact read policy](reader.hcl).

The CI workflow runs Gitleaks on the **current snapshot**, publishes redacted SARIF to GitHub Code Scanning and reports a count. It does not connect to Vault. A successful scan means the scanner ran, not that it found no issues. Old synthetic data remains in Git history by design. In a real incident, first invalidate the leaked credentials at their issuer; changing a KV entry alone does not change any database account.
