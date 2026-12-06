---
name: audit-observability
description: Audits a service for structured logs, a single error envelope, health and ready checks, and request ids so failures leave evidence debug can use, and waits before editing. Use when the user asks to check, add, or tidy logging, error shape, health checks, or request correlation.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,observability,logging,health,errors
---

# Audit observability

The standard is `references/observability-contract.md`. Read it before judging logs or health routes. Audit the project against it. Do not redesign the project. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

Debug needs this evidence. Secrets in logs follow `../audit-secrets/references/secrets-contract.md`.

## Inventory

Find the HTTP entrypoint, the log helper, the error handler, and the health routes.

```text
health|ready|request_id|X-Request-Id|correlation
logger|structlog|logging\.|console\.(log|info|error)
error.*code|exception_handler|HTTPException|Problem
```

Send one local request when the app runs (or read a test that does). Note the response headers, one success log line, and one error body.

Build this table and stop. Wait for approval before editing.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Use the rule ids from the reference. A rule that passes still gets a row, with its file and line. A failing row names the missing field, path, or envelope key. A proposed change names the rule it fixes. Print no secret in the evidence.

A project with no network process (a library) records that under `## Exceptions` and applies O1, O3, and O9 only to its CLI or worker entrypoint when it has one.

## Fix the approved rows

Edit only the rows the user approved, in the order the reference lists the rules. Prefer one shared log helper and one error mapper. Do not add a second envelope or a parallel health path.

## Record the contract

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`:

```markdown
## Observability
Observability standard: `.agents/skills/audit-observability/references/observability-contract.md`
Request id header: <X-Request-Id, or name>
Log fields: <timestamp, level, msg, request_id, service, …>
Envelope: <error.code, error.message, error.request_id>
Live: </api/health>
Ready: </api/ready, or "None.">
Exceptions:
- <one line each, with a review date, or "None.">
```

## Verify

Follow `../new-skill/references/close.md`. After approved edits, hit live and ready once locally when those rows changed, and report status codes and the request id header.
