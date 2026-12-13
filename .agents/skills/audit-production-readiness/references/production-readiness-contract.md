# Production readiness standard

This file is the standard for deciding whether a service is ready to run for people other than the author. A project cites it from `AGENTS.md`. Logs, the error envelope, health, and request ids stay in `../../audit-observability/references/observability-contract.md`.

A critical finding means `NOT READY`.

| Id | Severity | Rule |
|----|----------|------|
| R1 | mandatory | The report says `READY` or `NOT READY`. `NOT READY` is required when any critical finding is open. |
| R2 | recommended | Availability or latency has a named objective and a budget. A missing objective is a high finding for a service that already takes production traffic, and a medium finding otherwise. |
| R3 | recommended | The last deploy names how to roll it back, and whether that rollback has been tried. An untested rollback is a high finding. |
| R4 | conditional | When `database` is not `none`, a restore has been run on a copy and the steps are written. No such procedure is a critical finding. |
| R5 | recommended | An incident note names who is told, where the logs are, and how to stop traffic. A missing note is a high finding. |
| R6 | advisory | The main driver of infrastructure cost is named. The audit does not require a saving. |

## Evidence

R1: the ready line. R2: the objective, or the finding that it is missing. R3: the rollback steps and whether they were tried. R4: the restore record, when `database` is not `none`. R5: the incident note. R6: the named cost driver, or its absence as advice.
