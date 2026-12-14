# Project profile

A profile names the stack and the skills that apply to it. Files live in `profiles/<id>.yaml`. This repository ships `default` and `ai-engineering`. A project points at one profile from `jig.project.yaml` in its root and overrides only the stack values that differ. Other exceptions stay in that project's `AGENTS.md` under `## Exceptions`.

`./bin/jig check` validates every profile in this repository. `./bin/jig context <dir>` reads a project's `jig.project.yaml` and prints the contracts that apply and the ones that are skipped.

## Profile

| Field | Meaning |
|-------|---------|
| `id` | Matches the file name. |
| `summary` | One sentence. |
| `stack` | Map of string values. `none` means the surface is absent. `messaging`, `writers`, and `calls` gate distributed-systems rules. `model` and `retrieval`, on `ai-engineering`, gate the AI contracts. |
| `contracts` | Skills this profile can select. `id` is a skill name. `when` is a stack key. The contract is skipped when that value is missing or `none`. A contract with no `when` always applies. |

## Project

| Field | Meaning |
|-------|---------|
| `name` | Project name. |
| `profile` | Profile id in this jig clone. |
| `stack` | Overrides. A key must already exist on the profile. |
| `skip` | Contract ids to skip even when the stack would include them. |
| `constraints` | Optional map of strings. `security: high` marks the project high-risk for delivery. |

`new-project` writes `jig.project.yaml` from its asset and sets `api`, `web`, or `database` to `none` when that surface was not asked for.

## Rule severity

Every numbered rule has one severity. `jig check` rejects a rule that lacks it.

| Severity | Meaning |
|----------|---------|
| `mandatory` | The rule applies whenever its contract applies. |
| `recommended` | Preferred default. An exception names the reason and a review date. |
| `conditional` | The rule applies only when the named profile stack value is set and is not `none`. |
| `advisory` | Guidance. It is not a finding by itself. |

A heading rule puts `Severity:` on the next line. A table rule puts the word in the Severity column. Stack defaults such as PostgreSQL, the source tree, and Make are conditional or recommended. A safety rule such as reproducing a failure before editing stays mandatory.
