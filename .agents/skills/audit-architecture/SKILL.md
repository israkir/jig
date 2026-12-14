---
name: audit-architecture
description: Audits the tree and the tests against accepted architecture decisions and the project profile, including capacity, and waits before editing. Use when the user asks to check architecture drift, structural problems, or scaling limits.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.1.0"
  category: dev
  tags: audit,architecture,adr,capacity
---

# Audit architecture drift

The standard is `references/architecture-contract.md`. Read it before judging. Decisions live in `docs/decisions.md`. The design contract stays in `../record-decision/references/design-contract.md`. Do not copy it. Cite this standard from `AGENTS.md`.

## Report

A table of rule, status, evidence, and proposed change. Compare accepted ADRs with the directories and tests they name. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Architecture: `.agents/skills/audit-architecture/references/architecture-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
