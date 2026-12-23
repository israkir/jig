---
name: audit-observability
description: "Audits logs, error responses, health and readiness checks, request ids, and alerts. Use when the user asks to check or improve logging, error shape, health endpoints, monitoring, or noisy or missing alerts."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit observability

The standard is `references/observability-contract.md`. Read it first. The test is whether a person could explain last week's failure from what was recorded.

## Look

Find the entry point, the log setup, the error handler, the health routes, and the alert rules. When the app runs locally, send one good request and one that fails, and read the response, its headers, and the log lines for both. Sample existing logs by level and message count, and look for failures logged as routine.

Report a leaked secret or personal value by its location only, and tell the user to rotate an exposed secret.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Extend the log helper and the error mapper the project has. A client that reads the current error shape keeps working. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
