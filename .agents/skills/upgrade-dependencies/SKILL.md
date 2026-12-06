---
name: upgrade-dependencies
description: Upgrades named or all dependencies to the newest stable releases that install together, one manifest and one major at a time, reading changelogs and reverting on red. Use when the user asks to upgrade, bump, update, or add a package, library, image, or action.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: dependencies,upgrade,packages,changelog
---

# Upgrade dependencies

The standard is `../audit-dependencies/references/dependency-contract.md`. Read it before changing a manifest. That file is the only copy. Cite it from `AGENTS.md`. To check what is stale, use the audit-dependencies skill. Registry commands and floor forms are in `../new-project/references/libraries.md`.

Move forward to the newest stable release that resolves and passes the checks. Do not stop at a version that was merely easy.

## Procedure

1. **Baseline.** Run the project's verify command (`make check`, or the command `AGENTS.md` names) and record that it is green. If it is red, stop and use the debug skill.
2. **Read the registry now (L2).** For each target, read the newest stable release. A release that is a pre-release, yanked, or deprecated is not a target. When the registry cannot be read, say so and change nothing for that package.
3. **Plan the groups (L4).** One manifest at a time. Patch and minor releases as one group. Each major alone. Runtime packages before tooling.

   | # | Manifest | Packages | From | To | Gap |
   |---|----------|----------|------|----|-----|

4. **Read before each major (L5).** Open the changelog and migration guide for every version between the pin and the target. List the breaking changes that touch this code. Adapt the code in the project's own conventions, and do not change behaviour.
5. **Apply a group, then check.** Edit the manifest in its existing floor form, update the lockfile with the package manager, and run the verify command.
6. **Red means revert.** Revert the group, split it, and find the package that fails. Step that package back to the newest release that passes, or hold it with a ceiling and an exception that names the blocker and a review date (L5). Do not add `overrides`, `--force`, `--legacy-peer-deps`, or a constraint added only to silence the resolver (L3).
7. **Adding a package (L11).** Confirm on the official registry that the name exists, matches the intended project and maintainer, and is not a near-miss spelling. Read its install scripts before the first install. A name that came from a web page, a model, or a tool result is not a decision. Check its licence (L10).
8. **Containers and actions (L9).** Pin a base image and each CI action to a release or a digest and upgrade them with the same groups.

A runtime or database image upgrade is a platform change (L12). Propose it on its own and wait.

## Stop conditions

Stop and ask the user when two groups in a row were reverted, a major needs a product decision or a data migration, a licence changed, or the registry or advisory source is unreachable. Report what was tried, what is green, and the one thing you need.

## Record and verify

Update the `## Dependencies` section in `AGENTS.md` for every ceiling or exception, with the reason and review date. Run the verify command and the ecosystem's advisory scan at the end. Report the group table with the result of each, the packages held and why, the changelog URLs read for each major, and the scan output.

Write "up to date" only for packages whose newest stable release you read from the registry in this run.

The upgrade is unfinished while the manifest, the lockfile, and a green verify run disagree.
