---
name: audit-cost-efficiency
description: Audits the main infrastructure and operational spend driver, and waits before editing. Use when the user asks to check spend, unit cost, or an unexplained bill.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,cost,spend,infrastructure
---

# Audit cost

The standard is `references/cost-efficiency-contract.md`. Read it before judging. Token cost of model calls stays in `../audit-ai-observability/references/ai-observability-contract.md`. Do not copy that contract. Cite this one from `AGENTS.md`. The audit does not require a saving and does not set a price.

## Report

A table of rule, status, evidence, and proposed change. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Cost: `.agents/skills/audit-cost-efficiency/references/cost-efficiency-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
