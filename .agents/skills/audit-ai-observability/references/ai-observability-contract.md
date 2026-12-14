# AI observability standard

This file is the standard for traces and cost of model calls. A project cites it from `AGENTS.md`. The request id, the log line, and the error envelope stay in `../../audit-observability/references/observability-contract.md`.

| Id | Severity | Rule |
|----|----------|------|
| K1 | mandatory | A model call writes a trace that carries the request id, the pinned model, and the tool names it used. A call that cannot be tied to a request is a finding. |
| K2 | mandatory | The trace records token use or a cost figure for the call. A call with no usage is a finding. |
| K3 | recommended | The project names a token or cost budget. Crossing it is visible on the trace or in a log line. A missing budget is a finding, not a number this standard chooses. |

## Evidence

K1: one trace with the request id, the model, and the tools. K2: the usage or cost field on that trace. K3: the named budget, or the finding that the project has not chosen one.
