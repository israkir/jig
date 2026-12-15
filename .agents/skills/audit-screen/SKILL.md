---
name: audit-screen
description: Audits a running feature, page, or component for API integration, contract mapping, correctness, and look and feel, and waits before editing. Use when the user asks to exercise a live screen, judge appearance, or check that the UI shows what the API returned.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: screen
  tags: audit,screen,appearance,api,mapping
---

# Audit a live screen

The standard is `references/screen-contract.md`. Read it before judging a feature, page, or component. Audit the running screen against it. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

This audit opens one named target in a browser and watches the screen and the API together. Accessibility, the fetch module, and performance budgets are `audit-web`. The HTTP API's own design is `audit-restful-api`. A claim the docs make, checked by a command, is `audit-behavior`. Whether a shipped feature finishes its job is `audit-completeness`. A vendor client or webhook is `audit-integration`.

## Inventory

Name the feature, page, or component the user gave (L1). Take the URL from the running app or from the route `AGENTS.md` names. Take the contract from the schema, route model, or typed client that screen already uses (L3). If the app is not running, or no browser can be driven, say so and mark the live rules unproven.

## Exercise

Open the target. Perform the primary action and one alternate (empty, validation, or error) by clicking and typing (L7). For each action, record the method, path, and status beside what the screen showed (L2). Map each visible value to a contract field (L3). Judge the result (L4), the path a person takes (L5), and the appearance against a neighbouring screen in the same app (L6). Do not record tokens, cookies, or secret fields.

## Report

Build this table and stop. Wait for approval before editing (L8).

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Use the rule ids from the reference. A rule that passes still gets a row, with the URL and what was clicked. Status is pass, fail, or unproven. A proposed change names the rule it fixes and stays on this target.

A project with no web app records that under `## Exceptions`.

## Fix the approved rows

Edit only the rows the user approved, in the order the reference lists the rules. A defect in the request, the mapping, or the screen goes to `fix-bug`. A change that adds a capability or redesigns the screen goes to `shape-feature`. Leave accessibility, fetch architecture, performance, and the API's route design to the skills named above.

## Record the contract

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`.

```markdown
## Screen
Screen standard: `.agents/skills/audit-screen/references/screen-contract.md`
Target: <url or screen>
API contract: <schema, route model, or client module>
Exceptions:
- <one line each, with a review date, or "None.">
```

## Verify

Follow `../new-skill/references/close.md`.
