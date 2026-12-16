# jig

Skills and engineering standards for coding agents. The product is the text in `.agents/skills/`.

Users: the maintainer, and people who want the same skills for their agents.
Goal: one request becomes a verified change, with proof you can rerun.

## Commands

```bash
./bin/jig check                        # names, links, rule ids, sizes, routes
python3 -m unittest discover tests     # the CLI
./bin/jig eval                         # which skill a model picks; one model call
./bin/jig eval <id> --names-only       # only mistakes about <id>, as Codex sees it
./bin/jig new <id> --category <plan|build|check|audit>
./bin/jig link                         # this machine's agents follow this checkout
```

Run the first two after every change. CI runs the same two. Run `jig eval` after changing a name or a description.

People install with `npx skills add israkir/jig`. `bin/jig` is for working on the skills.

## Layout

- `.agents/skills/<id>/SKILL.md` is the procedure, `references/` the standard, `assets/` the templates. These are the only copies. `.claude/skills` is not committed here.
- `bin/jig` is Python 3, standard library only.
- `evals/routing.yaml` holds the requests each skill should answer.
- `docs/decisions.md` records why the set looks like this.

## Rules

- Change a rule in its reference file. `SKILL.md` points to it and does not repeat it.
- Rule ids are unique in the whole repository. Each standard has its own prefix.
- Bump `metadata.version` when a skill changes.
- Follow `new-skill` to add, merge, rename, or remove a skill.
- The text is public. Use no name, path, or detail from a private project.
- Commit and push only when asked, and follow the `commit` skill.

Use the skills here as in any project. They are listed in `README.md`.
