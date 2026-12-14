---
name: audit-backup-recovery
description: Audits backup coverage and whether a restore has been run on a copy, and waits before editing. Use when the user asks to check backup integrity or a restore procedure.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,backup,restore,recovery
---

# Audit backup and restore

The standard is `references/backup-recovery-contract.md`. Read it before judging. Read `jig.project.yaml` first. Schema design stays in `../audit-database/references/database-contract.md`. Do not copy that contract. A conditional rule whose stack value does not match is skipped, not a finding. Cite this standard from `AGENTS.md`.

## Report

A table of rule, status, evidence, and proposed change. Status is pass, fail, or skipped. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`.

```markdown
Backup and restore: `.agents/skills/audit-backup-recovery/references/backup-recovery-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
