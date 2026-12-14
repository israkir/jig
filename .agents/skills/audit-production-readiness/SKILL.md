---
name: audit-production-readiness
description: Audits whether a service is ready to ship as one readiness verdict, and waits before editing. Use when the user asks for a comprehensive readiness assessment or whether the service is ready for production.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.1.0"
  category: dev
  tags: audit,production,readiness
---

# Audit production readiness

The standard is `references/production-readiness-contract.md`. Read it before judging. Read the contracts it cites. Do not copy them. Cite this one from `AGENTS.md`.

## Report

Start with one line: `Production readiness: READY` or `Production readiness: NOT READY`. Then the open findings from the cited operational contracts, ranked critical, high, and medium. Each finding names the rule, the file or the missing procedure, and the proposed change. A skipped conditional rule is not a finding. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Production readiness: `.agents/skills/audit-production-readiness/references/production-readiness-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
