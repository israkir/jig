---
name: deliver-feature
description: "Takes an agreed feature or plan through to a tested, working change. Use when the user asks to build, implement, or ship a feature or an approved plan. If it is unclear what to build, use shape-feature. For a bug, use fix-bug."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: build
---

# Deliver a feature

The result is a change that works in the running app, guarded by tests, with proof the user can rerun.

## Agree once

Look in the repository first: `AGENTS.md`, the docs it links, the decision log, and the code the change touches. Then choose:

- **Already agreed.** The user approved a plan or a brief, or the request is small and clear. State in one line what you will build and start.
- **Not agreed.** The goal is vague, the scope is large, or the risk is high. Send one message with the brief from the shape-feature skill and, where two honest designs exist, the options from the record-decision skill. Wait for one answer to both.

High risk means it rewrites or deletes stored data, changes sign-in or permissions, handles money, breaks a published contract, or cannot be undone.

## Build

1. Turn each acceptance example into a test with the write-tests skill, before the code it guards.
2. Build only what was agreed, in the project's structure and conventions. Extend what exists. List anything else worth doing at the end and leave it undone.
3. Keep going until every agreed item is done. Stop early only for a decision that is the user's, or before a risky step they have not approved.
4. If the work spans repositories, read each one's `AGENTS.md`, keep one change per repository, and note the order they must be released in.

## Prove it

1. Run the project's verify command.
2. Use the feature in the running app as its user would, including one empty or failing case. Confirm the running process has the new code.
3. Check your own diff with the review-change skill. For a high-risk change, give that review to a fresh agent when the tool allows it.
4. Update the docs the change made untrue.

Report what works now, the commands you ran with their results, what you could not check, and what the user must do, such as a restart, a migration, or a backfill. Commit only when asked.
