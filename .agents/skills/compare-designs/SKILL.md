---
name: compare-designs
description: "Compares ways to build a significant technical change, recommends one, and waits for a choice before code. Use when the user asks how to build something large, to choose between approaches or tools, revamp an architecture, or design an AI system."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: plan
---

# Compare designs

The standard is `references/design-contract.md`. Read it first. Make the options and the trade-off visible, recommend one, and stop. The answer goes in the conversation and not in a file.

1. Name what forces a decision now (DSN1), and what exists today with evidence from the code and real measurements (DSN2).
2. Look up what you are unsure of in the current official docs for the versions in use. Do not design on remembered behaviour.
3. Compare real options, including leaving it as it is (DSN3, DSN4). For a system that calls a model, also answer AI1 to AI8 in `../audit-ai-system/references/ai-system-contract.md`.
4. Show the comparison and stop (DSN8). Ask only for what the user alone knows (DSN11).

```markdown
## <title>
Why now: <the failure, limit, or need>
Today: <what exists and where>

| Option | Gains | Costs and risks | Can we go back? |
|--------|-------|-----------------|-----------------|
| Leave it | | | |
| <option> | | | |

Recommendation: <option>, accepting <trade-off>.
Gets harder: <...>. Deferred: <item: what would bring it back>
First slice: <the smallest step that proves it>
Touches: <directories, repositories, stored data>
Holds as long as: <the test, lint rule, or command that fails when this is broken>
```

**After the choice:** create no decision log, ADR, or design file. If the project already keeps one, add the entry there in its own format. If the user asks for a record, write it where they say. Otherwise the reason goes in the commit message (DSN14).

**Carrying it out:** stay inside what the comparison says it touches. Needing more is a new question to the user (DSN12). With stored data, write the migration and the way back before the change. If the user has said old data or clients need not keep working, plan a clean replacement and not a bridge. Finish by running the check it names (DSN13).

When only one option is honest, say so and go on without a comparison (DSN10).
