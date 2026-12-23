---
name: audit-dependencies
description: "Audits packages, dev tools, container images, and CI actions for outdated, vulnerable, conflicting, and unused ones. Use when the user asks what is outdated, unused, or vulnerable. To apply updates, use upgrade-dependencies."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit dependencies

The standard is `references/dependency-contract.md`. Read it first.

## Look

Find every manifest, lockfile, base image, and CI action. Run the verify command first: a red baseline is the first finding. Read the newest stable release of each direct dependency from its registry now, in one batch per manifest. `../new-project/references/libraries.md` has the commands. Run the ecosystem's advisory scan. Search for packages nothing imports or configures.

Add one table per manifest: package, group, current, newest stable, gap (patch, minor, major), and action (upgrade, hold, replace, remove). List only packages that need an action, and give the count that do not.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Apply upgrades with the upgrade-dependencies skill. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
