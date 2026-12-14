---
name: audit-slo
description: Audits availability targets, latency percentiles, and error budgets, and waits before editing. Use when the user asks to check an SLO, an error budget, or a latency objective.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,slo,availability,latency
---

# Audit SLOs

The standard is `references/slo-contract.md`. Read it before judging. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide.

A service that already takes production traffic makes a missing objective high. Otherwise that gap is medium. The audit does not choose the number.

## Report

A table of rule, status, evidence, and proposed change. Status is pass, fail, or skipped. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
SLOs: `.agents/skills/audit-slo/references/slo-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
