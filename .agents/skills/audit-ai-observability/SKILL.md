---
name: audit-ai-observability
description: Audits traces and token cost for model calls, and waits before editing. Use when the user asks to check AI traces, token cost, or whether a model call can be correlated with a request.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,traces,cost,observability
---

# Audit AI traces and cost

The standard is `references/ai-observability-contract.md`. Read it before judging. Logs, the error envelope, and request ids stay in `../audit-observability/references/observability-contract.md`. Do not copy that contract. Cite both from `AGENTS.md`.

If `model` is `none` or unset, stop.

## Report

A table of rule, status, evidence, and proposed change. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
AI observability: `.agents/skills/audit-ai-observability/references/ai-observability-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
