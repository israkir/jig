---
name: audit-incident-readiness
description: Audits who is told, where service logs live, and how traffic is stopped during an outage, and waits before editing. Use when the user asks to check incident response or on-call recovery.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,incident,on-call,outage
---

# Audit incident readiness

The standard is `references/incident-readiness-contract.md`. Read it before judging. How logs are shaped stays in `../audit-observability/references/observability-contract.md`. Do not copy that contract. Cite this one from `AGENTS.md`.

## Report

A table of rule, status, evidence, and proposed change. A missing incident note is a high finding. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Incident readiness: `.agents/skills/audit-incident-readiness/references/incident-readiness-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
