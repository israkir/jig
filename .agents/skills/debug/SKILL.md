---
name: debug
description: Finds the root cause of a failure from a reproduction and observed evidence, then fixes it with a regression test and a bounded number of attempts. Use when the user reports a bug, a failing test, an error, a crash, or behaviour that is wrong or intermittent.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.2.0"
  category: dev
  tags: debug,bugs,root-cause,regression
---

# Debug

The standard is `references/debugging-contract.md`. Read it before changing code to fix a failure. That file is the only copy. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file. The regression test follows the write-tests skill. When logs, the error envelope, or health checks are missing, use the audit-observability skill so the evidence exists.

Do not start from the code and tell a story. Start from the failure and observe it.

## Procedure

1. **Reproduce (D1).** Find or write the smallest command or input that shows the failure. Run it and keep the exact output. If you cannot reproduce, say what evidence you need and stop.
2. **State expected and actual (D2).** One line each, expected taken from the spec or docs.
3. **Read the evidence (D3).** The full error, the stack, the request and response, the surrounding log lines. Narrow large output and cite lines.
4. **Hypothesise (D4).** Write at least two, each with the cheapest observation that separates it from the others. Test one at a time. Keep this log in your reply.

   | # | Hypothesis | Observation | Result |
   |---|------------|-------------|--------|

5. **Narrow (D5).** Bisect with `git bisect`, a minimal input, or by disabling half of the pipeline.
6. **Find the cause (D6).** Name the line, config, or datum. A sleep, a retry, or a swallowed exception is not a cause.
7. **Test first (D7).** Write the regression test, run it, and confirm it fails with the failure from step 1. Then fix the cause and confirm it passes.
8. **Fix it the project's way (D8).** Read `AGENTS.md` and the contracts it cites before editing. Put the change where the structure standard says, use the project's error envelope, naming, and test tier. Do not add a special case, a retry, or a sleep to make the symptom disappear.
9. **Clean up (D8).** Remove debug output and scratch files. Keep the diff to the fix and its test.

## Stop conditions

Stop and ask the user when:

- three hypotheses are ruled out, or the same command gave the same result twice (D9);
- the next observation needs production, a secret, or a destructive command (D10);
- only a workaround is available (see below);
- the cause is a product decision, not a defect (the spec and the behaviour disagree). Use the product-manager skill for that.

The stop report names what is known, what is ruled out, and the one thing you need.

## Workarounds

A workaround is allowed only when the root cause cannot be fixed now (D13). Before any edit, tell the user in plain words:

```text
WORKAROUND, not a fix.
Root cause left in place: <what and where>
Why not fixed now: <vendor, product decision, access, scope>
Cost and risk: <what it hides, what can still fail>
Real fix: <what it would take>
```

Wait for approval. After approval, mark the code with a comment that says `WORKAROUND` and names the root cause, and record the `WORKAROUND` line under `## Exceptions` in `AGENTS.md` with a review date, and the real fix as a follow-up where the project tracks work. Never present a workaround as the fix.

## Intermittent failures

Run the repro enough times to state the failure rate (D11). After the fix, run it the same number of times with zero failures. Report both counts.

## Verify

Run the project's verify command (`make check`, or the command `AGENTS.md` names) and report what it printed. Then report using D12: symptom, repro, root cause with evidence, fix, regression test, ruled out, verification. Say "root-cause fix" or "workaround" in those words. A cause you did not confirm is a hypothesis, and you say so.

The fix is unfinished while the regression test has not been seen to fail first, or while a workaround is not labelled and approved.
