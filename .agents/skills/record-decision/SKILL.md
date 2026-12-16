---
name: record-decision
description: "Compares designs for a significant technical change and records the choice as an ADR before code. Use when the user asks how to build something large, to choose between approaches, revamp an architecture, design an AI system, or write an ADR."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: plan
---

# Record a technical decision

The standard is `references/design-contract.md`. Read it first. Make the options and the trade-off visible, recommend one, and stop.

1. Name what forces a decision now (ADR1), and what exists today with evidence from the code and real measurements (ADR2).
2. Look up what you are unsure of in the current official docs for the versions in use. Do not design on remembered behaviour.
3. Compare real options, including leaving it as it is (ADR3, ADR4). For a system that calls a model, also answer AI1 to AI8 in `../audit-ai-system/references/ai-system-contract.md`.
4. Write the record and stop (ADR8, ADR9). Ask only for what the user alone knows (ADR12).

```markdown
## YYYY-MM-DD: <title>
Status: Proposed
Why now: <the failure, limit, or need>
Today: <what exists and where>

| Option | Gains | Costs and risks | Can we go back? |
|--------|-------|-----------------|-----------------|
| Leave it | | | |
| <option> | | | |

Decision: <option>, accepting <trade-off>.
Gets harder: <...>. Deferred: <item: what would bring it back>
First slice: <the smallest step that proves it>
Touches: <directories, repositories, stored data>
Holds as long as: <the test, lint rule, or command that fails when this is broken>
```

It goes in `docs/decisions.md`, or where the project keeps decisions. Set the status when the user answers.

**Carrying it out:** stay inside what the record says it touches. Needing more is a new question to the user (ADR13). With stored data, write the migration and the way back before the change. If the user has said old data or clients need not keep working, plan a clean replacement and not a bridge. Finish by running the check the record names (ADR14).

Skip the record when only one option is honest (ADR11). Say so and go on.
