---
name: audit-architecture
description: "Audits boundaries, ownership, coupling, concurrency, retries, queues, and whether the code still matches recorded decisions. Use when the user asks to assess the architecture, find structural problems, races, or duplicate effects. To choose a new design, use record-decision."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit the architecture

The standard is `references/architecture-contract.md`. Read it first. Where files belong is `audit-source-structure`.

## Look

Read the decision log, the entry points, and the contracts between components, including other repositories the product depends on. Then take one real feature and one real failure and follow each across every component it touches. Note each place a fact is written, each call that can fail, and each place the same rule is computed twice.

A finding names the change that was harder, or the failure that is possible, because of it. A pattern you would have chosen differently is not a finding.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A change with more than one honest design goes to the record-decision skill. A restructure goes to the refactor skill. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
