# Model integration standard

This file is the standard for calling a model and, when the profile says so, for retrieval. A project cites it from `AGENTS.md`. Treating model output as data stays in S11.

| Id | Severity | Rule |
|----|----------|------|
| U1 | mandatory | The model the request uses is named, including the version or snapshot the project pinned. A call with no pin is a finding. |
| U2 | recommended | When the pinned model is unavailable, the fallback is named, or the call fails closed. A silent switch of model is a finding. |
| U3 | conditional | When `retrieval` is not `none`, each answer that uses retrieved text can point at the source it used. An answer with no source is a finding. |
| U4 | conditional | When `retrieval` is not `none`, the project states how stale a document may be and what happens when it is older. Missing freshness is a finding. |

## Evidence

U1: the pin. U2: the fallback or the fail-closed path. U3: a source pointer on a retrieved answer, when `retrieval` is not `none`. U4: the freshness rule, when `retrieval` is not `none`.
