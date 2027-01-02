# Technical design standard

The shape-feature skill decides whether to build. This skill decides how. A request that names only an implementation gets one question: what force makes the current design wrong or incomplete?

| Id | Severity | Rule |
|----|----------|------|
| DSN1 | mandatory | Name the force before the solution: the constraint, failure, scale, security, operability, or compatibility pressure that makes a decision necessary. A request that names only a stack or pattern gets that question first. |
| DSN2 | mandatory | State the status quo in one short paragraph: what exists today, where it lives, and why it is under pressure. Look in the repo first (`AGENTS.md`, the docs it links, a decision log if there is one, and the code the change would touch). |
| DSN3 | mandatory | List at least two options, including keep the status quo. Each option is a real path the project could take, not a straw man. |
| DSN4 | mandatory | For every option, state benefits, costs, risks, and how hard it is to reverse. A cost the change makes someone else pay (ops, support, a later migration) is named. |
| DSN5 | mandatory | Choose one option and state why in one sentence that names the trade-off accepted. "Best practice" and "cleaner" are not reasons. |
| DSN6 | mandatory | Name the consequences: what becomes easier, what becomes harder, and what is deferred. A deferred item names the signal that would revive it. |
| DSN7 | mandatory | Bound the first step: the smallest implementation that proves the decision. Everything else waits. The step is small enough that a wrong choice can still be reversed. |
| DSN8 | mandatory | Stop after the comparison and wait for the user to accept, cut, or reject. Application code, schemas, and config wait until then. A plan the user already approved that states the same choice is the acceptance. |
| DSN9 | mandatory | Hand off by kind after acceptance: a product question to the shape-feature skill, a behaviour-preserving restructure to the refactor skill, a vendor call to the integrate-service skill, a package change to the upgrade-dependencies skill, and new behaviour to the deliver-feature skill. |
| DSN10 | mandatory | A trivial change skips the comparison: a typo, copy, a one-line fix, or a change whose only option is forced by an already-accepted decision. |
| DSN11 | mandatory | The agent asks, and does not invent, constraints only the user owns: budget, deadline, hard vendor lock, and production access. A risk that needs that answer stops the work until it has one. |
| DSN12 | mandatory | Name the implementation paths: the directories or modules the decision binds. A decision with no path is not ready to accept. |
| DSN13 | mandatory | Name the verification: the test or command that fails when the decision is broken. A decision nothing checks is a note, not a contract. |
| DSN14 | mandatory | Create no decision log, ADR, or design file unless the user asks for it. A log the project already keeps gets one entry after the user has chosen, in its own format and with the reason. Without a log, the choice and its reason go in the commit message. |

## Evidence

DSN1: the force line. DSN2: the status-quo paragraph and the files read. DSN3 and DSN4: the options table. DSN5: the choice sentence. DSN6: the consequences. DSN7: the first-step line. DSN8: the stop before code, and the user's answer. DSN9: the skill named for the next step. DSN10: the one option and what forces it. DSN11: the questions asked and the answers. DSN12: the implementation paths. DSN13: the verification command or test. DSN14: no new file in the diff, the entry in the existing log, or the commit message.
