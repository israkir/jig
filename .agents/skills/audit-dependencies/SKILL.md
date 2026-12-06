---
name: audit-dependencies
description: Audits a project's libraries, dev and test tools, container images, and CI actions against the dependency standard, including staleness, conflicts, advisories, and unused packages. Use when the user asks to check, update, or tidy dependencies or packages.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.1"
  category: dev
  tags: audit,dependencies,packages,supply-chain
---

# Audit dependencies

The standard is `references/dependency-contract.md`. Read it before judging a manifest. Audit the project against it. Do not redesign the project. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

Registry commands and floor forms are in `../new-project/references/libraries.md`. The goal is every direct dependency, runtime, dev, and test, at the newest stable release that installs together and passes the verify command.

## Inventory

Find every manifest and lockfile, each container base image, and each CI action. Read the declared runtime versions from the README and `compose.yaml`.

```text
pyproject.toml|uv.lock|requirements
package.json|package-lock.json|pnpm-lock|yarn.lock
Dockerfile|compose.yaml|uses:
overrides|resolutions|legacy-peer-deps|--force
```

1. Run the project's verify command first and record that it is green. A red baseline is reported and the audit stops there (use the debug skill).
2. Read the newest stable release of each direct dependency from its registry now, as the libraries file describes. Never use a remembered version. When a registry cannot be read, say so and mark L2 unchecked.
3. Run the ecosystem's advisory scan (L7), and search for unused packages (L8).

Build this table and stop. Wait for approval before editing.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Then add one package table per manifest:

| Package | Group | Current | Newest stable | Gap | Action |
|---------|-------|---------|---------------|-----|--------|

`Gap` is patch, minor, major, or none. `Action` is upgrade, hold with ceiling, replace, or remove. Use the rule ids from the reference. A rule that passes still gets a row, with its evidence. A proposed change names the rule it fixes.

## Fix the approved rows

Apply approved upgrades with the upgrade-dependencies skill, in the order L4 sets. Remove only packages with the L8 evidence. Do not add `overrides`, `--force`, or a loosened constraint to make a conflict disappear.

## Record the contract

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`. 
```markdown
## Dependencies
Dependency standard: `.agents/skills/audit-dependencies/references/dependency-contract.md`
Licence policy: <allowed licences>
Last audit: <date>
Exceptions:
- <package: ceiling or hold, blocker, review date, or "None.">
```

## Verify

Follow `../new-skill/references/close.md`. Run the project's verify command once after the approved edits (`make check`, or the command `AGENTS.md` names). Report the command, what it printed, the package table before and after, and the scan output.

