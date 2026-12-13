---
name: audit-ai-agents
description: Audits an agent's tool scope, time and iteration bounds, interrupt path, and traces, and waits before editing. Use when the user asks to check an agent loop, tool permissions, or whether an agent can be stopped and traced.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,agents,tools,bounds
---

# Audit agent execution

The standard is `references/ai-agents-contract.md`. Read it before judging. S11 in `../audit-security/references/security-contract.md` still applies. Do not copy it. Cite this contract from `AGENTS.md`.

Read `jig.project.yaml`. If `model` is `none` or unset, say the profile does not call a model and stop.

## Report

A table of rule, status, evidence, and proposed change. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Agent execution: `.agents/skills/audit-ai-agents/references/ai-agents-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
