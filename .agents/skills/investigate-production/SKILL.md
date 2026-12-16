---
name: investigate-production
description: "Investigates a live problem or alert on a server, read-only, from symptom to cause, and proposes a fix. Use when the user pastes an alert, or asks why production is down, slow, stale, restarting, or out of memory, or to check a release on the server."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: check
---

# Investigate production

Find the cause without making it worse. Everything is read-only until the user approves a specific change.

## Safety

- Use the access the user gave, on the host they named. Read the project's runbook first.
- Safe: status, logs, metrics, process and container inspection, and `SELECT` with a short statement timeout. Not safe without approval: restart, deploy, config edits, deletes, `VACUUM FULL`, clearing a cache or queue, and any command whose effect you are unsure of.
- Never print a secret, a connection URL, or personal data. Do not dump an environment or a full config.
- A heavy query or profiler can be the outage. Bound the time range, rows, and duration.

## Find the cause

1. **Is it hurting users now?** If so, say that first, with the quickest safe way to stop the harm, and ask.
2. **Fix the time.** When did it start, in UTC, and what changed just before: a release, a migration, a job, traffic, a certificate, the host?
3. **Look wide, then narrow.** Host (memory, swap, disk, load), then containers (restarts, exit codes, limits), then the application's errors, then its dependencies. Gather related facts in one command.
4. **Follow the evidence** to a line of code, a setting, or a datum. Exit code 137, a full disk, or a timeout is a symptom: find what used the memory, filled the disk, or was slow. Compare with the code of the version that is running, not the local tree.
5. **Try to disprove it.** Say what else you would see if you were right, and check.

An alert may be the problem. If it fires with nothing to do, work out what condition would matter and propose that rule.

## Report and wait

Give what users see, the cause with its evidence, and your confidence. Then list the changes in this order: stop the harm, fix the cause, detect it earlier. Give each its exact command or diff, the host, its effect, and how to undo it.

After approval, make only those changes, one at a time, and watch the symptom after each. Put a lasting change in the repository that owns the config, not only on the server. Fix code with the fix-bug skill. Then confirm over a fair period that the symptom is gone, and say when to look again.
