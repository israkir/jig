---
name: new-skill
description: Scaffolds a new skill in the jig repository from the template and its eval file. Use when the user asks to add a skill to jig.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity. Invoked by name.
metadata:
  version: "1.2.2"
  category: repo
  tags: skills,scaffold
  distribute: "false"
---

# New skill

Run `./bin/jig new <id> --category <category>`. It writes `.agents/skills/<id>/SKILL.md` from `assets/SKILL.md`, `jig.yaml` beside it, and `evals/<id>.yaml` from `assets/eval.yaml`. The eval file is the check that a request loads this skill and that a neighbouring request loads another one. Fill three `should_trigger` prompts, three `should_not_trigger` prompts, and `first_action`. `./bin/jig eval <id> --run` scores that wording against the skill descriptions.

The execution contract is `references/execution-contract.md`. `mode`, `mutates_files`, and `requires_approval` live in `jig.yaml`, not in frontmatter. An evidence record follows `references/evidence.md`.

Then:

1. Replace every `TODO` in `SKILL.md`, `jig.yaml`, and the eval file. Keep the description to what the skill does and when to use it. `jig.yaml` `version` matches `metadata.version`.
2. Put convention tables in `references/` and cite them in backticks from `SKILL.md`.
3. For Record and Verify, cite `references/close.md` instead of pasting a second copy. Keep only the skill's own `AGENTS.md` section body in `SKILL.md`.
4. Add a row to the README standards table.
5. Run `./bin/jig check` and `python3 -m unittest discover tests`.

Report the commands you ran and their results.
