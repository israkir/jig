---
name: audit-integration
description: "Audits an existing vendor client, SDK use, or webhook handler: pinned version, real responses, idempotency, signatures, timeouts. Use when the user asks to check a third-party integration already in the code. To add one, use integrate-service."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit a third-party integration

The standard is `references/service-contract.md`. Read it first.

## Look

Find each vendor client, its pinned version, webhook handlers, recorded fixtures, timeouts, and retries. Open the official reference for the pinned version and compare. One table per vendor product.

A sandbox request is the best evidence. Ask before sending one, use test mode only, and redact it. Never print a credential or decrypt the secrets store.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
