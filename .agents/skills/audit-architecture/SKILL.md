---
name: audit-architecture
description: "Audits system design and code layout: boundaries, ownership, coupling, concurrency, retries, layers, and where a module belongs. Use when the user asks to assess the architecture or folder structure, or find races or duplicate effects. To choose a new design, use compare-designs."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit the architecture

There are two standards. Read the one the request needs, or both for a general check:

- How components divide the work and fail: `references/architecture-contract.md`.
- Where code lives: `references/source-structure.md`. A layout the project has documented and follows wins over it.

When the question is only where one thing goes, answer with the path and the reason, and stop.

## Look

**Design.** Read the recorded decisions if there are any, the entry points, and the contracts between components, including other repositories the product depends on. Then take one real feature and one real failure and follow each across every component it touches. Note each place a fact is written, each call that can fail, and each place the same rule is computed twice.

**Layout.** List the top-level tree, then open the composition root, one route, and one page. Imports decide which layer a module belongs to, not its folder name. Search for framework imports in domain code, queries in routes, and settings read outside the config module.

A finding names the change that was harder, or the failure that is possible, because of it. A pattern you would have chosen differently is not a finding.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A change with more than one honest design goes to the compare-designs skill. Moving or restructuring code goes to the refactor skill. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
