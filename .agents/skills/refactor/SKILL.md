---
name: refactor
description: Restructures code without changing its behaviour, pinning behaviour with tests first and working in small reverted-on-red steps. Use when the user asks to refactor, clean up, restructure, rename, extract, move, or simplify code.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.1"
  category: dev
  tags: refactor,cleanup,structure,tests
---

# Refactor

The standard is `references/refactor-contract.md`. Read it before moving code. That file is the only copy. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file. Pin behaviour with the write-tests skill, and place code with `../audit-source-structure/references/source-structure.md`.

A refactor changes structure and nothing a caller can see. If anything observable changes, it is not a refactor.

## Procedure

1. **State the goal (F1).** One line: the smell and the target shape. List the files in scope. If the request is vague ("clean this up"), propose the goal and scope, and wait for the user.
2. **Pin behaviour (F2).** Run the project's verify command (`make check`, or the command `AGENTS.md` names) and record that it is green. If it is red, stop and use the debug skill. For code with no test that would catch a change, write a characterization test that records today's real output, run it, and keep it.
3. **Read the project's way (F6).** `AGENTS.md` and the contracts it cites say where code belongs and how it is named.
4. **Move in small steps (F4).** Each step is one named move. After each one run the fastest check that covers it. If a check goes red, revert that step and do not patch forward.

   | # | Move | Files | Check | Result |
   |---|------|-------|-------|--------|

5. **Hold the line (F3, F5, F7).** No bug fix, feature, upgrade, or public rename in this change. No test edited to get green. A bug you find goes in the report.
6. **Verify (F4).** Run the verify command at the end of each group of steps and once more at the end.

## Stop conditions

Stop and ask the user when (F11):

- a test must change to stay green, other than the approved exception in F5;
- two steps in a row were reverted;
- the scope has to grow beyond the listed files;
- the code cannot be pinned (F9);
- you find a bug (use the debug skill), a product question (use the product-manager skill), or two honest design paths (use the design-change skill).

The stop report names what was tried, what stayed green, and the one thing you need.

## Report

State: the goal, the scope, the characterization tests added, the moves in order, the verify result before and after, what was left alone and why, and what you found on the way. Write "behaviour unchanged" only when the final green run backs it. Claim no performance change without a measurement before and after.

The refactor is unfinished while a test was changed to pass, or the verify command was not green before the first edit and after the last.
