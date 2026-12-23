---
name: refactor
description: "Restructures existing code without changing behaviour, in small steps that each stay green. Use when the user asks to refactor, split, rename, extract, move, or remove dead code. To tidy a change just made, use simplify-change."
license: GPL-2.0
metadata:
  version: "2.2.0"
  category: build
---

# Refactor

The standard is `references/refactor-contract.md`. Read it before moving code. Nothing a caller can see changes.

1. **Goal (REF1).** One line: what is wrong with the shape and what it becomes, plus the files in scope. For a vague request, propose this and wait.
2. **Pin (REF2).** Run the verify command. It must be green, otherwise use the fix-bug skill. Where no test would notice a change, run what it affects on real inputs and keep the output to compare after the last move. Add a test only where the write-tests skill says the behaviour is worth guarding.
3. **Move (REF4, REF6).** One named move at a time, then the fastest check that covers it. Revert a step that goes red. Place code where the project's own structure says, or `../audit-architecture/references/source-structure.md` where it is silent.
4. **Hold the line (REF3, REF5, REF7).** No fix, feature, upgrade, or public rename in the same change. No test edited to pass. Report bugs you find.
5. **Remove (REF8).** Delete dead code only with evidence that nothing reaches it, including other repositories and lookups by name.
6. **Finish.** Run the verify command again.

When the user has said there is no need to stay compatible, public names are in scope: change every caller in the same change and remove the old path, with no shims.

Stop and ask when a test has to change, two steps in a row were reverted, the scope has to grow, or the code cannot be pinned (REF11).

Report the goal, the moves, the verify result before and after, and what you left alone and why (REF12).
