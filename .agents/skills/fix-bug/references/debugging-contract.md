# Debugging standard

This file is the standard an agent follows when it finds the cause of a failure.

A fix is a claim about a cause. The claim stands only on evidence the agent observed, not on a plausible story read from the code.

| Id | Severity | Rule |
|----|----------|------|
| BUG1 | mandatory | Reproduce first. Record one command or input that shows the failure and the exact output. With no repro, the first work item is to get evidence (a log, a trace, the user's redacted run). Do not edit code to a guess. |
| BUG2 | mandatory | State expected against actual in one line each. The expected value comes from the requirement, the spec, or the official docs for the pinned version, not from reading the code under suspicion. |
| BUG3 | mandatory | Read the real error in full before forming a hypothesis: the message, the stack, the failing request and response, the log lines around it. Large output is narrowed with `grep` or `tail` and cited by line, not pasted. |
| BUG4 | mandatory | When the evidence does not already name the cause, list at least two hypotheses and, for each, the cheapest observation that separates it from the others. Test one at a time and change one thing at a time. Record what each test ruled out. |
| BUG5 | recommended | Narrow by bisection before reading more code: `git bisect`, a minimal input, disabling half of the pipeline, or a pinned older dependency. |
| BUG6 | mandatory | Fix the cause, not the symptom. Keep asking why until the answer is a specific line, config, or datum. A longer timeout, a sleep, a retry, a swallowed exception, a skipped check, a special case for the failing input, or a patched test is a workaround, not a fix, unless the cause is that timeout, wait, or retry policy. |
| BUG7 | mandatory | Before the fix, write a regression test that fails with the failure the repro shows. It follows `../../audit-tests/references/testing-contract.md` and its `Guards:` line. After the fix it passes. A test is never skipped, deleted, or weakened to get green. |
| BUG8 | mandatory | The fix is the smallest change that removes the cause, written in the project's own conventions: the structure, naming, error envelope, test tier, and standards `AGENTS.md` and the docs it links name. Read them before editing. A fix that works but breaks a convention is not done. Unrelated cleanup is a separate change. Remove every debug print, temporary log, and scratch file before finishing. |
| BUG9 | mandatory | Bound the work. After three hypotheses are ruled out with no new evidence, stop and report what is known, what is ruled out, and the one thing you need. Do not repeat a command that already gave the same answer or restart from scratch. |
| BUG10 | mandatory | Local debugging does not change production. Reading production (logs, metrics, read-only queries) is allowed when the user asked for it or named the host, and follows the investigate-production skill. Never run a destructive command (`drop`, `reset --hard`, `rm -rf`, `kubectl delete`), decrypt a secrets store, or print a secret or personal data to get a clue. |
| BUG11 | mandatory | An intermittent failure is run enough times to state its rate (for example 7 of 20). The fix is verified by enough clean runs that the old rate would almost surely have shown a failure. A single green run proves nothing. |
| BUG12 | mandatory | Report: the symptom, the repro, the root cause with its evidence, the fix, the regression test, what was ruled out, and how it was verified. A cause the agent could not confirm is reported as a hypothesis, not as fact. A report states whether the change is a root-cause fix or a workaround, in those words. |
| BUG13 | mandatory | A workaround is never applied silently. When the root cause cannot be fixed now (it is in a vendor, needs a product decision, needs production access, or is out of scope), say so plainly before any edit: label the change `WORKAROUND`, name the root cause it leaves in place, what it costs and risks, and what the real fix would be. Apply it only after the user approves. Record the workaround as a `WORKAROUND` line under `## Exceptions` in `AGENTS.md` (`<what>: <reason>, review <date>`) with the real fix as a follow-up in the place the project tracks work, and mark it in the code with a comment that names it. |

## Evidence

BUG1: the repro command and its output. BUG2: the expected and actual lines. BUG3: the cited log lines. BUG4: what was tested and ruled out. BUG5: the bisect range or minimal input. BUG6: the line or config that causes it. BUG7: the test name and its failing output before the fix. BUG8: the diff. BUG9: the stop report. BUG10: no destructive command in the transcript. BUG11: the run counts. BUG12: the report. BUG13: the `WORKAROUND` label, the user's approval, and the recorded follow-up.

A trivial failure whose cause is visible in the error itself (a typo in a name, a missing import) skips BUG4 and BUG5 and keeps BUG1, BUG7, and BUG8.
