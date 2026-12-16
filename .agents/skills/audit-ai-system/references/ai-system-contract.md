# AI system standard

For an application that calls a model: one call, retrieval, or an agent loop with tools. Use it to design one and to audit one. The project chooses its own numbers; this standard asks that they exist.

| Id | Severity | Rule |
|----|----------|------|
| AI1 | mandatory | The boundary is named: which component calls the model, what data crosses it, and what the model must never do. Personal data sent to a provider is listed. |
| AI2 | mandatory | Start with the simplest shape that works: plain code, then one call, then a fixed workflow, then an agent. An agent is justified by a path that cannot be written down in advance. |
| AI3 | mandatory | Tools are an allow-list with the least privilege each needs. Their jobs do not overlap. An irreversible tool waits for a person. |
| AI4 | mandatory | Text from a user, page, file, or tool is data, not an instruction, and model output is validated before it reaches a query, a shell, a tool argument, or markup. SEC11 in `../../audit-security/references/security-contract.md` is the full rule. |
| AI5 | mandatory | A loop has a bound on steps, time, and spend, a person can stop it, and hitting a bound is reported as that and not as success. |
| AI6 | mandatory | A side effect the agent can repeat is idempotent, or cannot be retried. State that must survive a crash is in a named store. |
| AI7 | mandatory | The model id is set in one place. When the model is unavailable, refuses, or stops early, the call fails closed or uses a named fallback. A silent switch is a finding. |
| AI8 | mandatory | A set of real inputs with expected properties exists, and a change to the model, prompt, tools, or retrieval runs against it before release. The command is named, and the baseline is the project's. |
| AI9 | mandatory | Each call leaves a trace: request id, model, tools called, stop reason, tokens or cost, and latency. Prompts and outputs in it follow the same privacy rules as logs. |
| AI10 | recommended | Cost is designed: a stable prompt prefix so caching works, the smallest model and effort that pass AI8, context loaded when needed, and a budget whose breach is visible. |
| AI11 | conditional | With retrieval, an answer points at the source it used, and the project states how stale a document may be and what happens past that. |

## Evidence

AI1: the component and the data list. AI2: the simpler option and why it fails. AI3: the tool list and the confirmation path. AI4: the validation call site. AI5: the bounds and the stop path. AI6: the idempotency key and the store. AI7: the model setting and the failure branch. AI8: the set, the command, and the last result. AI9: one trace. AI10: cached against uncached tokens on a repeated call, and the budget. AI11: a source pointer and the freshness rule.
