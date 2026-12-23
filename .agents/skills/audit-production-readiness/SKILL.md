---
name: audit-production-readiness
description: "Audits release, rollback, backup and restore, alerting, runbook, limits, objectives, and cost, and returns READY or NOT READY. Use when the user asks whether a service is ready to ship or can be rolled back, restored, or run more cheaply. For a live problem, use investigate-production."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit production readiness

The standard is `references/production-readiness-contract.md`. Read it first. When the user asked about one part, such as backups, audit that part and give no overall verdict.

## Look

Read the deploy scripts, compose or platform config, migrations, backup jobs, alert rules, and runbook. Documents say what should happen. Ask for, or use if the user has given it, read-only access to see what does: the running version, restart counts, the newest backup, the last restore, memory against limits, free disk.

A rule checked only in files is unproven, not passed.

## Report

Start with `READY` or `NOT READY` and the findings that decide it.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Anything that touches production waits for its own approval, naming the host and the command. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
