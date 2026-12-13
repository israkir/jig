# AI evaluation standard

This file is the standard for checking that a model change did not silently change behaviour. A project cites it from `AGENTS.md`. The project chooses the baseline. This standard does not supply a number.

| Id | Severity | Rule |
|----|----------|------|
| E1 | mandatory | A golden set of inputs and expected properties exists at a path the project names. A model feature with no set is a finding. |
| E2 | mandatory | A change to the model pin, the prompt, or the retrieval is checked against that set before it is called done. The command is named. |
| E3 | recommended | The project records the baseline it considers good enough. A missing baseline is a finding that asks the project to choose the number. The audit does not invent one. |

## Evidence

E1: the set path and one example. E2: the command and the last result. E3: the recorded baseline, or the question asking the project to set it.
