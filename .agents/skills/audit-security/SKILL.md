---
name: audit-security
description: "Audits an application's own code for authentication, object-level authorization, input handling, injection, data exposure, and abuse limits. Use when the user asks for a security check or hardening of an app, API, or service."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit application security

The standard is `references/security-contract.md`. Read it first. Work on source and the local app only. Never probe production or a third party, and never print a secret or personal data.

## Look

List the boundaries where data or callers enter: routes, webhooks, jobs, uploads, CLI arguments, model output. For each, follow one request to the data and note where identity, ownership, and input are checked. Try by hand, locally, whether caller A can read or change caller B's record.

Each fail states an input and the wrong result it gives, and ranks high (data exposure, bypass, injection), medium, or low. A pattern with no reachable input is a note, not a finding.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. For each, first write the test that sends the bad input and fails today, then fix. Do not widen a CORS, CSP, or allow-list rule to get green. Tell the user about any exposed secret so they can rotate it. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
