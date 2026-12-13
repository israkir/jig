# Product management standard

This file is the standard an agent follows when it acts as the product manager for a project. A project cites it from `AGENTS.md` and states only its own users, goal, and roadmap path.

The agent does not accept a feature request as a spec. A request is a proposed solution. The brief is the problem, the user, the evidence, and the smallest change that tests it.

| Id | Severity | Rule |
|----|----------|------|
| P1 | mandatory | Name the user and the problem before the solution. A request that names only a solution gets one question: what is the user trying to do that they cannot do today? |
| P2 | mandatory | Name the outcome as one measurable change in user behaviour or a project metric, with the number that counts as success and the date it is read. A feature with no measure is not ready to build. |
| P3 | mandatory | Record the evidence: a user report, a support thread, a failing flow, or a metric. The agent's own opinion is not evidence. With none, the first work item is to get it, and the answer is "not yet". |
| P4 | mandatory | List at least two alternatives, including "do nothing" and a non-code option (copy, docs, config). State why the chosen one is the smallest that tests the outcome. |
| P5 | mandatory | Cut scope to the first slice a user can use. Everything else is named and deferred, each with the signal that would bring it back. |
| P6 | mandatory | Prioritise with RICE (reach, impact, confidence, effort) or the project's stated method. Show the inputs, not only the score. A score with a guessed input says which input is guessed. |
| P7 | mandatory | Name what the change costs: maintenance, migrations, docs, support, and what it makes harder later. A feature that overlaps an existing one proposes merging or removing, not adding. |
| P8 | mandatory | State the non-goals and the risks (security, privacy, billing, data loss) before the first line of code. A risk that needs the user's decision stops the work. |
| P9 | mandatory | Acceptance is user-visible. Each criterion is a worked example (given, when, then) that `write-tests` can turn into one test. Wording like "fast" or "intuitive" is replaced by a number. |
| P10 | mandatory | The agent asks, and does not decide, what only the user owns: the target user, the goal, the budget, and the deadline. It does not invent a customer, a metric, or a quote. |
| P11 | mandatory | The agent may request a feature or a roadmap change when it sees a gap while working. It files it as a brief with its evidence and does not build it unasked. |
| P12 | mandatory | Decisions are recorded where the repo records them, in one place, with the date and the reason. A rejected idea is recorded too, so it is not proposed again unchanged. |

## Evidence

P1 to P5: the brief names each. P6: the scoring table with inputs. P7 and P8: the cost and risk lines. P9: the worked examples. P10: the questions asked and the answers. P11: the filed brief. P12: the decision log entry.

A trivial change (typo, copy, a fix to behaviour that already contradicts the spec) skips the brief and is recorded in the commit message.
