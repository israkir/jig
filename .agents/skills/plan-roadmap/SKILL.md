---
name: plan-roadmap
description: "Builds or checks a roadmap or backlog, ordering work by evidence, value, and cost. Use when the user asks what to do next, wants priorities, or asks to review an existing roadmap. For one feature, use shape-feature."
license: GPL-2.0
metadata:
  version: "2.1.0"
  category: plan
---

# Plan the roadmap

The standard is `../shape-feature/references/product-contract.md`. Read it first. A roadmap is a short list of bets with outcomes, not a list of features.

1. Read the product goal, the existing roadmap, decisions, open issues, TODOs, recent commits, and known failures. Check what the roadmap calls done against the code. Use the product when it runs.
2. Ask in one message only what is the user's to decide: the goal, the target user, the time horizon, and the capacity. Suggest an answer to each.
3. Draft the table and wait.

| When | Bet | Problem and who has it | Success looks like | Evidence | Cost | Depends on |
|------|-----|------------------------|--------------------|----------|------|------------|

- **Now:** has evidence, fits the capacity, and is one slice (PRD5). Keep it to three or fewer for one person.
- **Next:** shaped, and waiting on capacity or a dependency.
- **Later:** a guess, with the signal that would promote it.
- **Not doing:** rejected, with the reason.

Put broken trust, such as wrong data, lost data, or security, ahead of new features. Name the riskiest assumption and the cheapest way to test it.

**Checking an existing roadmap:** report each item that has no outcome, no evidence, overlaps another, is already done, or is past its review date, with the change you propose. Wait before editing.

After approval, update the roadmap where the project keeps it, with the date, what was dropped, and why. If it keeps none, the table in the conversation is the result. Offer to save it, and create a file only on a yes.
