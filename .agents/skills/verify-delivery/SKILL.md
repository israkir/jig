---
name: verify-delivery
description: "Checks that work reported as done really is, against its plan or request, in the code, the running app, and production, and lists the gaps. Use when the user asks if a plan was fully implemented, if a change really works, to check another agent's work, or what is left."
license: GPL-2.0
metadata:
  version: "2.1.0"
  category: check
---

# Verify a delivery

"Done" is a claim. Check each item where a user would meet it, and find what is missing. Edit nothing until asked.

## Collect the claims

Find the plan: the one the user names, a plan file, an issue, a decision log if there is one, or the last commits. With no plan, the request and the diff are the claim. Turn it into a list of items, each with a result you could observe. Add what the plan implies and people forget: migrations, backfills, config, docs, removed old paths, and restarts.

Note the state of the work: committed or not, in which repositories, and whose changes they are. If files change while you check, someone is still working: say so, and name the state you checked.

## Check each item

Go down the list and stop at the first level that fails:

1. **In the code.** It exists, it is reachable, and the old path is gone if the plan said so. A test guards it and would fail without it.
2. **Running.** If it is not running, start it locally the way the project documents. The process has this code. Compare its start time or version with the change. A worker or server started earlier proves nothing.
3. **Working.** Do the thing in the app, the CLI, or with a read-only query on real data. Include the case that started the work.
4. **Live**, when it was released. The deployed version contains the change, and the symptom has stopped over a fair period. Read only, and only when the user asked about production or named the host.

Then look for what the plan did not foresee: edge cases, a new slowdown, a second place with the same problem, a rule of the project that the work breaks.

Run the project's verify command yourself. Another agent's report is not evidence.

## Report

Start with the answer: complete, or what is missing.

| Item | Result | Evidence |
|------|--------|----------|

Result is done, partly, missing, or unproven. Group the ones that are done. Then list the gaps in order of harm, each with the smallest change that closes it, and what you could not check. Separate a gap in the agreed work from a new idea.

When the user asks for a plan to finish, include only the gaps. When they say go ahead, close them with the fix-bug or deliver-feature skill, then check those items again.
