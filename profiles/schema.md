# Project profile

A profile names the stack and the skills that apply to it. Files live in `profiles/<id>.yaml`. A project points at one profile from `jig.project.yaml` in its root and overrides only the stack values that differ. Other exceptions stay in that project's `AGENTS.md` under `## Exceptions`.

`./bin/jig check` validates every profile in this repository. `./bin/jig context <dir>` reads a project's `jig.project.yaml` and prints the contracts that apply and the ones that are skipped.

## Profile

| Field | Meaning |
|-------|---------|
| `id` | Matches the file name. |
| `summary` | One sentence. |
| `stack` | Map of string values. `none` means the surface is absent. |
| `contracts` | Skills this profile can select. `id` is a skill name. `when` is a stack key. The contract is skipped when that value is missing or `none`. A contract with no `when` always applies. |

## Project

| Field | Meaning |
|-------|---------|
| `name` | Project name. |
| `profile` | Profile id in this jig clone. |
| `stack` | Overrides. A key must already exist on the profile. |
| `skip` | Contract ids to skip even when the stack would include them. |

`new-project` writes `jig.project.yaml` from its asset and sets `api`, `web`, or `database` to `none` when that surface was not asked for.
