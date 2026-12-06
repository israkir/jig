---
name: audit-web
description: Audits a web app against the web standard for accessibility, state and data fetching, and performance budgets, and waits before editing. Use when the user asks to check, tidy, or improve a Next.js or browser UI for a11y, fetching, client state, or performance.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.1"
  category: dev
  tags: audit,web,accessibility,performance,nextjs,react
---

# Audit the web app

The standard is `references/web-contract.md`. Read it before judging a page. Audit the project against it. Do not redesign the project. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

Where files live follows `../audit-source-structure/references/source-structure.md`. Auth and browser security follow `../audit-security/references/security-contract.md`.

## Inventory

Locate the web root (`apps/web` or the path `AGENTS.md` names). List the routes under `src/app`, the `"use client"` files, the fetch module, and any `stores/`.

```text
apps/web/src/app|page.tsx|layout.tsx|"use client"
src/lib/api|fetch\(|useEffect\(|useSWR|useQuery
stores/|createContext|zustand|alt=|aria-|tabIndex
next/image|font|loading.tsx|error.tsx|Suspense
```

Open one list route and one detail route. Follow data from the server component or route handler into the UI. Keyboard-tab the same routes in the local app when it is running; if it is not, say so and judge from the markup.

Build this table and stop. Wait for approval before editing.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Use the rule ids from the reference. A rule that passes still gets a row, with its file and line. A failing accessibility row names the control and what a keyboard or screen-reader user cannot do. A failing performance row names the budget and the measured value. A proposed change names the rule it fixes.

A project with no web app records that under `## Exceptions`.

## Fix the approved rows

Edit only the rows the user approved, in the order the reference lists the rules. Prefer a server component and a smaller client leaf over moving more code to the client. Do not disable a lint rule, drop a budget, or add an `eslint-disable` to make a failure disappear.

A structural move of modules is a refactor: use the refactor skill so behaviour stays the same. A product change to what the page does is the product-manager skill.

## Record the contract

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`.

```markdown
## Web
Web standard: `.agents/skills/audit-web/references/web-contract.md`
Root: <apps/web, or path>
Fetch module: <src/lib/api.ts, or name>
Budgets: LCP <ms>, INP <ms>, CLS <n>, largest-route JS <kB gzipped>
Exceptions:
- <one line each, with a review date, or "None.">
```

## Verify

Follow `../new-skill/references/close.md`. Run the project's verify command once after the approved edits (`make check`, or the command `AGENTS.md` names). When a performance row was approved, rebuild the web app for production locally and report the measured budgets. Report the commands and what they printed.

