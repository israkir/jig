---
name: audit-behavior
description: Checks a program against the outcomes its own docs and help text promise, running one check per claim that can fail, and waits before editing. Use when the user asks whether the software delivers what it is supposed to do, or to prove a stated command on a disposable copy.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: behavior
  tags: audit,behavior,acceptance,claims
---

# Audit behaviour

The standard is `references/behavior-contract.md`. Read it before judging. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide.

This audit asks whether the program does what it claims. The claims come from the project's own words. A test-suite review is `audit-tests`. A new test is `write-tests`. A failure that is already known is `fix-bug`.

## Inventory

Read the README, the command help or the command list, and the Goal line in `AGENTS.md` (B1). Write each claim as one outcome a person can observe (B2). Skip a wish the project did not write.

## Check

For each claim, run the cheapest check that fails when the outcome is absent (B3). Prefer a test the project already has. Otherwise run one command against a disposable copy. Do not point that command at the user's live home, production data, or real credentials.

## Report

A table of claim, check, result, and evidence. Result is pass, fail, or unproven. Wait for approval before editing (B4).

| Claim | Check | Result | Evidence |
|-------|-------|--------|----------|

A fail is handed to `fix-bug` after approval. A claim with no check is handed to `write-tests` after approval. The check calls the program the user runs (B5).

## Record

Follow `../new-skill/references/close.md`.

```markdown
Behaviour: `.agents/skills/audit-behavior/references/behavior-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
