# Evidence record

A workflow writes one YAML file for the work it did. `./bin/jig evidence <file>` accepts the file or names what is wrong. The record is the check that the agent followed the gates. It does not call a model.

| Field | Meaning |
|-------|---------|
| `skill` | Skill that did the work. It must exist in this pack. |
| `mode` | The `mode` in that skill's `jig.yaml`. |
| `rules` | Rule ids the agent considered, such as `D1`. |
| `files` | Paths the agent read or changed. |
| `commands` | Commands the agent ran, including the ones that failed. |
| `approval` | `pending`, `approved`, or `rejected`. |

`pending` means a person has not answered a gate yet. An audit that edited files while `approval` is `pending` is not finished work.
