# Debugging standard

This file is the standard an agent follows when it finds the cause of a failure. A project cites it from `AGENTS.md` and records only its own repro commands and log locations.

A fix is a claim about a cause. The claim stands only on evidence the agent observed, not on a plausible story read from the code.

| Id | Severity | Rule |
|----|----------|------|
| D1 | mandatory | Reproduce first. Record one command or input that shows the failure and the exact output. With no repro, the first work item is to get evidence (a log, a trace, the user's redacted run). Do not edit code to a guess. |
| D2 | mandatory | State expected against actual in one line each. The expected value comes from the requirement, the spec, or the official docs for the pinned version, not from reading the code under suspicion. |
| D3 | mandatory | Read the real error in full before forming a hypothesis: the message, the stack, the failing request and response, the log lines around it. Large output is narrowed with `grep` or `tail` and cited by line, not pasted. |
| D4 | mandatory | List at least two hypotheses. For each, name the cheapest observation that would separate it from the others. Test one at a time and change one thing at a time. Record each result, including the ones that rule a hypothesis out. |
| D5 | mandatory | Narrow the search by bisection: `git bisect`, a minimal input, disabling half of the pipeline, or a pinned older dependency. Prefer a mechanical narrowing to more reading. |
| D6 | mandatory | Fix the cause, not the symptom. Keep asking why until the answer is a specific line, config, or datum. A longer timeout, a sleep, a retry, a swallowed exception, a skipped check, a special case for the failing input, or a patched test is a workaround, not a fix, unless the cause is that timeout, wait, or retry policy. |
| D7 | mandatory | Before the fix, write a regression test that fails with the failure the repro shows. It follows `../../write-tests/SKILL.md` and its `Guards:` line. After the fix it passes. A test is never skipped, deleted, or weakened to get green. |
| D8 | mandatory | The fix is the smallest change that removes the cause, written in the project's own conventions: the structure, naming, error envelope, test tier, and standards `AGENTS.md` and its cited contracts name. Read them before editing. A fix that works but breaks a convention is not done. Unrelated cleanup is a separate change. Remove every debug print, temporary log, and scratch file before finishing. |
| D9 | mandatory | Bound the work. After three hypotheses ruled out, or the same command run twice with the same result, stop. Report what is ruled out and what is known, then ask the user. Do not loop, widen scope, or restart from scratch. |
| D10 | mandatory | Debugging stays out of production. Do not run a destructive command (`drop`, `reset --hard`, `rm -rf`, `kubectl delete`), read production data, decrypt a secrets store, or print a secret to get a clue. Ask for a redacted log or a sandbox run instead. |
| D11 | mandatory | A failure that is intermittent is run enough times to state its rate (for example 7 of 20). A fix is verified by the same number of runs with zero failures. A single green run proves nothing. |
| D12 | mandatory | Report: the symptom, the repro, the root cause with its evidence, the fix, the regression test, what was ruled out, and how it was verified. A cause the agent could not confirm is reported as a hypothesis, not as fact. A report states whether the change is a root-cause fix or a workaround, in those words. |
| D13 | mandatory | A workaround is never applied silently. When the root cause cannot be fixed now (it is in a vendor, needs a product decision, needs production access, or is out of scope), say so plainly before any edit: label the change `WORKAROUND`, name the root cause it leaves in place, what it costs and risks, and what the real fix would be. Apply it only after the user approves. Record the workaround as a `WORKAROUND` line under `## Exceptions` in `AGENTS.md` (`<what>: <reason>, review <date>`) with the real fix as a follow-up in the place the project tracks work, and mark it in the code with a comment that names it. |

## Evidence

D1: the repro command and its output. D2: the expected and actual lines. D3: the cited log lines. D4: the hypothesis log. D5: the bisect range or minimal input. D6: the line or config that causes it. D7: the test name and its failing output before the fix. D8: the diff. D9: the stop report. D10: no destructive command in the transcript. D11: the run counts. D12: the report. D13: the `WORKAROUND` label, the user's approval, and the recorded follow-up.

A trivial failure whose cause is visible in the error itself (a typo in a name, a missing import) skips D4 and D5 and keeps D1, D7, and D8.
