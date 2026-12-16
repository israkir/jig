# Screen standard

This file is the standard for one running feature, page, or component. A project cites it from `AGENTS.md` and states the target, the API contract that screen uses, and any exception with a review date.

Accessibility, the fetch module, client state, and performance budgets follow `../../audit-web/references/web-contract.md`. The HTTP API's routes, verbs, and status catalog follow `../../audit-restful-api/references/rest-contract.md`. This file does not repeat those.

A pass on SCN2 to SCN7 requires the running screen. Source can support a fail. Source alone cannot support a pass.

| Id | Severity | Rule |
|----|----------|------|
| SCN1 | mandatory | Name the features, pages, or components in scope and record each URL. Open them in a browser on the local app, or on the copy the user named. Use a test account. When the app is not running, or no browser can be driven, SCN2 to SCN7 are unproven. Check that the running process is on the code under audit: a stale server makes every result unproven. |
| SCN2 | mandatory | API integration: each action that should reach the API produces a request. Record the method, the path, and the status beside what the screen did with that response. A missing request, a wrong path, a status the screen treats as success, or a response the screen ignores is a finding. Omit tokens, cookies, and secret fields. |
| SCN3 | mandatory | Contract mapping: each visible value and each submitted value maps to a field on the contract the project already has (a schema, a route model, or the typed client that screen imports). A shown value with no contract field, a contract field this action drops, or a value sent under the wrong name is a finding. When the project has no such contract, SCN3 is unproven. |
| SCN4 | mandatory | Correctness: success shows the returned record, and the id on screen is the id in the response. An empty result shows the empty state, a validation error shows that field's message, and a failed request shows a recovery action. A stale value, a different record, a raw error body, the same fact with two values on two screens, or a label that claims more than the data supports is a finding. When the API itself returned the wrong figure, trace it with the audit-data skill. |
| SCN5 | mandatory | UX: a person can finish the named action. Each control's label names that action. Loading stays visible until the response arrives. The result is confirmed on this screen or the next one. A dead control, a label that sends a different action, or a path that leaves the person stuck is a finding. |
| SCN6 | mandatory | Look and feel: hierarchy, alignment, spacing, and type match a neighbouring screen in the same app, and the audit names that screen. Text and controls are fully on screen, unclipped, and unstacked, checked at a phone width (375) and a desktop width (1280) unless the project names others. Loading, empty, error, and success are each visible. A preference that names none of these defects is not a finding. |
| SCN7 | mandatory | Exercise the primary path and one alternate (empty, validation, or error) by clicking and typing. Record each action and what the screen and the request showed. |
| SCN8 | mandatory | Report the rule, the status, the evidence, and the proposed change. Status is pass, fail, or unproven. Wait before any edit. After approval, a defect goes to `fix-bug`. A change that adds a capability or redesigns the screen goes to `shape-feature`. |

## Evidence

SCN1: the URL, the named target, and whether a browser was driven. SCN2: method, path, status, and the screen's reaction, with secrets omitted. SCN3: the contract file and each mapped or unmapped field, or unproven when no contract exists. SCN4: the record id, the empty state, the validation message, or the recovery action. SCN5: the labels, the loading state, and the confirmation. SCN6: the neighbouring screen and the defect, or the pass. SCN7: the primary path, the alternate, and the actions. SCN8: the table and the wait before edits.
