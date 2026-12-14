---
name: audit-completeness
description: Audits shipped features for completeness across data, integrity, UX friction, and insight, and waits before editing. Use when the user asks to criticize, harden, or make current features robust without adding a feature.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: product
  tags: audit,completeness,friction,insight,integrity
---

# Audit completeness

The standard is `references/completeness-contract.md`. Read it before judging a feature that already ships. Audit the project against it. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

This audit asks whether each shipped feature finishes the job it already claims, for the user the project names, with sound data, one set of facts, a short path, and an insight that answers that job. Whether to add a capability is the shape-feature skill. A roadmap or a backlog is `audit-product`. A claim the docs already make is `audit-behavior`. Accessibility, fetching, and performance are `audit-web`.

## Inventory

List the features a person can use today: screens, commands, and flows named in the README, the command list, or the routes (C1). For each one, copy the user and the purpose from the project's own words (C2). Skip a wish the project did not ship.

Open the feature. Follow one fact from its source into every place that shows it: table, chart, export, and the next screen.

## Report

Build this table and stop. Wait for approval before editing (C7).

| Feature | Purpose | Lens | Evidence | Proposed hardening |
|---------|---------|------|----------|--------------------|

Use the rule ids from the reference. A rule that passes still gets a row, with the feature and the file or screen. Lens is completeness, data, integrity, UX, or insight (C3 to C6). A proposed hardening stays inside that feature. A change that adds a capability is removed from the row and handed to the shape-feature skill as a brief.

A project with no shipped feature records that under `## Exceptions`.

## Fix the approved rows

Edit only the rows the user approved, in the order the reference lists the rules. After approval, a defect goes to `fix-bug`. A change in behaviour goes to `deliver-feature`, which still stops for a product brief (C7).

## Record

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`.

```markdown
## Completeness
Completeness standard: `.agents/skills/audit-completeness/references/completeness-contract.md`
```

## Verify

Follow `../new-skill/references/close.md`.
