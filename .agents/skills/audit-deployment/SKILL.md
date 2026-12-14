---
name: audit-deployment
description: Audits release rollout and rollback safety, and waits before editing. Use when the user asks to check a deployment, a rollback, or whether a release can be undone.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,deployment,rollback,release
---

# Audit deployment

The standard is `references/deployment-contract.md`. Read it before judging. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide.

## Report

A table of rule, status, evidence, and proposed change. An untested rollback is a high finding. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Deployment: `.agents/skills/audit-deployment/references/deployment-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
