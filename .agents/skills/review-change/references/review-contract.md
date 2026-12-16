# Change review standard

This file is the standard an agent follows when it reviews a change before it lands.

A review is a set of findings, each backed by evidence. An opinion without a failing input, a broken rule, or a missing check is not a finding.

| Id | Severity | Rule |
|----|----------|------|
| REV1 | mandatory | Review what changed against what was asked. Read the request, the diff, and the files the diff touches. Name the intent in one line. A change that does more than the intent is scope creep, and a change that does less is incomplete. |
| REV2 | mandatory | Apply the project's own standards. Read `AGENTS.md` and the docs it links for the area the diff touches. A finding that rests on a rule names it. A style preference with no rule behind it is not a finding. |
| REV3 | mandatory | A correctness finding carries a concrete input and the wrong result. If you cannot name both, it is a question for the author, not a finding. Check the edges the diff changes: empty, missing, duplicate, concurrent, and failure paths. |
| REV4 | mandatory | Behaviour that changed has a test that would fail without the change, at the lowest tier that can catch it, following `../../audit-tests/references/testing-contract.md`. A test that was skipped, deleted, or weakened, or an assertion loosened to pass, is a finding. |
| REV5 | mandatory | A fix addresses the root cause. A retry, a sleep, a special case for one input, a swallowed exception, or a patched test is a workaround. It is acceptable only when the change is labelled `WORKAROUND`, names the root cause left in place, and records the real fix. An unlabelled workaround is a finding. |
| REV6 | mandatory | Security and data: no secret, token, or personal data in source, logs, fixtures, or the diff. Check new input handling, authorization on new routes, and queries built from input. Anything touching a secret follows the secrets standard. |
| REV7 | mandatory | Compatibility: a changed public route, schema, message, config key, or exported name is a contract change. It needs a migration or version note, or it is a finding. |
| REV8 | mandatory | Dependencies and generated files: a new or bumped dependency is justified and pinned, and its changelog is read. Lockfiles and generated files change only with their source. |
| REV9 | mandatory | Nothing is left behind: debug prints, commented-out code, scratch files, unrelated reformatting, and TODOs with no owner or place to track them. |
| REV10 | mandatory | Run the project's verify command. Report what it printed. A review that did not run it says so and does not approve. |
| REV11 | mandatory | Findings are ranked: `blocker` (wrong, unsafe, or breaks a rule), `should-fix` (real but not breaking), `nit` (optional, at most three). Each finding gives the file and line, the evidence, the rule or scenario, and the smallest change that resolves it. |
| REV12 | mandatory | The verdict is `approve`, `approve with nits`, or `changes requested`. Any blocker means `changes requested`. Say what you did not review or could not verify. A clean review lists what was checked, not only that nothing was found. |
| REV13 | mandatory | The reviewer does not edit the change unasked. It reports. Fixes are applied only when the user asks, one finding at a time, in the author's style. |

## Evidence

REV1: the intent line. REV2: rule ids cited. REV3: input and wrong result. REV4: the test that fails without the change. REV5: the `WORKAROUND` label or the root cause. REV6 to REV9: file and line. REV10: the command and its output. REV11 and REV12: the ranked list and the verdict. REV13: no edits in the transcript before the user asks.

A change that only touches docs or comments skips REV3, REV4, and REV7 and keeps REV1, REV2, REV9, and REV10.
