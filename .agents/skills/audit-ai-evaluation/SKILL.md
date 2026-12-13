---
name: audit-ai-evaluation
description: Audits whether model changes are checked against a golden set the project owns, and waits before editing. Use when the user asks to check AI evaluation, a golden set, or regression of model behaviour.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,evaluation,golden-set
---

# Audit AI evaluation

The standard is `references/ai-evaluation-contract.md`. Read it before judging. Do not invent a baseline number. The project chooses it. Cite the contract from `AGENTS.md`.

If `model` is `none` or unset, stop.

## Report

A table of rule, status, evidence, and proposed change. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
AI evaluation: `.agents/skills/audit-ai-evaluation/references/ai-evaluation-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
