# Observability standard

This file is the standard for structured logs, the error envelope, health checks, and request ids. A project cites it from `AGENTS.md` and states only its own field names and routes.

Debug depends on this evidence. Secrets stay out of logs per `../../audit-secrets/references/secrets-contract.md`. Browser and API security stay in `../../audit-security/references/security-contract.md`. This file does not repeat either.

| Id | Severity | Rule |
|----|----------|------|
| O1 | recommended | Every log line is one JSON object on stdout (or the project's one log sink), with the same field names the `## Observability` section lists. Free-form text logs and a second shape for errors are findings. |
| O2 | recommended | Required fields on every line: `timestamp` (UTC, ISO-8601), `level` (`debug`\|`info`\|`warn`\|`error`), `msg`, and `request_id` when the line is inside a request. A service name or `service` field identifies the process. |
| O3 | mandatory | Logs omit secrets, tokens, passwords, session ids, full connection URLs, and personal data. A value that must be correlated is hashed or truncated to a stable prefix. The same redaction applies to error bodies and traces. |
| O4 | recommended | Every request that crosses a process boundary carries a request id: accept an incoming `X-Request-Id` (or the header `AGENTS.md` names) when present, otherwise mint one UUIDv4. Echo it on the response and put it on every log line and error for that request. |
| O5 | recommended | Errors the caller sees use one envelope: `{ "error": { "code": "<stable>", "message": "<safe>", "request_id": "<id>" } }` (or the equivalent `AGENTS.md` records). No stack, SQL, path, or vendor body in the envelope. The same `code` maps to one HTTP status. |
| O6 | recommended | `GET /api/health` (or the live path `AGENTS.md` names) returns 200 with a small JSON body when the process can accept traffic. It does not check dependencies. The container healthcheck calls this path. |
| O7 | recommended | `GET /api/ready` (or the ready path `AGENTS.md` names) checks each hard dependency (database, queue, required config) and returns 200 only when all pass. A failure returns 503 with the error envelope and names the dependency in the log line, not in the public message when that would leak topology the project wants private. |
| O8 | recommended | Startup and shutdown emit one `info` line each. An uncaught error in a request is logged once at `error` with the request id and the exception type, then mapped to the envelope. Retries and timeouts log the attempt count. |
| O9 | recommended | `AGENTS.md` under `## Observability` names the log fields, the request-id header, the envelope shape, and the health and ready paths. A missing name is a finding. |

## Evidence

O1 and O2: one real log line from a local request. O3: the redaction list and a log line that would have held a secret. O4: the middleware or dependency that sets and echoes the id. O5: the error handler and one 4xx/5xx body. O6 and O7: the route handlers and a failing ready check. O8: startup log and an uncaught-error path. O9: the `## Observability` section.
