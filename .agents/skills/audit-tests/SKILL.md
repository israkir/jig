---
name: audit-tests
description: "Audits a test suite for missing guards, tests that cannot fail, mocks of own code, duplicates, and slow runs. Use when the user asks to check, prune, or speed up tests. To add a test, use write-tests."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit tests

The standard is `references/testing-contract.md`. Read it first. A coverage percentage is not a finding.

## Look

Count before you read. Collect tests per directory, the slowest fifteen, and the number of patches or mocks per file. Open only the files that are slow, mock-heavy, or very large. List the product's rules that would hurt most if broken, and find the test that guards each.

For the few highest-risk ones (auth, money, data integrity), break the guarded line, see the test fail, and revert at once. Check that CI runs the same command and collects tests.

In the report, the rows are per file or group: keep, merge, rewrite, or delete, with the reason. A deletion says what still guards that behaviour.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Run the full suite once before and once after, and report the test count and time of each. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
