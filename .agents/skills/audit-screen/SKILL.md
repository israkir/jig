---
name: audit-screen
description: "Audits a running page, flow, or component in the browser: data shown against the API, states, layout, wording, and usability. Use when the user asks to check, review, or exercise a live screen or recent UI work. For accessibility code, bundle size, or fetching patterns, use audit-web."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit a live screen

The standard is `references/screen-contract.md`. Read it first, then the project's own design and wording rules, which win where they differ.

## Look

Start the app the way the project documents, and confirm the server is running the code under audit. Use a documented test account, never the person's own. With no test account or no browser, the pages you could not reach are unproven.

For each page: do the main action and one alternate by clicking and typing, with the network log open. Compare what is shown with what the API returned. Check phone and desktop widths, and the console. Read the accessibility tree or the page text for content, and take a screenshot only to judge appearance.

Measure what the user gets, not one element's box: a small button can have a larger hit area in a pseudo-element.

Pick data that can break it: the largest, the empty, the newest, and one that failed to load.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A wrong value is fixed where it first goes wrong, which may be another repository. Check each fix in the browser. A redesign goes to the shape-feature skill. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
