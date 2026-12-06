---
name: audit-product
description: Audits a project's roadmap, backlog, and decision log against the product standard, including missing outcomes, evidence, and recorded decisions. Use when the user asks to check, tidy, or sanity-check a roadmap, backlog, or product plan.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: product
  tags: audit,product,roadmap,backlog
---

# Audit the product plan

The standard is `../product-manager/references/product-contract.md`. Read it before judging a plan. Audit the project against it. Do not redesign the product, and do not pick the user's goal or metrics (P10). Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

## Inventory

Locate the roadmap, the backlog or open issues, the decision log, and the `## Product` section of `AGENTS.md`. Note each roadmap item's bucket, outcome, evidence, and score, and the review date.

```text
roadmap|backlog|decisions|TODO|FIXME
outcome|metric|target|evidence
```

Check these against the contract:

- An item that names only a solution (P1), or has no measure (P2).
- An item in `now` with no evidence (P3), or with a guessed score input not marked (P6).
- A feature that overlaps an existing one with no merge or removal proposed (P7).
- A `now` list larger than the stated capacity, or an item with no first slice (P5).
- A vague acceptance line such as "fast" (P9).
- Missing goal, users, or decision log, or rejected ideas not recorded (P10, P12).
- A review date that has passed.

Build this table and stop. Wait for approval before editing.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Use the rule ids from the reference. A rule that passes still gets a row, with its evidence. A proposed change names the rule it fixes. Where the fix needs something only the user owns (P10), the change is a question for them, not a guess.

## Fix the approved rows

Edit only the approved rows, in the contract's order. Move an item without evidence out of `now`. Do not invent evidence, a metric, or a customer. Record a removed or rejected item in the decision log with the date and reason.

## Record

Add or update the `## Product` section described in the product-manager skill. Create `CLAUDE.md` containing `@AGENTS.md` only when that file is missing.

## Verify

Report the table with each row's final status. Run the project's verify command (`make check`, or the command `AGENTS.md` names) when files other than docs changed.

The audit is unfinished while a failing rule is neither fixed nor recorded under `## Exceptions` in `AGENTS.md`.
