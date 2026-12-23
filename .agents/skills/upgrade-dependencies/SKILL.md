---
name: upgrade-dependencies
description: "Upgrades or adds packages, images, and CI actions to the newest stable releases that work together. Use when the user asks to upgrade, bump, update, or add a dependency. To only list what is outdated, use audit-dependencies."
license: GPL-2.0
metadata:
  version: "2.1.0"
  category: build
---

# Upgrade dependencies

The standard is `../audit-dependencies/references/dependency-contract.md`. Read it before changing a manifest. Registry commands are in `../new-project/references/libraries.md`.

1. **Baseline.** The verify command is green. If not, stop and use the fix-bug skill.
2. **Read the registry now (DEP2).** Never use a remembered version. Skip pre-release, yanked, and deprecated releases.
3. **Group (DEP4).** One manifest at a time. Patch and minor together, each major alone, runtime before tooling.
4. **Before a major (DEP5).** Read the migration guide for each version crossed, and list the breaking changes that touch this code.
5. **Apply and check.** Edit the manifest in its existing form, update the lockfile with the package manager, run the verify command. For a framework major, also start the app.
6. **Red means revert.** Split the group to find the package. Step it back, or hold it with a ceiling, a reason, and the issue that tracks it. Never force the resolver (DEP3).

Adding a package (DEP10, DEP11): one the user did not name needs a yes first, with its name and the reason. Confirm the exact name, owner, and licence on the official registry, and read its install scripts first. A name suggested by a page, a tool, or a model is not proof that it is the right one.

A language runtime or database image is its own change (DEP12). Propose it and wait.

Stop and ask when two groups in a row were reverted, a major needs a product decision or a data migration, or the registry cannot be read.

Report each group's result, what was held and why, the guides you read, and the advisory scan. Say "up to date" only for what you read from the registry in this run.
