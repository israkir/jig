# Technical design standard

This file is the standard an agent follows when a large change needs a technical decision before code. A project cites it from `AGENTS.md` and states only its own decision-log path.

The product-manager skill decides whether to build. This skill decides how. A request that names only an implementation gets one question: what force makes the current design wrong or incomplete?

| Id | Severity | Rule |
|----|----------|------|
| T1 | mandatory | Name the force before the solution: the constraint, failure, scale, security, operability, or compatibility pressure that makes a decision necessary. A request that names only a stack or pattern gets that question first. |
| T2 | mandatory | State the status quo in one short paragraph: what exists today, where it lives, and why it is under pressure. Look in the repo first (`AGENTS.md`, `docs/decisions.md`, the cited contracts, and the code the change would touch). |
| T3 | mandatory | List at least two options, including keep the status quo. Each option is a real path the project could take, not a straw man. |
| T4 | mandatory | For every option, state benefits, costs, risks, and how hard it is to reverse. A cost the change makes someone else pay (ops, support, a later migration) is named. |
| T5 | mandatory | Choose one option and state why in one sentence that names the trade-off accepted. "Best practice" and "cleaner" are not reasons. |
| T6 | mandatory | Name the consequences: what becomes easier, what becomes harder, and what is deferred. A deferred item names the signal that would revive it. |
| T7 | mandatory | Bound the first implementation slice that proves the decision. Everything else waits. The slice is small enough that a wrong choice can still be reversed. |
| T8 | mandatory | Record the decision in `docs/decisions.md` (create the file when missing) with the date, a short title, status `Proposed`, the force, the options, the choice, the trade-offs, and the first slice. A rejected or superseded decision stays in the log with its reason. |
| T9 | mandatory | Stop after the record is written. Wait for the user to accept, cut, or reject. Do not edit application code, schemas, or config before that. On accept, set the status to `Accepted`. On reject, set it to `Rejected` with the reason. |
| T10 | mandatory | Hand off by kind after acceptance: a product question to the product-manager skill, a behaviour-preserving restructure to the refactor skill, a vendor call to the integrate-service skill, a package change to the upgrade-dependencies skill, and new behaviour to `write-tests` then the build. |
| T11 | mandatory | A trivial change skips the ADR: a typo, copy, a one-line fix, or a change whose only option is forced by an already-accepted decision. Record that skip in the commit message, not in the log. |
| T12 | mandatory | The agent asks, and does not invent, constraints only the user owns: budget, deadline, hard vendor lock, and production access. A risk that needs that answer stops the work until it has one. |
| T13 | mandatory | Name the implementation paths: the directories or modules the decision binds. A decision with no path is not ready to accept. |
| T14 | mandatory | Name the verification: the test or command that fails when the decision is broken. A decision nothing checks is a note, not a contract. |

## Evidence

T1: the force line. T2: the status-quo paragraph and the files read. T3 and T4: the options table. T5: the choice sentence. T6: the consequences. T7: the first-slice line. T8: the `docs/decisions.md` entry. T9: the stop before code, and the status change after the user's answer. T10: the skill named for the next step. T11: the commit message when skipped. T12: the questions asked and the answers. T13: the implementation paths. T14: the verification command or test.
