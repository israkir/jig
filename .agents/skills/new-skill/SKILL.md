---
name: new-skill
description: "Adds or changes a skill in the jig repository. Use when the user asks to add, merge, rename, or rewrite a jig skill."
license: GPL-2.0
metadata:
  version: "2.2.0"
  category: repo
  internal: true
---

# Add or change a skill

A skill costs tokens in every session and can make results worse. Add one only for a job that comes up again and that an agent does badly without it.

1. **Show the need.** Name two or three real requests. Try one without the skill and note what went wrong. If an existing skill covers most of it, extend that one.
2. **Name it.** Verb and noun. The name alone has to say when to use it, because some agents list names and no descriptions. Check that it is not a built-in command of any agent.
3. **Create it.** `./bin/jig new <id> --category <audit|build|check|plan>`.
4. **Write it.**
   - Description, in quotes: what it does, "Use when" in the user's own words, and the neighbour to use instead. About 250 characters.
   - Body: the result, the steps where order matters, when to stop, and the proof. Give the reason for a rule that looks odd. Leave out what a good engineer does anyway.
   - A standard with numbered rules goes in `references/`, one level deep, with its own prefix.
   - Write for every agent. Use only `name`, `description`, `license`, and `metadata`. Name the action and not a product's tool, and say what to do when there is no browser or second agent. `jig check` rejects the syntax only one product understands.
   - Say what to do. Keep "never" for what does real damage.
5. **Test it.** Add at least three prompts to `evals/routing.yaml`, worded as a user would type them, without the skill's name. Run `./bin/jig eval --runs 5`, then use the skill on a real project and fix what it got wrong.
6. **Finish.** Bump `metadata.version`, add the README row, and run `./bin/jig check` and `python3 -m unittest discover tests`.

Removing or merging a skill follows the same end: routes, README, `AGENTS.md`, and every mention of the old name. Delete the whole folder and leave no stub: `npx skills update` offers to remove a user's copy only when the skill is gone from here. Do not give an old name to a different job, because an update would replace the old skill without a word. Run `./bin/jig link` to clear it from this machine.
