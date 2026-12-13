---
name: audit-distributed-systems
description: Audits races, timeouts, duplicate effects, and queue behaviour against the distributed-systems standard, and waits before editing. Use when the user asks to check concurrency, retries, idempotency, messaging, or consistency.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,concurrency,idempotency,messaging
---

# Audit distributed behaviour

The standard is `references/distributed-systems-contract.md`. Read it before judging the code. Read `jig.project.yaml` first. A conditional rule whose stack value does not match is skipped, not a finding. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide.

## Inventory

List writers of shared rows, outbound calls, and consumers. Note the stack values `writers`, `calls`, and `messaging`.

## Report

A table of rule, status, evidence, and proposed change. Status is pass, fail, or skipped. Wait for approval before editing.

## Record

Follow `../new-skill/references/close.md`. Add or update this line in `AGENTS.md`.

```markdown
Distributed systems: `.agents/skills/audit-distributed-systems/references/distributed-systems-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
