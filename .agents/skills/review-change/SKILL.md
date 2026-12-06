---
name: review-change
description: Reviews a diff, branch, or pull request against the project's own contracts, with ranked findings that each carry evidence, and does not edit the change. Use when the user asks to review, check, or approve a change, branch, diff, or pull request.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.1"
  category: dev
  tags: review,diff,pull-request,quality
---

# Review a change

The standard is `references/review-contract.md`. Read it before judging a change. That file is the only copy. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file. The project's own contracts are the yardstick, not your taste.

Review, do not rewrite. Report findings and wait.

## Scope

Take the target from the user: the working tree, a branch against the default branch, a commit range, or a PR. Name the request behind it in one line (V1). When the intent is unclear, ask one question before reviewing.

## Procedure

1. **Read the intent and the diff (V1).** Run `git diff` against the base, or `gh pr diff` for a PR. Read the touched files in full where the diff alone hides the context.
2. **Load the project's standards (V2).** Read `AGENTS.md` and each contract it cites. Note which rule ids apply to what changed.
3. **Check correctness (V3).** For each changed behaviour, name an input and the result. Test the edges the change touches.
4. **Check the tests (V4).** Does a test fail without the change? Was any test skipped, removed, or weakened?
5. **Check the fix (V5).** Is it the root cause or a workaround? A workaround must be labelled.
6. **Check security, compatibility, dependencies, leftovers (V6 to V9).** A security or dependency concern that needs a full pass is handed to the audit-security or audit-dependencies skill, and named in the report.
7. **Run the verify command (V10).** `make check`, or the command `AGENTS.md` names. Report what it printed.
8. **Rank and report (V11, V12).**

## Report

```markdown
## Review: <target>
Intent: <one line>
Verdict: approve | approve with nits | changes requested
Verify: <command>, <result>

### Blockers
- <file:line> <rule id> — <evidence: input and wrong result> — <smallest fix>

### Should fix
- ...

### Nits (at most 3)
- ...

### Checked
<what you checked, and what you could not>
```

Leave an empty section out. Do not pad. Do not list more than three nits. A finding with no evidence goes under questions for the author, not under a severity.

## After the report

Make no edit (V13). When the user asks you to fix findings, fix them one at a time in the author's style, run the verify command again, and say which findings are resolved.

The review is unfinished while the verify command has not been run or its omission is stated.
