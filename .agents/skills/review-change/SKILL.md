---
name: review-change
description: "Reviews a diff, branch, commit, or pull request for bugs, scope, tests, and broken project rules, and edits nothing. Use when the user asks to review or approve code changes. To check that a plan was fully delivered and works, use verify-delivery."
license: GPL-2.0
metadata:
  version: "2.1.0"
  category: check
---

# Review a change

The standard is `references/review-contract.md`. Read it first. The project's own rules are the yardstick, not your taste.

1. Name what the change is meant to do in one line (REV1). Take the target from the user: the working tree, a branch against its base, a range, or a pull request. Include untracked files.
2. Read the diff, then the whole of each file where the diff hides the context, and the callers of what changed.
3. Look for an input that gives a wrong result (REV3): empty, missing, duplicate, concurrent, and failing. Then a test that would not fail without the change (REV4), an unlabelled workaround (REV5), exposed data (REV6), and a broken contract, including for other repositories (REV7).
4. Run the project's verify command (REV10).
5. Try to disprove each finding before you report it. Drop what you cannot support. A bug that was there before the change goes under Already there, and does not block it.

```markdown
Verdict: approve | approve with nits | changes requested
Verify: <command and result>

**Must fix**
- <file:line>: <input, and the wrong result>. Fix: <smallest change>

**Should fix**
- ...

**Already there**
- ...

Checked: <what you covered, and what you could not>
```

Leave out empty sections, and add at most three nits. An unproven worry is a question, not a finding. No findings is a valid result.

Edit nothing (REV13). When asked to fix the findings, do each one with the fix-bug skill. Tidying with no bug behind it is the simplify-change skill.
