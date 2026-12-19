---
name: simplify-change
description: "Tidies code that was just written: reuses what exists, removes needless layers and repetition, and keeps the behaviour. Use when the user asks to simplify, shorten, or polish recent changes or a diff. For older code, use refactor. For bugs, use review-change."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: build
---

# Simplify a change

The result is the same change with less to read. The scope is the diff: the uncommitted work, or the branch or range the user names. Code the change did not touch stays as it is.

1. **Start green.** Run the project's verify command. If it is red, say so and stop: fix that first with the fix-bug skill.
2. **Look from three sides**, reading whole files and not only the hunks:
   - *Reuse.* Search the project for a helper, type, or component that already does this. A second copy of one is the most common fault in generated code.
   - *Simplicity.* An abstraction with one user, an option nobody passes, a fallback for a case that cannot happen, state that could be computed, deep nesting, and a comment that repeats the code.
   - *Cost.* The same work done twice, a query or request in a loop, and independent calls made one after another.
3. **Apply** what makes the code plainly better, in the style around it. Fewer lines is not the goal: keep a name or a step that helps a reader. Keep checks at a trust boundary, error handling that can trigger, and every test.
4. **Skip** what is a matter of taste, and whatever would change a result, an error, or a public name. Report a bug you find and leave it.
5. **Prove it.** Run the verify command again. Undo a step that turns it red.

Report what was simplified and what you left and why, in a few lines, with the verify result. "Already simple" is a valid result.
