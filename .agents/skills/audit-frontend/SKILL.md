---
name: audit-frontend
description: "Audits a web front end in browser and source: data against the API, states, layout, accessibility, fetching, bundle size. Use when the user asks to check a page, screen, flow, recent UI work, a11y, or React code. To restyle it, use improve-design."
license: GPL-2.0
metadata:
  version: "1.2.5"
  category: audit
---

# Audit the front end

There are two standards. Read the one the request needs, or both for a general check:

- How a page looks, behaves, and matches its data: `references/screen-contract.md`.
- Accessibility, data fetching, client state, and performance budgets: `references/web-contract.md`.

The project's own design and wording rules win where they differ. A slow page whose cause is unknown is the improve-performance skill.

## Look

**In the browser.** Start the app the way the project documents, and confirm the server is running the code under audit. Use a documented test account, never the person's own. With no test account or no browser tool, the pages you could not reach are unproven: say so, and do not pass them from source.

For each page, do the main action and one alternate by clicking and typing, with the network log open. Compare what is shown with what the API returned. Check a phone width, a desktop width, and one between, and the console. Read the accessibility tree or the page text for content, and take a screenshot only to judge appearance, in one theme. Check contrast in the other themes from the computed styles. Measure what the user gets, not one element's box: a small button can have a larger hit area in a pseudo-element. Pick data that can break it: the largest, the empty, the newest, and one that failed to load.

**In source.** List the routes, client components, the fetch module, caches, and stores. Follow one list route and one detail route from the server to the screen. Use both by keyboard only. Build for production locally, then record bundle sizes and measure against the budgets.

A failing accessibility row says what a person cannot do. A failing performance row gives the budget and the measured value.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A wrong value is fixed where it first goes wrong, which may be another repository: ask before changing that one. Check each fix in the browser. Do not disable a lint rule or raise a budget to get green. A new look goes to the improve-design skill, and a change in what the screen does to the shape-feature skill. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
