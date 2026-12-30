# Product management standard

The agent does not accept a feature request as a spec. A request is a proposed solution. The brief is the problem, the user, the evidence, and the smallest change that tests it.

| Id | Severity | Rule |
|----|----------|------|
| PRD1 | mandatory | Name the user and the problem before the solution. A request that names only a solution gets one question: what is the user trying to do that they cannot do today? |
| PRD2 | mandatory | Name the outcome as one observable change: a metric with its target and the date it is read, or, for a product with few users, a task a named person can now finish. A feature whose success nobody could notice is not ready to build. |
| PRD3 | mandatory | Record the evidence: a user report, a failing flow, a metric, or the owner's own use of the product, named as that. The agent's opinion is not evidence. With none, recommend the cheapest way to get it. |
| PRD4 | mandatory | List at least two alternatives, including "do nothing" and a non-code option (copy, docs, config). State why the chosen one is the smallest that tests the outcome. |
| PRD5 | mandatory | Cut scope to the first slice a user can use. Everything else is named and deferred, each with the signal that would bring it back. |
| PRD6 | recommended | Order competing work with the project's stated method, or RICE (reach, impact, confidence, effort). Show the inputs and say which are guessed. One request with nothing to compare against needs no score. |
| PRD7 | mandatory | Name what the change costs: maintenance, migrations, docs, support, and what it makes harder later. A feature that overlaps an existing one proposes merging or removing, not adding. |
| PRD8 | mandatory | State the non-goals and the risks (security, privacy, billing, data loss) before the first line of code. A risk that needs the user's decision stops the work. |
| PRD9 | mandatory | Acceptance is user-visible. Each criterion is a worked example (given, when, then) that `write-tests` can turn into one test. Together they cover the ordinary case with its right value, a missing or failed input, and the user finishing the task and seeing that it worked. Wording like "fast" or "intuitive" is replaced by a number. |
| PRD10 | mandatory | The agent asks, and does not decide, what only the user owns: the target user, the goal, the budget, and the deadline. It does not invent a customer, a metric, or a quote. |
| PRD11 | mandatory | The agent may suggest a feature or a roadmap change when it sees a gap while working. It says so at the end of its reply, with the evidence, and does not build it or file it unasked. |
| PRD12 | mandatory | A project that already keeps a decision log gets one entry per decision, with the date and the reason, and a rejected idea too. Without one, no log is created unless the user asks: the reason goes in the commit message. |

## Evidence

PRD1 to PRD5: the brief names each. PRD6: the scoring table with inputs. PRD7 and PRD8: the cost and risk lines. PRD9: the worked examples. PRD10: the questions asked and the answers. PRD11: the suggestion in the reply. PRD12: the entry in the existing log, or no new file.

A trivial change (typo, copy, a fix to behaviour that already contradicts the spec) skips the brief.
