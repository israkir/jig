---
name: clean-project
description: "Clears what a project no longer needs: unused files, old config, stale docs, merged branches, worktrees. Use when the user asks to clean up a project or its branches. For dead code only, use refactor."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: build
---

# Clean a project

The result is a project with less in it that works as before, and docs that match it. The standard is `references/cleanup-contract.md`. Read it first. When the user names one kind of residue, such as branches, do that kind only.

1. **Start green (CLN1).** Note uncommitted work and run the project's verify command. If it is red, say so and ask before removing anything.
2. **Sweep.** Go through the table of places in the standard. Change nothing yet.
3. **Sort (CLN2, CLN3).** Every candidate is *unused* with proof, *unsure*, or *in use*. Try to prove each one is used before you call it unused. Age alone proves nothing.
4. **Ask once (CLN4, CLN5).** Send one numbered list of what needs an answer: the item, what you found, what is lost if you are wrong, and what you suggest. Group items that share an answer. Put branches, worktrees, and files git cannot restore in their own groups. While you wait, go on with what needs no answer.
5. **Remove (CLN6, CLN7).** One kind at a time, with the docs, links, config, and tests that only served it. Run the verify command after each group, and restore a group that turns it red.
6. **Correct the docs (CLN8).** Check what is left against the code, and fix what is wrong.
7. **Branches and worktrees (CLN9 to CLN12).** Last, and only those the user said yes to.
8. **Finish.** Search once more for the names of what you removed. Run the verify command again.

When the user asked only what could go, stop after step 3 and give the list. When there is nobody to answer, leave every unsure item and list it.

Report what was removed by kind, the docs corrected, the verify result before and after, each deleted branch with its commit id, and what was left and why. "Nothing to clean" is a valid result. When items are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
