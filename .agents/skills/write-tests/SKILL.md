---
name: write-tests
description: "Writes a test that guards one named break in product behaviour, at the cheapest level that can catch it. Use when the user asks to add a test or cover a behaviour. To review or prune a suite, use audit-tests."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: build
---

# Write tests

The standard is `../audit-tests/references/testing-contract.md`. Read it before adding a test.

1. Name the break in a one-line `Guards:` comment: an input and a wrong result. When you cannot name both, do not write the test.
2. Pick the lowest level that can catch it.
3. Take the expected value from the requirement or a worked example, never from the code's current output.
4. Fake only what crosses the process boundary. A fake behaves like the real thing in the way that matters to this break. One that ignores its arguments can hide the bug.
5. See the test fail for the named reason, then make it pass. For behaviour that already works, break the line once to see it fail, and revert.
6. When the change touches a contract another component reads, cover both sides (TST4). When it touches a call to another service, cover its timeout or failure (TST5).

A refactor, copy, style, docs, or config change needs no new test.

Never skip, delete, or loosen a test to get green. When a test contradicts a new requirement, rewrite it and name the requirement.

Run only the affected tests while working, then the project's verify command once. Report both.
