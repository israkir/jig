---
name: audit-security
description: "Audits an application's security: sign-in, object-level authorization, input handling, injection, data exposure, abuse limits, and how secrets are stored and encrypted. Use when the user asks for a security check, hardening, or a look at API keys or .env files."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit application security

There are two standards. Read the one the request needs, or both for a general check:

- The application's own code: `references/security-contract.md`.
- Where secrets live and who can read them: `references/secrets-contract.md`. A project on another secret manager is judged on the same outcomes: encrypted, least access, separate production, not readable by agents.

Work on source and the local app only. Never probe production or a third party, decrypt a store, read a private key, or print a secret or personal data.

## Look

**Code.** List the boundaries where data or callers enter: routes, webhooks, jobs, uploads, CLI arguments, model output. For each, follow one request to the data and note where identity, ownership, and input are checked. Try by hand, locally, whether caller A can read or change caller B's record.

Each fail states an input and the wrong result it gives, and ranks high (data exposure, bypass, injection), medium, or low. A pattern with no reachable input is a note, not a finding.

**Secrets.** Read the secrets schema, `.sops.yaml` or its equivalent, ignore rules, the code that builds connection URLs, and how each process gets its values. Recipient lines in an encrypted file are plain text: count them and leave the rest. Search the tree and the git history for key patterns, and report only the path and the kind of secret.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. For each, first write the test that sends the bad input and fails today, then fix. Do not widen a CORS, CSP, or allow-list rule to get green. Tell the user about any exposed secret. They rotate it, not you. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
