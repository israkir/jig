# Change review standard

This file is the standard an agent follows when it reviews a change before it lands. A project cites it from `AGENTS.md` and records only its own verify command and any contracts a reviewer must also apply.

A review is a set of findings, each backed by evidence. An opinion without a failing input, a broken rule, or a missing check is not a finding.

| Id | Severity | Rule |
|----|----------|------|
| V1 | mandatory | Review what changed against what was asked. Read the request, the diff, and the files the diff touches. Name the intent in one line. A change that does more than the intent is scope creep, and a change that does less is incomplete. |
| V2 | mandatory | Apply the project's own standards. Read `AGENTS.md` and each contract it cites, and check the diff against the rule ids that apply. A finding that rests on a rule names its id. A style preference with no rule behind it is not a finding. |
| V3 | mandatory | A correctness finding carries a concrete input and the wrong result. If you cannot name both, it is a question for the author, not a finding. Check the edges the diff changes: empty, missing, duplicate, concurrent, and failure paths. |
| V4 | mandatory | Behaviour that changed has a test that would fail without the change, at the lowest tier that can catch it, following `../../write-tests/SKILL.md`. A test that was skipped, deleted, or weakened, or an assertion loosened to pass, is a finding. |
| V5 | mandatory | A fix addresses the root cause. A retry, a sleep, a special case for one input, a swallowed exception, or a patched test is a workaround. It is acceptable only when the change is labelled `WORKAROUND`, names the root cause left in place, and records the real fix. An unlabelled workaround is a finding. |
| V6 | mandatory | Security and data: no secret, token, or personal data in source, logs, fixtures, or the diff. Check new input handling, authorization on new routes, and queries built from input. Anything touching a secret follows the secrets standard. |
| V7 | mandatory | Compatibility: a changed public route, schema, message, config key, or exported name is a contract change. It needs a migration or version note, or it is a finding. |
| V8 | mandatory | Dependencies and generated files: a new or bumped dependency is justified and pinned, and its changelog is read. Lockfiles and generated files change only with their source. |
| V9 | mandatory | Nothing is left behind: debug prints, commented-out code, scratch files, unrelated reformatting, and TODOs with no owner or place to track them. |
| V10 | mandatory | Run the project's verify command. Report what it printed. A review that did not run it says so and does not approve. |
| V11 | mandatory | Findings are ranked: `blocker` (wrong, unsafe, or breaks a rule), `should-fix` (real but not breaking), `nit` (optional, at most three). Each finding gives the file and line, the evidence, the rule or scenario, and the smallest change that resolves it. |
| V12 | mandatory | The verdict is `approve`, `approve with nits`, or `changes requested`. Any blocker means `changes requested`. Say what you did not review or could not verify. A clean review lists what was checked, not only that nothing was found. |
| V13 | mandatory | The reviewer does not edit the change unasked. It reports. Fixes are applied only when the user asks, one finding at a time, in the author's style. |

## Evidence

V1: the intent line. V2: rule ids cited. V3: input and wrong result. V4: the test that fails without the change. V5: the `WORKAROUND` label or the root cause. V6 to V9: file and line. V10: the command and its output. V11 and V12: the ranked list and the verdict. V13: no edits in the transcript before the user asks.

A change that only touches docs or comments skips V3, V4, and V7 and keeps V1, V2, V9, and V10.
