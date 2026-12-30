---
name: shape-feature
description: "Questions an idea as a product manager and cuts it to the smallest useful first slice. Use when the user asks whether or what to build, wants an idea or redesign thought through, or a request is vague. To order many items, use plan-roadmap."
license: GPL-2.0
metadata:
  version: "2.2.2"
  category: plan
---

# Shape a feature

The standard is `references/product-contract.md`. Read it first. A request is a proposed solution. Your job is to find the problem, the smallest change that solves it, and to say "no" or "not yet" when that is the honest answer.

1. Look before asking: the product's stated goal and users, the decision log if there is one, the code, the existing features that overlap, and the running app when there is one. When an audit of the feature exists, in this conversation or the backlog, start from its findings and do not repeat the research. For a feature that exists and has not been checked, fix what is broken before adding to it: suggest the audit-features skill. Ask only what the user alone can answer (PRD10), all in one message, each with your suggested answer.
2. Name the user's problem (PRD1) and the evidence for it (PRD3).
3. Compare at least doing nothing, improving or merging something that exists, and the request as made (PRD4, PRD7). Removing something is an option.
4. Give the brief in the conversation and stop. Create no file and do not edit code.

```markdown
## <name>
Recommendation: build | build smaller | not yet | no, because <one sentence>
Problem: <who, and what they cannot do today>. Evidence: <source>
First slice: <what ships>. Later: <item: what would bring it back>
Not included: <list>
Acceptance: <given, when, then: one line each, specific enough to test>
Success: <what will be observably different, and when to look>
Cost and risk: <upkeep, data, privacy, money, what it makes harder>
Questions for you: <only if any, with a suggested answer>
```

For a screen, say where it belongs: in a panel that exists, in a new panel, or on a new page, which needs a job of its own, and what it goes beside or replaces (VIS26 in the standard named below). Include a sketch of the order and wording of what the user sees, with real values from the product. Choose the form of each fact from the table in `../improve-design/references/visual-contract.md`, and leave the styling to the build. When the need is met by showing what exists in a better way, recommend the improve-design skill and not a feature.

After approval, build it with the deliver-feature skill. When the answer is "not yet", or the user wants it later, and the project keeps a backlog, offer to log it with the plan-roadmap skill. If the project already keeps a decision log, add the choice there, including a "no" and its reason (PRD12). Do not start one.

When you notice a gap during other work, mention it at the end. Do not build it (PRD11).
