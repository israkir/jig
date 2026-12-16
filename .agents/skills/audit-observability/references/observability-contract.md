# Observability standard

This file is the standard for structured logs, the error envelope, health checks, and request ids.

Debug depends on this evidence. Secrets stay out of logs per `../../audit-secrets/references/secrets-contract.md`. Browser and API security stay in `../../audit-security/references/security-contract.md`. This file does not repeat either.

| Id | Severity | Rule |
|----|----------|------|
| OBS1 | recommended | Every log line is one JSON object on stdout (or the project's one log sink), with the same field names. Free-form text logs and a second shape for errors are findings. |
| OBS2 | recommended | Required fields on every line: `timestamp` (UTC, ISO-8601), `level` (`debug`\|`info`\|`warn`\|`error`), `msg`, and `request_id` when the line is inside a request. A service name or `service` field identifies the process. |
| OBS3 | mandatory | Logs omit secrets, tokens, passwords, session ids, full connection URLs, and personal data. A value that must be correlated is hashed or truncated to a stable prefix. The same redaction applies to error bodies and traces. |
| OBS4 | recommended | Every request that crosses a process boundary carries a request id: accept an incoming `X-Request-Id` (or the header the project already uses, such as `traceparent`), otherwise mint one. Treat an incoming id as untrusted: bound its length and characters. Echo it on the response and put it on every log line and error for that request. |
| OBS5 | recommended | Errors the caller sees use one shape for the whole project: RFC 9457 problem details, or a documented envelope. It carries a stable code, a safe message, and the request id. No stack, SQL, path, or vendor body. The same code maps to one HTTP status. An existing consistent shape is kept; add the missing fields instead of replacing it. |
| OBS6 | recommended | A liveness path returns 200 with a small body when the process can accept traffic. It does not check dependencies. The container or platform health check calls this path. |
| OBS7 | recommended | A readiness path checks each hard dependency (database, queue, required config) and returns 200 only when all pass. A failure returns 503 and names the dependency in the log line, not in the public message when that would leak topology. |
| OBS8 | recommended | Startup and shutdown emit one `info` line each. An uncaught error in a request is logged once at `error` with the request id and the exception type, then mapped to the envelope. Retries and timeouts log the attempt count. |
| OBS9 | recommended | A failure is visible to a person: an alert names the symptom, links to where to look, and fires on the condition a user would feel. An alert that repeats with nothing to do, and a failure that logs at `info`, are findings. |

## Evidence

OBS1 and OBS2: one real log line from a local request. OBS3: the redaction list and a log line that would have held a secret. OBS4: the middleware or dependency that sets and echoes the id. OBS5: the error handler and one 4xx/5xx body. OBS6 and OBS7: the route handlers and a failing ready check. OBS8: startup log and an uncaught-error path. OBS9: one alert rule and the level of one real failure line.
