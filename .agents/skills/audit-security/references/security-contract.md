# Application security standard

This file is the standard for the security of an application's own code.

Secrets storage follows `../../audit-secrets/references/secrets-contract.md`. A vendor's webhook signature follows `../../audit-integration/references/service-contract.md`. This file does not repeat either.

SEC8 applies when the application serves a browser. A trust boundary is any place data or a caller crosses into the application: an HTTP route, a webhook, a queue message, a file upload, a CLI argument, a database row another system wrote, and the output of a model. Everything that crosses one is untrusted until checked.

| Id | Severity | Rule |
|----|----------|------|
| SEC1 | mandatory | Trust boundaries and roles are known. Every route, handler, and job has a stated caller and a stated right to read or change. One the project's docs or a central registry in code does not account for is a finding. |
| SEC2 | mandatory | Authenticate at the boundary, with the project's one mechanism. Every route is authenticated unless it is declared public, with a reason, in one place. Sessions and tokens expire, are revoked on logout and credential change, and are never placed in a URL. Passwords are stored only as a salted, slow hash from a maintained library. |
| SEC3 | mandatory | Authorize on the server, on every request, for the object and not only the route. A caller reads or changes a record only when the check names that caller and that record. An identifier in the request is never proof of ownership. A missing check is a finding even when the web app hides the button. |
| SEC4 | mandatory | Validate input at the boundary against a schema: type, length, range, format, and allowed values. Reject what does not match. Do not sanitize by removing characters. A limit exists on body size, page size, and upload size and type. |
| SEC5 | mandatory | Never build a query, command, path, URL, template, or markup from input by concatenation. Use parameterized queries, argument arrays with no shell, resolved and bounded file paths, an allow-list for outbound hosts, and the framework's output escaping. Rendering raw HTML or running dynamic code needs a recorded reason. |
| SEC6 | mandatory | Errors and logs expose nothing useful to an attacker. The caller gets the error envelope and a correlation id, never a stack trace, query, path, or vendor body. Logs and traces omit secrets, tokens, session ids, passwords, and personal data. |
| SEC7 | mandatory | Personal and sensitive data is collected only when a feature needs it, kept for a stated period, encrypted in transit and the store, and readable only by the roles that need it. It is absent from URLs, fixtures, analytics, and error reports. |
| SEC8 | conditional | Transport and browser: TLS only, with HSTS. Cookies are `HttpOnly`, `Secure`, and `SameSite`. Cross-origin access is an explicit allow-list, never `*` with credentials. A state-changing request defends against forged requests. The web app sets a content security policy. |
| SEC9 | mandatory | Abuse limits: sign-in, password reset, signup, and costly or enumerating routes are rate limited, with the same response for a known and an unknown account. Anything a user can trigger that costs money or sends a message is capped. |
| SEC10 | mandatory | Dependencies are pinned, come from the registry the project uses, and are scanned for known vulnerabilities on the verify path. A vulnerable dependency is upgraded, or an exception names the advisory, why it is not reachable, and a review date. An unused dependency is removed. |
| SEC11 | mandatory | Model and agent surfaces: text from a user, a page, a file, or a tool result is data and is never trusted as an instruction. A model's output is validated like any input before it reaches a query, a shell, or a markup renderer. A tool the model can call has the least privilege and a confirmation for anything irreversible. |
| SEC12 | mandatory | Security-relevant events (sign-in, failure, permission change, data export, admin action) are written to an audit log with who, what, and when, and the log is append-only to the application. |
| SEC13 | mandatory | Every failing rule above has a regression test that shows the exploit input and the safe result, at the lowest tier that can catch it, following `../../audit-tests/references/testing-contract.md`. A fix that only hides the symptom is a workaround and is labelled as in `../../fix-bug/references/debugging-contract.md`. |

## Evidence

SEC1: the list of boundaries and roles, and where each is declared. SEC2 and SEC3: the middleware or dependency that enforces them, and the object-level check on a record route. SEC4: the schema for each boundary. SEC5: the query and command call sites. SEC6: the error handler and a log line. SEC7: the data inventory. SEC8: the response headers and cookie flags from a local run. SEC9: the limiter config. SEC10: the manifest pins and the scan output. SEC11: the tool list and the validation of model output. SEC12: the audit log write. SEC13: the failing test.

An evidence line names the file and line. It never prints a secret or personal data.

A project with no network boundary (a library or a local CLI) records that under `## Exceptions` and applies SEC4, SEC5, SEC10, and SEC13 only.
