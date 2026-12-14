# Skill execution contract

Each skill has one `jig.yaml` next to `SKILL.md`. That file is the machine-readable execution contract. Frontmatter stays the catalog hosts already read. Do not put these keys in frontmatter.

`./bin/jig check` reads `jig.yaml`. A missing file, an unknown key, or a value that disagrees with `SKILL.md` fails the check.

| Field | Meaning |
|-------|---------|
| `name` | Same as the directory and as `name` in frontmatter. |
| `version` | Same as `metadata.version`. |
| `purpose` | One sentence. What the skill is for. No `TODO`. |
| `mode` | One of `build`, `audit`, `review`, `design`, `plan`, `verify`, `orchestrate`. |
| `mutates_files` | `true` when the skill's job writes files. `false` when it only reports. |
| `requires_approval` | `true` when the skill must stop for a person before it writes or before anyone acts on the report. |
| `inputs.required` | Names of inputs the skill cannot start without. |
| `inputs.optional` | Names of inputs it can use when they exist. |
| `outputs` | Names of artifacts the skill produces. At least one. |

Modes:

| Mode | What the agent does |
|------|---------------------|
| `build` | Makes the change the user asked for. |
| `audit` | Inspects and reports. Edits only rows a person approved. |
| `review` | Judges a proposed change and edits nothing. |
| `design` | Records a technical decision and waits. |
| `plan` | Cuts work into a brief or a roadmap and waits. |
| `verify` | Runs checks and records the result. |
| `orchestrate` | Orders other skills. It does not copy their contracts. |

An audit or a review sets `mutates_files: false`. A workflow that writes an evidence file sets `mutates_files: true` and `requires_approval: true` when a gate must pass first.

`jig new` writes a `jig.yaml` full of `TODO` markers. Replace them before `jig check` will pass.
