---
name: audit-web
description: "Audits web app source and builds for accessibility, data fetching, client state, bundle size, and Core Web Vitals. Use when the user asks about a11y, React or Next.js data fetching, or front-end performance budgets. For how a live page looks and behaves, use audit-screen."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit the web app

The standard is `references/web-contract.md`. Read it first. A slow page whose cause is unknown is the improve-performance skill.

## Look

List the routes, client components, the fetch module, caches, and stores. Take one list route and one detail route and follow the data from the server to the screen. With the app running, use both by keyboard only and read the accessibility tree. Build for production locally, then record bundle sizes and measure against the budgets.

A failing accessibility row says what a person cannot do. A failing performance row gives the budget and the measured value.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Do not disable a lint rule or raise a budget to get green. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
