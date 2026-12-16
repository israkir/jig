---
name: commit
description: "Commits work, creates branches, squashes commits, or drafts a pull request in the jig repository. Use when the user asks for one of those here."
license: GPL-2.0
disable-model-invocation: true
metadata:
  version: "2.0.0"
  category: repo
  internal: true
---

# Commit, branch, squash, pull request

For the jig repository only. Do what was asked and no more. A request to commit is the approval to commit. It is not approval to push, rewrite pushed history, or open a pull request.

Before a commit, run `./bin/jig check` and `python3 -m unittest discover tests`. Stage only the files that belong, by name, and never a secret. Split unrelated changes.

**Message.** `type(scope): what changes`, imperative, under 72 characters, with no final period. Types: feat, fix, docs, refactor, test, ci, chore. Scopes: skills, cli, docs. For anything not obvious, add a short body that says why. Pass it on stdin with `git commit -F -`. Add no trailers.

**Branch.** `feat/`, `fix/`, `docs/`, or `chore/` and two to four words, from an up-to-date `main`. Uncommitted work comes along. Say so.

**Squash.** Needs a clean tree and no merge in the range. Show the commits first. `git reset --soft HEAD~N`, then one message for the combined change. If they were pushed, say that it rewrites history and ask.

**Pull request.** Follow `.github/pull_request_template.md` and describe the final state, not the steps. Show the text. Open it only when asked.
