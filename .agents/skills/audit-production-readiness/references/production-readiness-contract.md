# Production readiness standard

This file is the standard for the ready or not-ready verdict. A project cites it from `AGENTS.md`.

Availability, latency, and error budgets stay in `../../audit-slo/references/slo-contract.md`. Deployment and rollback stay in `../../audit-deployment/references/deployment-contract.md`. Incident response stays in `../../audit-incident-readiness/references/incident-readiness-contract.md`. Backup and restore stay in `../../audit-backup-recovery/references/backup-recovery-contract.md`. Infrastructure cost stays in `../../audit-cost-efficiency/references/cost-efficiency-contract.md`. Logs, the error envelope, health, and request ids stay in `../../audit-observability/references/observability-contract.md`.

Do not copy those contracts. A critical finding in one of the five operational contracts means `NOT READY`.

| Id | Severity | Rule |
|----|----------|------|
| R1 | mandatory | The report says `READY` or `NOT READY`. `NOT READY` is required when any critical finding is open, including a critical finding from one of the five operational contracts. |
| R2 | recommended | The report lists each of those five contracts and its open findings. A cited operational contract that was not read is a finding. |

## Evidence

R1: the ready line. R2: the five operational contracts and their open findings.
