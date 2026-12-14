# Backup and restore standard

This file is the standard for backup integrity and restore. A project cites it from `AGENTS.md`. Schema design stays in `../../audit-database/references/database-contract.md`. Do not copy that contract. A rule applies only when its condition matches. Otherwise it is skipped.

| Id | Severity | Rule |
|----|----------|------|
| B1 | conditional | When `database` is not `none`, a restore has been run on a copy and the steps are written. No such procedure is a critical finding. |
| B2 | recommended | Each backup names what it covers, how often it runs, and how long copies are kept. A backup that names none of these is a high finding. |
| B3 | recommended | The last successful restore names when it ran and how long it took. A restore with no time is a high finding when B1 applies, and a medium finding otherwise. |
| B4 | advisory | The audit names who can run a restore. It does not require a calendar of drills. |

## Evidence

B1: the restore record on a copy, when `database` is not `none`. B2: coverage, frequency, and retention. B3: when the last restore ran and how long it took. B4: who can run a restore, or its absence as advice. A skipped rule names the stack value that skipped it.
