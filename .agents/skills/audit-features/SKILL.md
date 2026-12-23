---
name: audit-features
description: "Audits shipped features: whether each does what the product claims, finishes its job, and avoids duplication and friction. Use when the user asks to review current features as a product manager, harden what exists, or prove documented claims, without adding features."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit shipped features

The standard is `references/features-contract.md`. Read it first. Whether to build something new is `shape-feature`. One screen in depth is `audit-frontend`. A wrong figure is `audit-data`.

## Look

List the features a person can reach, with the purpose and the claims in the project's own words. When there are more than about ten, rank them by how much the product's goal depends on each, say where you stopped, and go deep rather than wide.

Use each one as its user would: do the job end to end on local data, then try it empty, partial, and failing. Follow one fact to every place it appears.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A defect goes through the fix-bug skill. Anything that adds a capability goes to shape-feature. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
