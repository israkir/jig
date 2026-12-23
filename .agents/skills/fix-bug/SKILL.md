---
name: fix-bug
description: "Finds the root cause of a failure from evidence and fixes it with a regression test. Use when the user reports a bug, error, crash, failing test, or wrong or intermittent behaviour, or asks to fix audit findings. If only the live server shows it, use investigate-production."
license: GPL-2.0
metadata:
  version: "2.2.0"
  category: build
---

# Fix a bug

The standard is `references/debugging-contract.md`. Read it before the first edit. Start from the failure and not from a story about the code.

1. **Reproduce it (BUG1, BUG2).** Find the smallest command, input, or click that shows it. Keep the output. State expected and actual, with expected taken from the spec. With no reproduction, say what evidence you need and stop.
2. **Find the cause (BUG3 to BUG6).** Read the whole error. When the cause is not evident, test one hypothesis at a time with the cheapest observation that separates them. The cause is a line, a setting, or a datum. Follow a wrong value back to the first place it is wrong, even into another repository.
3. **Write the failing test (BUG7).** Use the write-tests skill. See it fail for the reason you reproduced.
4. **Fix the cause (BUG8).** Make the smallest change that fits the project. When the cause is in another repository, ask before changing it. Search for the same mistake elsewhere and report it.
5. **Prove it.** Rerun the reproduction, the test, and the verify command. For an intermittent failure, report the rate before and after (BUG11). When bad data was already stored, say how to repair it.

With several bugs to fix, take them one at a time in order of harm, each with its own test. Continue past one that is blocked.

## Stop and ask

- Three hypotheses are ruled out with no new evidence (BUG9).
- The next step would change production, or needs a secret (BUG10).
- The code does what the spec says, and the spec is the problem. That is the shape-feature skill.
- Only a workaround is possible (BUG13). Say `WORKAROUND, not a fix`, the cause left in place, why, what can still fail, and the real fix. Apply it after approval.

## Report

Give the symptom, the cause with its evidence, the fix, the test, what was ruled out, and the commands with their results (BUG12). Say "root-cause fix" or "workaround". Name anything needed before users see it, such as a restart, release order, or backfill. An unconfirmed cause is a hypothesis.
