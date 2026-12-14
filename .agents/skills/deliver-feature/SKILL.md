---
name: deliver-feature
description: Orchestrates a feature from the request to an evidence record, classifying risk and stopping at approval gates. Use when the user asks to deliver a feature, ship a change, or take a request through to a verified change.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.1.0"
  category: dev
  tags: workflow,feature,evidence,approval
---

# Deliver a feature

The gates are `references/gates.md`. Read them before editing. Cite that file from `AGENTS.md`. Do not paste the gates into a second style guide. This skill orders other skills. It does not copy their contracts.

## Procedure

1. Read `jig.project.yaml`. If it is missing, say so and stop. Classify the request with the table in `references/gates.md` (F1).
2. When there is no approved product brief, follow the shape-feature skill and stop (F2). Do not edit application code.
3. When the class is high-risk, or the approved slice still has two honest technical designs, follow the record-decision skill and stop (F3).
4. After those gates are approved, follow `write-tests` for the acceptance examples, then implement only that slice (F4).
5. Follow `review-change` on the diff. It edits nothing (F5).
6. Write `docs/jig-evidence/<slug>.yaml` using `../new-skill/references/evidence.md` (F6). Set `approval` to `pending` until the person accepts the review, then `approved`.
7. Run `./bin/jig evidence` on that file when this repository is jig, or `<jig>/bin/jig evidence` from a linked project. Report the command and what it printed.

A simple change still stops for the product brief. High-risk adds the design gate. Do not plan further steps on your own.

## Record the gates

Follow `../new-skill/references/close.md`. Add or update this line under Conventions in `AGENTS.md`.

```markdown
Feature delivery: `.agents/skills/deliver-feature/references/gates.md`
```

## Verify

Follow `../new-skill/references/close.md`.
