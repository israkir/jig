# Squash commits

Replace the last N commits with one commit and one coherent message that reflects the combined diff, not a stack of old subjects.

Take N from the user, such as "squash the last 3". It is a whole number, 2 or more. "Squash this branch" means every commit since it left its base: `git rev-list --count <base>..HEAD`. If N is missing or invalid, ask once.

## Check before rewriting

1. **Clean tree.** Run `git status -sb`. With uncommitted changes, stop and ask: stash, commit first, or abort. Do not squash with a dirty tree unless the user chooses to stash and restore.
2. **Enough commits.** N must be less than `git rev-list --count HEAD`, because `HEAD~N` has to exist. Otherwise explain and stop.
3. **No merges.** If `git log --oneline --merges HEAD~N..HEAD` prints anything, warn that a soft reset may not match the intent. Offer to abort or to do a manual interactive rebase. Do not guess at a complex history.
4. **Already pushed.** With an upstream, `git rev-list --count @{upstream}..HEAD` is the number of commits that are not pushed. If it is less than N, the squash rewrites published history. Say clearly that the remote will then need `git push --force-with-lease`, and only run that when the user asks for it.

## Merge the messages

1. Collect the evidence:
   - `git log --reverse --format=%s HEAD~N..HEAD`: the subjects in order.
   - `git log --reverse --format=%b HEAD~N..HEAD`: the bodies, for themes. Ignore noise.
   - `git diff --stat HEAD~N..HEAD` before the reset, or `git diff --cached --stat` after it: the areas touched.
2. Write one message, as `commit-message.md` describes. Do not join the old subjects:
   - One type and scope that best fit the combined change.
   - **Subject:** one imperative line for the whole change.
   - **Body:** 3 to 10 short lines, wrapped near 72 characters: the logical changes, without repeats, grouped by area, why when the history makes it clear, and how to validate. Leave out work that a later commit undid.
   - Keep issue references and breaking-change notes.
   - If the net change is trivial, say so briefly.
3. Prefer a subject or scope the user gave when it matches the diff.
4. Do not invent detail that the diff or the log does not support.

## Approval first

First show N, `git log --oneline HEAD~N..HEAD`, a short diff summary, the proposed subject and body, and the exact commands. Do not reset or commit until the user agrees, unless they clearly asked to run it, such as "squash the last 3 now".

## Run it

```bash
# Inspect what will be squashed, and note the old tip
git log --oneline HEAD~N..HEAD
git diff --stat HEAD~N..HEAD
git rev-parse HEAD

# Move the branch back N commits. The index and the files keep all changes
git reset --soft HEAD~N

# One commit with the merged message, no trailers
git commit -m "<subject>" -m "<body>"

# Must print nothing: the content is the same
git diff --stat <old tip> HEAD
```

Show `git log -1 --format=medium`. Give the old tip, and say that `git reset --soft <old tip>` brings the old commits back.

## Edge cases

- **N is 1:** not a squash. Explain and stop, or suggest `git commit --amend` if that is what they meant.
- **Detached HEAD, or a rebase or merge in progress:** stop. The user finishes that first.
- **Protected or shared branch:** warn strongly, and do not force-push by default.

Do not force-push or rewrite remote history unless the user asks. Do not delete branches or clean up beyond the squash. When a push is asked for afterwards, use `--force-with-lease` and never `--force`.
