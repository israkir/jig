# Contributing

A skill earns its place by making an agent's result better on a job that comes up again. Fewer, shorter, and clearer is an improvement.

## Add or change a skill

Follow [`new-skill`](.agents/skills/new-skill/SKILL.md). An agent in this repository loads it when you ask for a new skill. The format is the [Agent Skills](https://agentskills.io) standard, so the same folder works in every agent:

```yaml
---
name: my-skill              # matches the folder
description: "Does X. Use when the user asks to Y. For Z, use other-skill."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: build           # plan, build, check, audit, or repo
---
```

Quote the description: an unquoted colon makes other tools skip the skill. `metadata.internal: true` keeps a skill in this repository, and the installer leaves it out.

Use only the keys above. A skill must behave the same in every agent, so `jig check` rejects keys, placeholders, and tool names that only one product understands. A skill with side effects says in its text that it acts only when asked, because Antigravity has no setting for that.

## Write a standard

A standard is a file of numbered rules in `references/`. Each rule has an id with a prefix no other file uses, a severity, and a line under `## Evidence` that says what proves it.

| Severity | Meaning |
|----------|---------|
| `mandatory` | Breaking it is a defect |
| `recommended` | The default. A project may choose otherwise and say why |
| `conditional` | Mandatory where the repository has that surface, otherwise not applicable |
| `advisory` | Worth knowing |

Cite a file of another skill as `` `../other-skill/references/file.md` ``. Paths are checked.

## Give the evidence

When a change rests on a decision someone could question, add a row to [`docs/evidence.md`](docs/evidence.md): the decision, the reason, and the source.

- Open the source and read it. A search summary or an agent's memory is not a source.
- Prefer the specification, the vendor's own documentation, or the original author. Claim no more than the page says.
- Label it documented, reported, practice, or ours. "Ours" is a fair answer. A source that does not quite fit is not.
- Name no private project.

## Check it

```bash
./bin/jig check
python3 -m unittest discover tests
./bin/jig eval --runs 5
```

`jig check` is free and runs in CI. It covers names, descriptions, portability between agents, cited paths, rule ids, version bumps, the README table, at least three routing prompts per skill, and a limit of 8,000 characters for all names and descriptions together.

`jig eval` sends every prompt in `evals/routing.yaml` to a model in one call and prints the wrong choices. The answers differ from one call to the next, so `--runs 5` asks five times, each in another order, and fails only on a choice that is wrong in most runs. Compare two wordings on the same day, because the whole result moves too. It uses `claude -p` with Haiku. Set `JIG_EVAL_CMD` to any command that reads a prompt on stdin to use another model. `--names-only` hides the descriptions, which is how Codex lists skills. Fix a wrong choice in the name or the description. Change the prompt only if it is unfair.

Neither shows that a skill gives good results. Run it on a real project and say in the pull request what it did.

## Try your change

```bash
git clone https://github.com/israkir/jig.git
cd jig
./bin/jig link
```

`jig link` points this machine's agents at your checkout, so an edit works in the next session. It needs Python 3 and no packages. Use either this or the installer in the README, not both: run `npx skills remove israkir/jig -g` before you link, and `./bin/jig unlink` before you install.

| Command | Does |
|---------|------|
| `jig link` | One link per skill in `~/.agents/skills` (Codex, Cursor, Antigravity) and `~/.claude/skills` (Claude Code) |
| `jig doctor` | Reports a missing, broken, or stale link |
| `jig doctor <project>` | Reports a project skill that a personal one hides |
| `jig unlink` | Removes only what points into jig |
| `jig list` | Every skill with its category and description, or `--json` |
| `jig show <id> --full` | One skill with its standard and templates, to paste into a chat that cannot load skills |

Where symlinks are unavailable, such as Windows without Developer Mode, `link` copies the skills. Run it again after each change. On Windows, call it as `python bin\jig link`.

## Pull requests

Ask your agent to open one, which follows the [`commit`](.agents/skills/commit/SKILL.md) skill, or use the [template](.github/pull_request_template.md) yourself. Keep one subject per pull request, and no secrets. Contributions are licensed under [GPL-2.0](LICENSE).
