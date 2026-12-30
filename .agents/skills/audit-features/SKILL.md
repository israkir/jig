---
name: audit-features
description: "Audits shipped features: whether each does what the product claims, finishes its job, has right figures, and is easy to use. Use when the user asks to review or improve existing features as a product manager, or prove documented claims."
license: GPL-2.0
metadata:
  version: "2.3.3"
  category: audit
---

# Audit shipped features

The standard is `references/features-contract.md`. Read it first. Whether to build something new is `shape-feature`. One screen in depth is `audit-frontend`. Tracing a wrong figure to its cause is `audit-data`.

## Look

List the features a person can reach, with the purpose and the claims in the project's own words. When there are more than about ten, rank them by how much the product's goal depends on each, say where you stopped, and go deep rather than wide. When the user named one feature, take that one and judge all four sides of it: does it finish the job, does it keep its claims, are its figures right, and is it easy to use.

Use each one as its user would: do the job end to end on local data, then try it empty, partial, and failing. Follow one fact to every place it appears, and recompute the few figures the user relies on most (FEA9).

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Name in each proposed change the skill that would make it, so that the table is one ordered plan: fix-bug for a defect, audit-data for a wrong figure, improve-design for how it is shown or laid out, shape-feature for a missing capability.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A defect goes through the fix-bug skill. A wrong figure is traced with the audit-data skill before it is fixed. Anything that adds a capability goes to shape-feature. A right value in a form that hides its meaning goes to the improve-design skill. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
