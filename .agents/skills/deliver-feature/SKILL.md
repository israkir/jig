---
name: deliver-feature
description: "Takes an agreed feature or plan to a tested, working change. Use when the user asks to build or implement a feature or an approved plan. If what to build is unclear, use shape-feature. For a bug, use fix-bug. To put it live, use release-project."
license: GPL-2.0
metadata:
  version: "2.4.0"
  category: build
---

# Deliver a feature

The result is a change that works in the running app, guarded by tests, with proof the user can rerun.

## Agree once

Look in the repository first: `AGENTS.md`, the docs it links, a decision log if there is one, and the code the change touches. Search the parts in parallel. Then choose:

- **Already agreed.** The user approved a plan or a brief, or the request is small and clear. State in one line what you will build and start.
- **Not agreed.** The goal is vague, the scope is large, or the risk is high. Send one message with the brief from the shape-feature skill and, where two honest designs exist, the options from the compare-designs skill. Wait for one answer to both.

High risk means it rewrites or deletes stored data, changes sign-in or permissions, handles money, breaks a published contract, or cannot be undone.

## Build

1. Run the project's verify command before the first edit, so that a failure that was already there is known and reported. List the agreed items where the user can see them, and mark each one as it is finished.
2. Turn each acceptance criterion into a test with the write-tests skill, before the code it guards. If a criterion proves wrong or cannot be met, say so and ask. Do not reword it to fit what was built.
3. Build only what was agreed, in the project's structure and conventions. Extend what exists. For a new screen, or a new part of one, read `../improve-design/references/visual-contract.md` before you lay it out, and settle who reads it, what they need, and the form of each fact. List anything else worth doing at the end and leave it undone.
4. Keep going until every agreed item is done. Stop early only for a decision that is the user's, or before a risky step they have not approved.
5. If the work spans repositories, ask before changing one the user did not name, read each one's `AGENTS.md`, keep one change per repository, and note the order they must be released in.

## Prove it

1. Run the project's verify command.
2. Use the feature in the running app as its user would, including one empty or failing case. Confirm the running process has the new code. For a new screen, or a new part of one, look at each new panel at a phone and a desktop width and ask where its answer comes from. When it comes from a sentence and a visual, a number, or a table would give it sooner (VIS3, VIS30), build that form now, and move or shorten the explanation by VIS20. Warnings stay in view.
3. Tidy your own diff with the simplify-change skill, then check it with the review-change skill. For a high-risk change, give the review to a second agent that has not seen your reasoning. Where there is none, reread the diff from the top as if someone else wrote it.
4. Update the docs the change made untrue.

Report what works now, the commands you ran with their results, what you could not check, and what the user must do, such as a restart, a migration, or a backfill. Commit only when asked, with the commit skill. Put it live only when asked, with the release-project skill.
