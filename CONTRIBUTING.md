# Contributing to jig

Thanks for improving these standards. The contract for each one lives under `.agents/skills/`. Every agent reads that directory.

## What belongs here

| In scope | Out of scope |
|----------|----------------|
| A skill directory agents can run from a symlink | A second copy of the same rules for one product |
| CLI changes for discovery and linking | A pasted prompt that restates `references/` |
| `AGENTS.md` when maintainer workflow changes | Secrets or machine-specific paths |

## Add a skill

Run `./bin/jig new <id> --category <category>`. It writes the `SKILL.md` and an `evals/<id>.yaml` from templates. Fill every `TODO`. `<id>` is kebab-case and matches `name`.

A distributed skill is verb-noun, two tokens or more: no role titles, no abbreviations, and no gerunds. A skill that checks an existing project against a standard uses the `audit-` prefix, and the second token is the subject of that standard. Its `metadata.category` stays the subject, such as `api`. A skill with `distribute: "false"` may be a single imperative, because that id is the slash command. Do not take a name shipped by Anthropic or OpenAI.

```yaml
---
name: my-skill-id
description: What it does and when to use it, in the third person. One line, at most 1024 characters.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: tag1,tag2
---
```

Put convention tables in `references/`. Put templates in `assets/`. The procedure cites those paths in backticks, for example `` `references/rest-rules.md` ``. `./bin/jig check` verifies the paths exist, including a sibling skill cited as `` `../other-skill/references/file.md` `` (from a `references/` file, `../../other-skill/...`).

Keep `SKILL.md` as steps: new project versus existing project, then inventory, then edits, then a command to run. Record app-specific exceptions in that repo's `AGENTS.md`. Do not instruct the agent to paste the reference into README or a tool rule.

Set `metadata.distribute: "false"` when the skill applies only to this catalog (see `commit`).

Numbered rules carry a severity: `mandatory`, `recommended`, `conditional`, or `advisory`. The words are in `profiles/schema.md`. A table uses a Severity column. A heading rule puts `Severity:` on the following line. `jig check` fails when a rule has none.

Add `jig.yaml` beside `SKILL.md`. The fields are in `.agents/skills/new-skill/references/execution-contract.md`. `jig new` writes the file. `name` and `version` match the frontmatter. `mode` is `build`, `audit`, `review`, `design`, `plan`, `verify`, or `orchestrate`.

`description` starts with a third-person verb and says "Use when ...". Keep `SKILL.md` under 500 lines. A skill with `disable-model-invocation: true` also needs `agents/openai.yaml`.

Every distributed skill has `evals/<id>.yaml`. The file is how this repository checks that a request loads this skill and that a neighbouring request loads another one. Three `should_trigger` prompts share wording with the description. Three `should_not_trigger` prompts belong to a different skill. `first_action` is the step before any edit. `./bin/jig check` fails on a missing file, a missing key, fewer than three prompts in a list, a leftover `TODO`, a prompt in both lists, or a trigger that scores closer to another skill. `./bin/jig eval <id>` prints the file. `./bin/jig eval <id> --run` scores the prompts by word overlap with the descriptions. The score is the check. Running a host is a separate, unproven step, recorded under Compatibility. A skill with `distribute: "false"` has no eval file.

`evals/fixtures/` holds sample inputs for the commands: a project with `database: none` for `jig context`, and evidence records for `jig evidence`.

Then:

```bash
./bin/jig check
python3 -m unittest discover tests
./bin/jig eval my-skill-id
```

Add a row to the README standards table.

## Change a skill

1. Edit the reference for a rule change, or `SKILL.md` for a procedure change.
2. Bump `metadata.version` when behavior changes (minor or major). Typos are a patch. `jig check` fails when skill files change against `main` and the version does not.
3. Keep Record/Verify endings in `new-skill/references/close.md`; cite that file instead of pasting a second copy.
4. Run `./bin/jig check`.

Published `name` values stay stable. `draft-pr-msg`, `audit-service`, `product-manager`, and `design-change` were renamed to `draft-pr`, `audit-integration`, `shape-feature`, and `record-decision`. The setup skill is `new-project`.

## Compatibility

Same skill files are not the same behaviour. `tests/test_jig.py` checks the catalog and the install path.

| Capability | What the test shows |
|------------|---------------------|
| Skill files | `jig check` agrees names, contracts, evals, versions, and profiles. |
| Link | `link` is idempotent, accepts a nested destination, and a dry run writes nothing. |
| Doctor | A removed link is reported, and `link` again heals it. |
| Unlink | Only links and copies that point into jig are removed. |
| Evidence and context | `jig evidence` and `jig context` accept the fixtures in `evals/fixtures/`. |

Linking installs one tree for Cursor, Claude Code, Codex, and Antigravity. That is file install. It is what `link`, `doctor`, and `unlink` prove.

No test in this repository runs Cursor, Claude Code, Codex, or Antigravity. Skill discovery, explicit invocation, loading `references/`, approval before a mutating skill, subagent orchestration, and a live agent following an eval prompt are unproven until a person runs them and records the result. Do not describe an unproven behaviour as supported. `jig eval --run` scores prompt wording. It does not run an agent. A badge in the README means the skill files can be linked. It does not mean a host was executed.

## CLI

`bin/jig` is Python 3, standard library only.

| Command | Purpose |
|---------|---------|
| `list` | Print id, category, and description from frontmatter |
| `check` | Names, descriptions, cited paths, contract rule ids, eval vocabulary, version bumps, and a single `.agents/skills` tree |
| `eval <id>` | Print the requests that should and should not load that skill |
| `eval <id> --run` | Score those requests against skill descriptions (optional `JIG_EVAL_CMD` for a model) |
| `show <id>` | Print the procedure |
| `show --full <id>` | Procedure plus references and assets |
| `link <dir>` | Symlink distributed skills into that repo and point `.claude/skills` at them |
| `link --user` | Symlink distributed skills for Cursor, Claude Code, Codex, and Antigravity on this machine |
| `link --dry-run` | Print the plan and write nothing |
| `unlink [--user\|<dir>]` | Remove only links and copies that point into jig |
| `doctor [--user\|<dir>]` | Report missing, broken, or stale links and the fix command |
| `new <id> --category <c>` | Scaffold a skill and its eval file |
| `list --json` | Catalog as JSON |
| `context <dir>` | Print which profile contracts apply to a project, and which are skipped |
| `evidence <file>` | Validate an evidence record |

Where symlinks are unavailable (Windows without Developer Mode), `link` copies the skill and marks it with `.jig-copy`. `doctor` reports a stale copy; re-run `link` to refresh it.

## Pull requests

The GitHub form is [`.github/pull_request_template.md`](.github/pull_request_template.md). It is generic: Testing names the verify command that project uses. `draft-pr` mirrors the form and, in this repository, fills Testing with the commands below.

- [ ] `./bin/jig check` passes
- [ ] `python3 -m unittest discover tests` passes
- [ ] new skill has an `evals/<id>.yaml`
- [ ] `name` matches the directory
- [ ] version bumped when behavior changed
- [ ] no second copy of a reference in the README or a tool-specific rule
- [ ] no secrets

Commit messages follow the [`commit` skill](.agents/skills/commit/SKILL.md). Branch, squash, and PR drafts are the `create-branch`, `squash`, and `draft-pr` skills. Commit and push only when asked.

```text
feat(skills): add a security-headers standard
fix(api): clarify hypermedia examples in the REST contract
docs: point the README at jig list
```

## License

Contributions are licensed under the same [GPL-2.0](LICENSE) license as the project.
