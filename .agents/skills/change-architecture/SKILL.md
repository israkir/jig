---
name: change-architecture
description: Orchestrates an architecture change by recording a decision with implementation paths and verification, then stopping for approval. Use when the user asks to change the architecture, split a service, or tie a design decision to the code that must keep it true.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.1.0"
  category: dev
  tags: workflow,architecture,adr,verification
---

# Change the architecture

The gates are `references/gates.md`. Read them before editing. Follow the record-decision skill for the decision itself. Do not copy the design contract.

## Procedure

1. Follow the record-decision skill (C1). The ADR includes Implementation paths and Verification (T13, T14).
2. Stop while the status is `Proposed` (C2). Do not edit application code.
3. After acceptance, the next edit stays inside the paths the ADR names (C3). A file outside those paths is a new decision, not a silent expansion.
4. The verification named in the ADR is run before the work is called done (C4). A decision nothing checks is not finished.
5. Write `docs/jig-evidence/<slug>.yaml` using `../new-skill/references/evidence.md`. `skill` is `change-architecture`. `approval` is `pending` until the ADR is accepted, then `approved` after verification passes.

## Record the gates

Follow `../new-skill/references/close.md`. Add or update this line under Conventions in `AGENTS.md`.

```markdown
Architecture change: `.agents/skills/change-architecture/references/gates.md`
```

## Verify

Follow `../new-skill/references/close.md`.
