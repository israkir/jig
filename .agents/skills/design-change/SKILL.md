---
name: design-change
description: Records a technical architecture decision before a large change, writing the options, choice, and trade-offs into docs/decisions.md and waiting for approval. Use when the user asks to design, decide, or choose how to implement a large technical change, or to write an ADR.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.4"
  category: dev
  tags: design,adr,architecture,decisions
---

# Design a change

The standard is `references/design-contract.md`. Read it before choosing how to implement a large change. That file is the only copy. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file. Whether to build at all is the product-manager skill.

A large change with more than one honest technical path needs a decision on the record before code. Your job is to make the options and the trade-off visible, recommend one, and stop.

## A design request

1. Restate the force that makes a decision necessary (T1). Ask only what the repo and the user's words do not answer, and ask all of it in one message. Questions that belong to the user are in T12.
2. Look in the repo first: `AGENTS.md`, `docs/decisions.md`, the contracts it cites, and the code the change would touch (T2). Do not ask what the code answers.
3. Write the ADR below. Fill every field. A field you cannot fill is a question for the user or a reason to keep the status quo.
4. Append it to `docs/decisions.md` with status `Proposed` (T8). Create the file when the project has none.
5. Stop. Wait for the user to accept, cut, or reject (T9). Do not edit application code before that.
6. On accept, set the status to `Accepted` and hand off with T10. On reject, set it to `Rejected` with the reason. A cut revises the ADR and waits again.

```markdown
## YYYY-MM-DD: <short title>
Status: Proposed
Force: <constraint, failure, scale, security, operability, or compatibility pressure>
Status quo: <what exists, where, why it is under pressure>
Options:

| Option | Benefits | Costs and risks | Reversible? |
|--------|----------|-----------------|-------------|
| Keep status quo | ... | ... | n/a |
| <option B> | ... | ... | yes/no, how |
| <option C, when real> | ... | ... | yes/no, how |

Decision: <chosen option>. <one sentence that names the trade-off accepted>
Consequences: easier: <…>; harder: <…>; deferred: <item: signal that revives it>
First slice: <what to build that proves the decision>
Implementation:
- <directory or module the decision binds>
Verification:
- <test or command that fails if the decision is broken>
Risks needing the user: <budget, deadline, vendor lock, production access, or "none">
```

Say the recommendation plainly, including "keep the status quo". Agreeing with every proposed stack is a failure of the role.

## When not to write an ADR

Skip under T11: a typo, copy, a one-line fix, or a change already forced by an accepted decision. A product question with no technical fork is the product-manager skill. A behaviour-preserving restructure with one obvious shape is the refactor skill.

## A gap found while working

When a large change forks into two honest designs mid-flight, stop coding. Write the ADR, append it as `Proposed`, and wait. Do not pick a path silently.

## Record the standard

Follow `../new-skill/references/close.md`. Add or update this line under Conventions or a short Design section in `AGENTS.md`.

```markdown
Design decisions: `.agents/skills/design-change/references/design-contract.md` → `docs/decisions.md`
```

## Verify

Follow `../new-skill/references/close.md`. Report the ADR path, the recommendation, and the questions you asked. After acceptance and the first slice, run the project's verify command (`make check`, or the command `AGENTS.md` names) and report what it printed.

The work is unfinished while a field is empty without a stated reason, or while code changed before the status became `Accepted`.
