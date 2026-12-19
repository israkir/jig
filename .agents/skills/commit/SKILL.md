---
name: commit
description: "Commits work, creates a branch, squashes commits, or drafts or opens a pull request, in the project's own git style. Use only when the user asks to commit, push, branch, squash, or write or open a PR."
license: GPL-2.0
metadata:
  version: "3.0.0"
  category: build
---

# Commit, branch, squash, pull request

Do the step that was asked for and no more. A request to commit does not cover a push, and a push does not cover a pull request. If the user asked for none of these, stop here.

## Learn the project's style

Work from the repository root. The project's written rules win (`AGENTS.md`, its contributing guide, `.gitmessage`, the pull request template), then the style of `git log -10`, then the templates here. Take the names of checks from what exists, such as a Makefile, package scripts, hooks, or CI. Never name a command you have not seen there.

## Pick the task

| Asked for | Follow |
|-----------|--------|
| Commit, or a commit message | `references/commit-message.md` |
| Squash commits | `references/squash.md` |
| Draft a pull request message, or open a pull request | `references/pull-request.md` |
| Create a branch | `references/branch.md` |
| Push | The branch's own remote, and nothing else |

**Ask for it, or show it first?** "Commit this" is the approval: do it. "Prepare", "draft", or "suggest" means show the result and wait. A squash, and a new branch name, are shown first unless the user said to run it now.

## Always

- Describe only what the diff shows.
- Leave out secrets, scratch files, and changes you did not make, and say which you left.
- Add a trailer, such as `Co-authored-by` or `Signed-off-by`, only when the project or the user asks for it.
- If a hook fails, fix the cause and try again. Skip hooks only when the user says so.
- Rewriting commits that were pushed needs its own yes. Then use `git push --force-with-lease`, never `--force`, and never on a shared branch.
- Do not change the git configuration unasked.

Report the commit id and subject, the branch, and the link if there is one. Say what is still uncommitted or unpushed.
