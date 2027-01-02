---
name: release-project
description: "Puts finished work live, or takes it back: picks versions and order, releases, checks. Use only when the user asks to release, deploy, go live, or roll back. To judge readiness, use audit-production-readiness."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: build
---

# Release a project

The result is the agreed versions running in production, seen working, with a known way back.

Act only when the user asks for a release or a rollback. A request to build, commit, or push is not one, and neither is a yes to an earlier release. When they ask only for a plan or a dry run, stop after "Agree once".

The project's release command does the deploying. This skill decides what goes, in which order, and whether it worked. For one service whose command already migrates, checks health, and restores the old version, each step below is a line or two.

## Prepare, read-only

Read `AGENTS.md`, the runbook, and the release command itself: what it runs, what it does when it fails, and whether it has a dry run. With no release command, stop and propose one. Do not improvise on the server.

1. **What is live.** Read the running version from the service, or the pin the deploy uses. Fetch first and read the remote branch, because a local copy may be a release behind. An old plan or note is a hint, not a fact. If neither can be read, say so and stop.
2. **What would go.** List the commits between live and the candidate for each service. Leave out a service whose difference changes nothing at run time, such as docs or local tooling, and say that it stays. Name work that is uncommitted, unpushed, or someone else's. When nothing is left to release, say so and stop.
3. **Is it built and green.** The artifact for that exact commit exists and its checks passed. A red check is explained, not skipped. Name each new setting or secret, and check that production has it without printing its value.
4. **The order, with the reason.** Compare the versions that will run side by side during the release, not only the final ones.
   - A new endpoint: the service that offers it first, then its callers.
   - A new field, value, or event that older readers refuse: the readers first, then the writer.
   - A removal: the callers stop using it first.
   - When two needs point in opposite directions, no order is safe. Split the change into two releases.
   - A command that releases everything has a fixed order. Use it only when that order fits this change.
5. **The way back, for each service.** Read each pending migration against the version that is live now, then choose one: *code only*, the old version runs on the new schema; *steps first*, a downgrade or another service must go back before it; or *forward only*, the old version would fail or data is gone. Check whether a backup will really be taken. A script that contains the step may have it switched off.

## Agree once

Show this and wait for one yes:

| Order | Service | From → to | What users get | Migration | Way back |
|-------|---------|-----------|----------------|-----------|----------|

Below it, give the reason for the order, any interruption, the backup state, what stays as it is, and any push or tag that has to come first. Put deleted or rewritten data, and every *forward only* row, in a sentence of its own.

The yes covers those versions and those steps. A new commit, another service, a one-off script, or a changed setting needs a new one. Skip the question only when the user has already approved these exact versions with these facts in view.

## Release

One agent releases. Others may gather facts, but only read.

1. Read what is live again just before you start. If it changed, someone else is releasing: stop and say so.
2. Release one service at a time, by its exact version, with the project's command. Wait for it to finish. A queued job is not a stuck one: look at when it started.
3. Before the next service, confirm that the running version is the one you sent, it is healthy, and its log has no new kind of error.
4. At the first failure, stop. Say what is live now, whether a migration ran, and whether users are affected. Repeat a step only when the cause was outside the change, such as a failed download. Otherwise propose the way back you agreed and ask, unless the command has already restored the old version. Look for the cause with the investigate-production skill.

After an interruption, start again at "Prepare". What is live says how far you got, so no plan file is needed.

## Prove it

A healthy container shows that it started. Also:

- Do one real thing each change was for, as its user would, with an account you were given. If it needs a sign-in you do not have, name the page and what to look for, and leave it to the user.
- Look at errors and load again after the work that starts late: a queue that replays, a cache that fills, the first scheduled job.
- For a job that runs hours later, give the time and the result to expect.

## Roll back

The same rules hold: read what is live, read the way back, show it, and wait for a yes. Going back to a version is safe only if it works with the schema and with the other services that are live now. If it does not, say what going forward takes instead. Afterwards, prove that the symptom is gone.

## Report

Start with what is live, with versions and the time in UTC. Then what stayed and why, what you saw working, what nobody has checked yet, the oldest version each service can safely return to, and what is left for the user. When a fact will hold for the next release too, such as a fixed order or a version not to go below, offer to add it to the project's runbook.
