---
name: fix-bug
description: Orchestrates a bug fix from a reproduction to an evidence record, and stops when the debug skill's stop conditions are met. Use when the user reports a bug, a failing test, an error, a crash, or behaviour that is wrong or intermittent and wants it fixed through the workflow.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: workflow,bug,debug,evidence
---

# Fix a bug

The gates are `references/gates.md`. Read them before editing. This skill orders `debug` and `write-tests`. It does not copy the debugging contract.

## Procedure

1. Follow the debug skill from the start (B1). Reproduce before any edit. State expected and actual. Keep the hypothesis log.
2. Stop when the debug skill says to stop: three hypotheses ruled out, the same result twice, a need for production or a secret, or only a workaround (B2). Label a workaround and wait.
3. When the cause is found, the regression test is the one the debug skill requires, written with `write-tests` (B3).
4. Write `docs/jig-evidence/<slug>.yaml` using `../new-skill/references/evidence.md` (B4). `skill` is `fix-bug` and `mode` is `orchestrate`. `approval` is `pending` while a workaround is the only path, and `approved` when the regression test passed.
5. Run `./bin/jig evidence` on that file and report what it printed.

## Record the gates

Follow `../new-skill/references/close.md`. Add or update this line under Conventions in `AGENTS.md`.

```markdown
Bug fix: `.agents/skills/fix-bug/references/gates.md`
```

## Verify

Follow `../new-skill/references/close.md`.
