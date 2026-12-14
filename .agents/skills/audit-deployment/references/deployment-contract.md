# Deployment standard

This file is the standard for shipping a release and undoing it. A project cites it from `AGENTS.md`.

| Id | Severity | Rule |
|----|----------|------|
| J1 | recommended | The last release names the artifact and the command that shipped it. A missing name is a medium finding. |
| J2 | recommended | Rollback steps are written and say whether they have been tried. An untested rollback is a high finding. |
| J3 | recommended | Rollback restores the previous artifact. A rollback that needs a new code change is a high finding. |
| J4 | advisory | The release names who may ship it and who may roll it back. |

## Evidence

J1: the artifact and the ship command. J2: the rollback steps and whether they were tried. J3: the previous artifact the rollback restores. J4: who may ship and who may roll back, or its absence as advice.
