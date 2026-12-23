---
name: plan-roadmap
description: "Orders a roadmap or backlog by evidence, value, and cost, logs an item with its reason, or takes the next one. Use when the user asks what to do next, wants priorities or a roadmap review, or says to add something to the backlog. For one feature, use shape-feature."
license: GPL-2.0
metadata:
  version: "3.0.0"
  category: plan
---

# Plan the roadmap

A roadmap says where the product is going: the goal, the outcomes that show it, and what is ruled out. The backlog holds the work: one file per item, with its reason, and one index over all of them. Keep them apart, so that no item is listed twice. The standard for an item is `../shape-feature/references/product-contract.md`.

A project with its own tracker, tool, or skill for this keeps it. Otherwise use `assets/backlog.py`, called `backlog` below. It needs only Python 3 and Git, and `--help` lists the commands. It numbers the items, moves the rest when one arrives, changes, or closes, and refuses a broken change with the reason. Do not work out an order yourself or read every file.

| Asked | Run in the project |
|-------|--------------------|
| What is next? | `backlog next` |
| What is open? | `backlog list`, with `--why` for the reasons |
| Is this logged? | `backlog find <words>` |
| More or less urgent | `backlog set <id> priority=high` |
| This one before that one | `backlog set <id> before=<other id>` |
| Not now | `backlog set <id> status=parked revisit_when="<signal>"` |

An index moves, so name an item by its id. The user decides priority, placement, and parking: set them when the user said so, and propose them otherwise.

**The first time:** the project has no `backlog/` folder. Say that you will add one, and wait for a yes unless the user asked for a backlog. For several repositories kept side by side, copy the tool into one of them with a `backlog.json`, as its first lines describe.

## Log an item

1. `backlog find <words>`. If it exists, add the new evidence with its date. If it is parked, ask whether its signal has come.
2. Name who has the problem and the evidence (PRD1, PRD3). If it is not worth doing, say so instead of logging it.
3. `backlog new <id> --title … --why … --type …`. Pass `--priority` only when the user gave one.
4. Replace each TODO in the file it names: the options with "do nothing" (PRD4), the first slice (PRD5), and criteria that can be tested (PRD9).
5. When an agent could start from the file alone: `backlog set <id> status=ready effort=S|M|L`. Otherwise leave it an idea, or set it blocked with what it waits for.

## Take the next item

Only when asked. `backlog next`, then `backlog show <id>`. Check it against the code, because it may be done or out of date. `backlog start <id> --by <branch>` keeps a second agent away. Build it with the deliver-feature skill, or fix-bug for a defect. An item is not an approval for a step that needs the user's yes. If you stop early, write in it what you learned and run `backlog stop <id>`.

When it ships, tick each criterion on proof and run `backlog done <id>`. That deletes the file, and Git keeps it. The deletion belongs in the commit that ships the work.

## Review the roadmap or the backlog

Read the goal, the open items, recent commits, and known failures, and use the product when it runs. Report in one table each item that shipped, repeats another, has no evidence or outcome, or has met its signal, with the change you propose. Broken trust, such as wrong data, lost data, or security, goes ahead of new features. Name the riskiest assumption and the cheapest way to test it. Ask only what is the user's to decide: the goal, the target user, the horizon, and the capacity. Wait before editing.

When a roadmap file still lists work, propose to move each open entry into the backlog after checking it against the code, and to leave the goal, the outcomes, and what is ruled out.
