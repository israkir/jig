---
name: plan-roadmap
description: Builds or revises a project roadmap from evidence, ordering work as now, next, and later by scored value and cost. Use when the user asks for a roadmap, a prioritised backlog, what to build next, or a quarterly plan.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: product
  tags: product,roadmap,prioritisation,planning
---

# Plan the roadmap

The standard is `../product-manager/references/product-contract.md`. Read it before ordering work. That file is the only copy. To judge one feature, use the product-manager skill.

A roadmap is a set of bets with outcomes, not a list of features. Each item states the problem it addresses and the measure that says it worked (P1, P2).

## Gather

Read `AGENTS.md`, the existing roadmap, `docs/decisions.md`, open issues, the TODOs in the code, and the failing or missing flows you can find. Ask the user, in one message, only what P10 reserves to them: the target user, the goal, the time horizon, and the capacity. Do not invent a customer or a metric.

## Draft and wait

Build the table. One row per bet. Score with P6 and show the inputs. Put an item with no evidence (P3) in `later`, marked "needs evidence", never in `now`.

| Bucket | Bet | Problem and user | Outcome and measure | Score and guessed inputs | Depends on | Evidence |
|--------|-----|------------------|---------------------|--------------------------|------------|----------|

Rules for the buckets:

- `now`: evidence exists, scope is one slice (P5), and it fits the stated capacity. Keep it to what the capacity allows.
- `next`: scored and shaped, waiting on capacity or a dependency.
- `later`: a hypothesis, with the signal that would promote it.
- `not doing`: ideas rejected, each with the reason (P12).

Also list the gaps you found with P11 and the debt that blocks `now` items. Name the single riskiest assumption in the plan and the cheapest way to test it.

Stop. Wait for approval before writing the roadmap file.

## Write

Write the approved plan to the path `AGENTS.md` names under `## Product`, or `docs/roadmap.md` when none is named. Keep the table, the date, and the review date. Record the decisions under P12. Add or update the `## Product` section from the product-manager skill.

## Verify

Report the file written, the count of bets per bucket, the riskiest assumption, and the questions still open. Run the project's verify command when files other than docs changed.

The roadmap is unfinished while a `now` item has no outcome measure or no evidence.
