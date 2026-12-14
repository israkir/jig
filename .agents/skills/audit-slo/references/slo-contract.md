# SLO standard

This file is the standard for availability, latency, and error budgets. A project cites it from `AGENTS.md`. The audit records the project's numbers. It does not invent them.

| Id | Severity | Rule |
|----|----------|------|
| Y1 | recommended | Availability has a named objective and a window. A missing objective is a high finding when the service already takes production traffic, and a medium finding otherwise. |
| Y2 | recommended | Latency has a named objective and a percentile. A missing objective uses that same high or medium split. |
| Y3 | recommended | Each objective names an error budget and what happens when the budget is spent. A missing budget uses that same split. |
| Y4 | advisory | The audit records where the objective is measured. It does not require a vendor. |

## Evidence

Y1: the availability objective and window, or the finding that they are missing. Y2: the latency objective and percentile, or the finding that they are missing. Y3: the error budget and the spend action, or the finding that they are missing. Y4: where the objective is measured, or its absence as advice.
