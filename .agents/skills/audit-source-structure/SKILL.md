---
name: audit-source-structure
description: "Audits where code lives: service folders, Python packages, API layers, and the Next.js tree. Use when the user asks where a module belongs or whether the source layout is right. To move code, use refactor."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit the source structure

The standard is `references/source-structure.md`. Read it first. A layout the project has documented and follows wins over this one.

## Look

List the top-level tree, then open the composition root, one route, and one page. Imports decide which layer a module belongs to, not its folder name. Search for framework imports in domain code, queries in routes, and settings read outside the config module.

When the question is only where one thing goes, answer it with the path and the reason, and stop.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Moving code follows the refactor skill. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
