# Cleanup standard

Residue is anything the project carries that no longer does a job: nothing uses it, something replaced it, or it describes what is gone.

## Where to look

| Place | Residue | Judge by |
|-------|---------|----------|
| Code | Unreachable code, code commented out, the old path after a migration, shims nobody calls, a flag that has one value everywhere | REF8 in `../../refactor/references/refactor-contract.md` |
| Packages, images, CI actions | Unused, or two for one job | DEP6 and DEP8 in `../../audit-dependencies/references/dependency-contract.md` |
| Tests | Tests, fixtures, and snapshots of what is gone, and duplicates | `../../audit-tests/references/testing-contract.md` |
| Files | Assets, scripts, templates, and examples nothing refers to, backup copies, empty folders, build output that was committed | CLN2 |
| Config | Environment variables, settings, CI jobs, tasks, and ignore rules for what is gone | CLN2 |
| Docs | Wrong commands, paths, names, and versions, dead links, finished plans, two pages on one subject | CLN8 |
| Database | Unused tables and columns | List them only. A drop needs a migration and its own approval: use the audit-database skill. |
| Git | Merged branches, remote-tracking branches whose remote is gone, old worktrees, stashes | CLN9 to CLN12 |
| Outside git | Untracked and ignored files, caches, local build output | CLN5 |

## Rules

| Id | Severity | Rule |
|----|----------|------|
| CLN1 | mandatory | Record `git status` and the verify result before the first change. A file with uncommitted changes the agent did not make is left alone and listed. |
| CLN2 | mandatory | An item is unused only with proof: a search for its name, its path, and its file name without the extension finds no use in source, tests, config, scripts, CI, deploy files, docs, or generated files, and nothing loads it by pattern, folder, convention, or a name built at run time. A mention only in its own file, or in other items being removed, is not a use. |
| CLN3 | mandatory | An item is unsure when something outside the repository could use it: a public API or export, a published package, a script a person or a scheduler runs, a variable set on a server, a file another repository reads, a flag controlled elsewhere. So is one whose searches disagree. Licences, legal text, applied migrations, changelogs, and decision records are kept: they are history and not residue. |
| CLN4 | mandatory | An unsure item is removed only after the user says yes to that item or its group. No answer means it stays. A request to clean up is a yes for unused files that git tracks and for nothing else. |
| CLN5 | mandatory | What git cannot restore needs a yes that names it, even when it is proven unused: untracked and ignored files, stashes, local databases, volumes. List with `git clean -nd` and `git clean -ndX`. Remove by path and not with `git clean -f`. An environment file, a key, or a data file is never suggested for removal as residue. |
| CLN6 | mandatory | Remove one kind at a time and run the verify command after each. A group that turns it red is restored, and the item that caused it becomes in use. A test is removed only when what it tests is gone or another test guards the same break, never to get green. |
| CLN7 | mandatory | A removal is complete: its imports, config, docs, links, CI steps, and ignore rules go in the same change. Nothing is renamed to `old`, commented out, or moved to an archive folder in its place. The change holds no fix, feature, or restructuring. |
| CLN8 | mandatory | Docs follow the code. Run each documented command that is safe to run, and check each path, name, and link. Correct what is wrong, and remove a passage only when its subject is gone. Where the doc may be right and the code wrong, ask. Of two pages on one subject, keep the one others link to and move over what only the other says. A finished plan is unsure. |
| CLN9 | mandatory | A branch is merged only with proof against the up-to-date default branch, from one of the checks below. The current branch, the default branch, release branches, protected branches, a branch with an open pull request, and one checked out in a worktree are kept. A branch with commits that are not merged is kept and listed with their number and the date of the last. |
| CLN10 | mandatory | Before a branch is deleted, the user has seen its name and proof and said yes, and its commit id is written down. Use `git branch -d`. Use `-D` only when a squash or rebase merge is proven, because `-d` refuses those. Restore with `git branch <name> <commit id>`. |
| CLN11 | mandatory | Deleting a branch on the remote affects other people and needs its own yes, by name. Remote-tracking branches are pruned only after `git remote prune <remote> --dry-run` is shown, because one can be the last copy of someone's commits. |
| CLN12 | mandatory | A worktree is removed only after a yes, when it is not locked, nobody is working in it, its commits are merged, and it holds no uncommitted file. Look at its ignored files first with `git status --ignored`: `git worktree remove` deletes them without a word. Never use `--force`. A stash is shown with its content and dropped one at a time. |

## Is a branch merged?

Run `git fetch <remote>` first, without `--prune`. `<base>` is the remote's default branch, such as `origin/main`. Any one of these is proof:

1. `git merge-base --is-ancestor <branch> <base>` succeeds. A branch with no commits of its own passes too and may be work about to start, so say when it was made.
2. Rebase merge: `git cherry <base> <branch>` prints only lines that start with `-`.
3. Squash merge: this prints one line that starts with `-`. It adds one loose object and changes no branch.

```bash
git cherry <base> "$(git commit-tree "<branch>^{tree}" -p "$(git merge-base <base> <branch>)" -m squash)"
```

4. The git host says the pull request was merged into the default branch, and its last commit is the branch's commit now. Commits added after the merge make this fail.

A remote branch that is gone proves nothing, because a closed pull request can delete it too. When no check passes, the branch is not merged.

## Evidence

CLN1: the status and the first verify run. CLN2: the searches and their results. CLN3: who outside could use it. CLN4: the list and the answer. CLN5: the dry-run output and the answer. CLN6: the verify result after each group. CLN7: a last search for the removed names. CLN8: the commands run and the links checked. CLN9: the check that passed for each branch. CLN10: the commit ids. CLN11: the dry run and the answer. CLN12: the worktree's status with ignored files.
