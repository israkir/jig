# Production readiness standard

Can this service be shipped, watched, undone, and recovered? The verdict is `READY` or `NOT READY`. A finding a rule below calls critical means `NOT READY` while it is open. Scale the rest to the service: one person's tool does not need an on-call rota, and says so.

Logs, health checks, and alerts follow `../../audit-observability/references/observability-contract.md`. Secrets follow `../../audit-security/references/secrets-contract.md`.

| Id | Severity | Rule |
|----|----------|------|
| OPS1 | mandatory | **Release.** The running version is known: the artifact is immutable, traceable to a commit, and shipped by one written command or button. An unknown running version is a critical finding. |
| OPS2 | mandatory | **Rollback.** Going back restores the previous artifact with no new code, the steps have been run at least once, and a database change still works with the previous version. An untried rollback is high. A migration that blocks it is critical. |
| OPS3 | mandatory | **Order.** When services depend on each other, the release order, its reason, the versions that work together, and the oldest version each service can safely return to are written down. |
| OPS4 | conditional | **Backup.** When the service stores data that cannot be rebuilt, backups run on a schedule, leave the machine, and name their coverage and retention. No off-site copy is critical. |
| OPS5 | conditional | **Restore.** A restore has been run on a copy, with the date, the duration, and the steps written. Never restored is critical when OPS4 applies. |
| OPS6 | mandatory | **Detection.** A failure tells a person before a user does: the service being down, a job that stopped running, a failed backup, a disk or memory limit. An alert nobody receives is critical. |
| OPS7 | mandatory | **Response.** A short runbook names where the logs are, how to stop or shed traffic, who decides, and where the write-up goes. |
| OPS8 | recommended | **Objectives.** Availability and latency have a target, a percentile, a window, and an action when it is missed. The audit asks for the number and does not choose it. |
| OPS9 | mandatory | **Limits.** Memory, connections, disk growth, and the restart policy are set from measured use, with headroom on the host. A process that restarts in a loop is critical. |
| OPS10 | recommended | **Cost.** The main driver and the unit it scales with are named, and a recurring cost nobody can explain is a finding. |

## Evidence

OPS1: the running image or commit and the ship command. OPS2: the last rollback and the latest migration read against the previous version. OPS3: the written order, and the lowest safe version checked against the latest migration. OPS4: the schedule, the destination, and the newest backup's time and size. OPS5: the restore record. OPS6: the alert rule and the last time it reached someone. OPS7: the runbook. OPS8: the targets, or the question. OPS9: the limits against observed use, and the restart count. OPS10: the bill or the resource list.
