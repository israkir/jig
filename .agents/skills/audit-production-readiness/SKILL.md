---
name: audit-production-readiness
description: Audits whether a service is ready to run in production, including recovery, rollback, and objectives, and waits before editing. Use when the user asks if a service is ready to ship, or to check SLOs, rollback, incidents, backups, or cost.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,production,slo,recovery
---

# Audit production readiness

The standard is `references/production-readiness-contract.md`. Read it before judging. Observability stays in `../audit-observability/references/observability-contract.md`. Do not copy that contract. Cite this one from `AGENTS.md`.

## Report

Start with one line: `Production readiness: READY` or `Production readiness: NOT READY`. Then critical, high, and medium findings. Each finding names the rule, the file or the missing procedure, and the proposed change. A skipped conditional rule is not a finding. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Production readiness: `.agents/skills/audit-production-readiness/references/production-readiness-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
