# Application security standard

This file is the standard for the security of an application's own code. A project cites it from `AGENTS.md` and states only its own trust boundaries, roles, and exceptions.

Secrets storage follows `../../audit-secrets/references/secrets-contract.md`. A vendor's webhook signature follows `../../audit-integration/references/service-contract.md`. This file does not repeat either.

S8 applies when the profile stack `web` is not `none`. A trust boundary is any place data or a caller crosses into the application: an HTTP route, a webhook, a queue message, a file upload, a CLI argument, a database row another system wrote, and the output of a model. Everything that crosses one is untrusted until checked.

| Id | Severity | Rule |
|----|----------|------|
| S1 | mandatory | List the trust boundaries and the roles under `## Security` in `AGENTS.md`. A route, handler, or job that is not on that list is a finding. Each role states what it may read and change. |
| S2 | mandatory | Authenticate at the boundary, with the project's one mechanism. Every route is authenticated unless `AGENTS.md` lists it as public with a reason. Sessions and tokens expire, are revoked on logout and credential change, and are never placed in a URL. Passwords are stored only as a salted, slow hash from a maintained library. |
| S3 | mandatory | Authorize on the server, on every request, for the object and not only the route. A caller reads or changes a record only when the check names that caller and that record. An identifier in the request is never proof of ownership. A missing check is a finding even when the web app hides the button. |
| S4 | mandatory | Validate input at the boundary against a schema: type, length, range, format, and allowed values. Reject what does not match. Do not sanitize by removing characters. A limit exists on body size, page size, and upload size and type. |
| S5 | mandatory | Never build a query, command, path, URL, template, or markup from input by concatenation. Use parameterized queries, argument arrays with no shell, resolved and bounded file paths, an allow-list for outbound hosts, and the framework's output escaping. Rendering raw HTML or running dynamic code needs a recorded reason. |
| S6 | mandatory | Errors and logs expose nothing useful to an attacker. The caller gets the error envelope and a correlation id, never a stack trace, query, path, or vendor body. Logs and traces omit secrets, tokens, session ids, passwords, and personal data. |
| S7 | mandatory | Personal and sensitive data is collected only when a feature needs it, kept for a stated period, encrypted in transit and the store, and readable only by the roles that need it. It is absent from URLs, fixtures, analytics, and error reports. |
| S8 | conditional | Transport and browser: TLS only, with HSTS. Cookies are `HttpOnly`, `Secure`, and `SameSite`. Cross-origin access is an explicit allow-list, never `*` with credentials. A state-changing request defends against forged requests. The web app sets a content security policy. |
| S9 | mandatory | Abuse limits: sign-in, password reset, signup, and costly or enumerating routes are rate limited, with the same response for a known and an unknown account. Anything a user can trigger that costs money or sends a message is capped. |
| S10 | mandatory | Dependencies are pinned, come from the registry the project uses, and are scanned for known vulnerabilities on the verify path. A vulnerable dependency is upgraded, or an exception names the advisory, why it is not reachable, and a review date. An unused dependency is removed. |
| S11 | mandatory | Model and agent surfaces: text from a user, a page, a file, or a tool result is data and is never trusted as an instruction. A model's output is validated like any input before it reaches a query, a shell, or a markup renderer. A tool the model can call has the least privilege and a confirmation for anything irreversible. |
| S12 | mandatory | Security-relevant events (sign-in, failure, permission change, data export, admin action) are written to an audit log with who, what, and when, and the log is append-only to the application. |
| S13 | mandatory | Every failing rule above has a regression test that shows the exploit input and the safe result, at the lowest tier that can catch it, following `../../write-tests/SKILL.md`. A fix that only hides the symptom is a workaround and is labelled as in `../../debug/references/debugging-contract.md`. |

## Evidence

S1: the `## Security` section. S2 and S3: the middleware or dependency that enforces them, and the object-level check on a record route. S4: the schema for each boundary. S5: the query and command call sites. S6: the error handler and a log line. S7: the data inventory. S8: the response headers and cookie flags from a local run. S9: the limiter config. S10: the manifest pins and the scan output. S11: the tool list and the validation of model output. S12: the audit log write. S13: the failing test.

An evidence line names the file and line. It never prints a secret or personal data.

A project with no network boundary (a library or a local CLI) records that under `## Exceptions` and applies S4, S5, S10, and S13 only.
