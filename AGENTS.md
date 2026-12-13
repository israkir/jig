# jig

Conventions and standards for agentic development. Apply them when setting up a new project or checking an existing one. Cursor, Claude Code, ChatGPT Codex, and Antigravity read this file and `.agents/skills/`.

## Where the text lives

Each skill is `.agents/skills/<id>/SKILL.md`. The convention tables are `references/` next to that skill. `assets/` holds templates. Those files are the only copies. Cursor, Claude Code, Codex, and Antigravity all use that directory.

Cursor, Codex, and Antigravity load `.agents/skills/` themselves. Claude Code loads `.claude/skills/`. `jig link <app>` points `.claude/skills` at `.agents/skills` with one symlink, so Claude reads the same tree. `CLAUDE.md` is `@AGENTS.md`. `agents/openai.yaml` inside a skill sets Codex invocation policy.

This repository keeps the skill text in `.agents/skills/` only.

Frontmatter in each `SKILL.md` is the machine-readable catalog (`name`, `description`, `metadata.version`, `metadata.category`, `metadata.tags`). The README table is the human index of the same skills. The Skills section routes a situation to one skill. Do not add another catalog.

## Commands

```bash
./bin/jig list
./bin/jig check
./bin/jig show <id>
./bin/jig link <app-repo>
./bin/jig link --user
./bin/jig doctor --user
./bin/jig new <id> --category <category>
./bin/jig context <project-dir>
./bin/jig evidence <file>
./bin/jig eval <id>
./bin/jig eval <id> --run
python3 -m unittest discover tests
```

Run `./bin/jig check` and the unit tests after every change. CI runs those and a lexical `jig eval --run` pass.

`link` creates symlinks back to the skill files in this repository. `jig link --user` places the distributed skills in `~/.agents/skills` and points `~/.claude/skills` and `~/.gemini/config/skills` at that directory, so Cursor, Claude Code, Codex, and Antigravity see one tree. `jig link <app>` does the same inside one repository. `metadata.distribute: "false"` stays in this repo (the git skills).

## Changing a convention

Edit the reference file. Keep the procedure in `SKILL.md` as pointers and steps. Bump `metadata.version` when behavior changes. Run `./bin/jig check`.

## Skills

Name the skill and read it before the work. Take the first row that fits.

| Situation | Skill |
|-----------|-------|
| Deliver a feature through to a verified change | `deliver-feature` |
| Question whether a feature should be built | `product-manager` |
| What to build next | `plan-roadmap` |
| Change the architecture and keep the decision verifiable | `change-architecture` |
| Record an ADR or choose between designs | `design-change` |
| Design an application that calls a model | `design-ai-system` |
| A failure, a failing test, a crash, or wrong behaviour | `fix-bug` |
| Restructure code and keep its behaviour | `refactor` |
| Add or change a test | `write-tests` |
| Call a vendor API, SDK, or webhook | `integrate-service` |
| Add, upgrade, or remove a package | `upgrade-dependencies` |
| A change is ready to merge | `review-change` |
| Check this repository or a project against a standard | the `audit-*` skill for that subject |
| Add a skill to this repository | `new-skill` |

An audit reports a table and waits. Edit only the rows the user approves. A scaffolded project copies its Skills section from `.agents/skills/new-project/assets/AGENTS.md`.

## Git

Commit and push only when asked. One name per action. The procedure is `.agents/skills/<name>/SKILL.md`. Each agent calls that name.

| Name | Cursor, Claude Code, Antigravity | Codex | ChatGPT |
|------|----------------------------------|-------|---------|
| `commit` | `/commit` | `$commit` | `@commit` |
| `create-branch` | `/create-branch` | `$create-branch` | `@create-branch` |
| `squash` | `/squash` | `$squash` | `@squash` |
| `draft-pr-msg` | `/draft-pr-msg` | `$draft-pr-msg` | `@draft-pr-msg` |

Commit messages follow the `commit` skill, including its rule against trailers.

## Product

Product standard: `.agents/skills/product-manager/references/product-contract.md`

Users: the maintainer, and other people who want this same set of engineering skills for their agents.

Goal: a linked project turns one feature request into a checkable evidence record.

Roadmap: `docs/roadmap.md`

Decisions: `docs/decisions.md`
