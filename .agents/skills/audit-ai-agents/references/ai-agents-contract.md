# Agent execution standard

This file is the standard for an agent loop that can call tools. A project cites it from `AGENTS.md`. Untrusted text and least privilege stay in S11 of `../../audit-security/references/security-contract.md`.

| Id | Severity | Rule |
|----|----------|------|
| G1 | mandatory | The tools the agent can call are listed, and a tool outside that list is unreachable. |
| G2 | mandatory | The loop has a bound on time or iterations. A loop with no bound is a finding. |
| G3 | mandatory | A person can interrupt the loop. The way to do that is written down. |
| G4 | mandatory | A side effect the agent can repeat is idempotent, or the agent cannot retry it. |
| G5 | recommended | The agent's state can be recovered after a crash from a named store. A loop that only lives in memory is a finding when a crash would lose a side effect. |
| G6 | mandatory | Model output is checked before it is used as a tool argument, a query, or markup. |
| G7 | mandatory | A finished or interrupted run can be traced: the tools called, the bounds hit, and the outputs kept. |

## Evidence

G1: the tool list and the deny path. G2: the bound. G3: the interrupt. G4: the idempotent side effect or the missing retry. G5: the store, or the finding that state is only in memory. G6: the check on model output. G7: one trace of a run.
