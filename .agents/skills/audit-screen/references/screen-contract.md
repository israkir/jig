# Screen standard

This file is the standard for one running feature, page, or component. A project cites it from `AGENTS.md` and states the target, the API contract that screen uses, and any exception with a review date.

Accessibility, the fetch module, client state, and performance budgets follow `../../audit-web/references/web-contract.md`. The HTTP API's routes, verbs, and status catalog follow `../../audit-restful-api/references/rest-rules.md`. This file does not repeat those.

A rule marked conditional applies when the profile stack `web` is not `none`. A project with no web app records that under `## Exceptions`. A pass on L2 to L7 requires the running screen. Source can support a fail. Source alone cannot support a pass.

| Id | Severity | Rule |
|----|----------|------|
| L1 | conditional | The target is one feature, page, or component the user named, opened in a browser on the local app or a disposable copy the user named. Record the URL. Production data and real credentials stay out. When the app is not running, or no browser can be driven, L2 to L7 are unproven. |
| L2 | conditional | API integration: each action that should reach the API produces a request. Record the method, the path, and the status beside what the screen did with that response. A missing request, a wrong path, a status the screen treats as success, or a response the screen ignores is a finding. Omit tokens, cookies, and secret fields. |
| L3 | conditional | Contract mapping: each visible value and each submitted value maps to a field on the contract the project already has (a schema, a route model, or the typed client that screen imports). A shown value with no contract field, a contract field this action drops, or a value sent under the wrong name is a finding. When the project has no such contract, L3 is unproven. |
| L4 | conditional | Correctness: success shows the returned record, and the id on screen is the id in the response. An empty result shows the empty state. A validation error shows that field's message. A failed request shows a safe recovery action. A stale value, a different record, or a raw error body is a finding. |
| L5 | conditional | UX: a person can finish the named action. Each control's label names that action. Loading stays visible until the response arrives. The result is confirmed on this screen or the next one. A dead control, a label that sends a different action, or a path that leaves the person stuck is a finding. |
| L6 | conditional | Look and feel: hierarchy, alignment, spacing, and type match a neighbouring screen in the same app, and the audit names that screen. Text and controls are fully on screen, unclipped, and unstacked. Loading, empty, error, and success are each visible. A preference that names none of these defects is not a finding. |
| L7 | conditional | Exercise the primary path and one alternate (empty, validation, or error) by clicking and typing. Record each action and what the screen and the request showed. |
| L8 | mandatory | Report the rule, the status, the evidence, and the proposed change. Status is pass, fail, or unproven. Wait before any edit. After approval, a defect goes to `fix-bug`. A change that adds a capability or redesigns the screen goes to `shape-feature`. |

## Evidence

L1: the URL, the named target, and whether a browser was driven. L2: method, path, status, and the screen's reaction, with secrets omitted. L3: the contract file and each mapped or unmapped field, or unproven when no contract exists. L4: the record id, the empty state, the validation message, or the recovery action. L5: the labels, the loading state, and the confirmation. L6: the neighbouring screen and the defect, or the pass. L7: the primary path, the alternate, and the actions. L8: the table and the wait before edits.
