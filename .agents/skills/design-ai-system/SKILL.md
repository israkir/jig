---
name: design-ai-system
description: Records the architecture of an application that calls a model, including tools and evaluation data, and waits for approval. Use when the user asks to design an AI system, a model integration, or an agent loop.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.1.0"
  category: dev
  tags: design,ai,models,tools
---

# Design an AI system

The standard is `references/ai-system-contract.md`. Read it before choosing a shape. Security rule S11 in `../audit-security/references/security-contract.md` still applies. Do not copy S11 into this file or into the decision. Cite both from `AGENTS.md`.

A project that calls a model selects the `ai-engineering` profile, or sets `model: yes` on its own profile.

## Procedure

1. Read `jig.project.yaml`. If `model` is `none` or unset, say so and stop.
2. Write the decision with the record-decision skill, and fill M1 to M4 that apply.
3. Stop while the decision is `Proposed`.

## Record

Follow `../new-skill/references/close.md`.

```markdown
AI system: `.agents/skills/design-ai-system/references/ai-system-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
