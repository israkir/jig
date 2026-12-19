# Create a branch

## Choose the name

- Short, lowercase, and hyphenated: `prefix/summary`. It reflects the work. `fix` or `update` alone does not.
- Prefix: `feat/`, `fix/`, `chore/`, `docs/`, `refactor/`, `test/`, or `ci/`, unless the project uses others.
- Include the issue number when the user gave one, such as `feat/42-order-export`.

Propose one name.

## Steps

1. Run `git status -sb`. If there are uncommitted changes, say so and ask whether to stash, commit first, or carry them along. They stay in the working tree on the new branch, but switching to another base can conflict.
2. Find the base: the branch the user names, else the remote's default branch, from `git symbolic-ref refs/remotes/origin/HEAD` or `git remote show origin`. Ask once if neither says. Use the remote the repository has when it is not `origin`, and say so.
3. Show the name and the commands, and wait, unless the user asked to create the branch now. Then run:

```bash
git fetch origin
git switch <base>
git pull --ff-only
git switch -c <new-branch>
```

Skip the pull, with a note, when the base tracks nothing. If it fails because the histories diverged, stop and explain. Do not merge or rebase unasked.

4. Report the branch name and the base its pull request will target.

## Commits on the wrong branch

Do not rewrite history by default. Offer `git switch -c <new-branch>` from the current commit, which keeps them. Use cherry-pick or reset only when the user chooses it.

Do not delete branches.
