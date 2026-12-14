---
name: audit-ai-integration
description: Audits model routing, fallback, and retrieval freshness, and waits before editing. Use when the user asks to check a model integration, a fallback, or whether retrieved knowledge is still current.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,models,retrieval,fallback
---

# Audit model integration

The standard is `references/ai-integration-contract.md`. Read it before judging. S11 stays in `../audit-security/references/security-contract.md`. Do not copy it. Cite this contract from `AGENTS.md`.

If `jig.project.yaml` has `model` `none` or unset, stop.

## Report

A table of rule, status, evidence, and proposed change. A conditional rule whose stack value does not match is skipped. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Model integration: `.agents/skills/audit-ai-integration/references/ai-integration-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
