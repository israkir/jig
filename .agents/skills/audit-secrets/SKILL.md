---
name: audit-secrets
description: "Audits how secrets are stored, encrypted, injected, and kept from agents, against a SOPS and age standard. Use when the user asks to check secrets management, .env files, key recipients, or rotation."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit secrets

The standard is `references/secrets-contract.md`. Read it first. Never decrypt a store, read a private key, or print a value.

## Look

Read the secrets schema, `.sops.yaml`, ignore rules, the code that builds connection URLs, and how each process gets its values. Recipient lines in an encrypted file are plain text: count them and leave the rest. Search the tree and the git history for key patterns, and report only the path and the kind of secret.

A project on another secret manager is judged on the same outcomes: encrypted, least access, separate production, not readable by agents.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. The user rotates an exposed secret. You do not. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
