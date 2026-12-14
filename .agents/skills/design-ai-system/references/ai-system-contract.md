# AI system standard

This file is the standard for the architecture of an application that calls a model. A project cites it from `AGENTS.md`. Prompt injection, tool privilege, and treating model output as untrusted input are S11 in `../../audit-security/references/security-contract.md`. This file does not repeat S11.

| Id | Severity | Rule |
|----|----------|------|
| M1 | mandatory | Name the model boundary: which component calls the model, which data crosses it, and which actions the model must not take. |
| M2 | mandatory | List the tools the model can call and the privilege of each. A tool that is irreversible waits for a person. The list is the one S11 requires; do not keep a second copy of that rule. |
| M3 | recommended | Evaluation inputs live in a set the project owns. The decision names how a change is checked against that set. The project chooses the baseline. |
| M4 | conditional | When `retrieval` is not `none`, the decision names the document source and how stale knowledge is detected. |

## Evidence

M1: the boundary in the decision. M2: the tool list and the confirmation for an irreversible tool. M3: the evaluation set path, or the note that it is not chosen yet. M4: the source and the freshness check, when `retrieval` is not `none`.
