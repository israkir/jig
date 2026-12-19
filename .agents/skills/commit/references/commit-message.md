# Commit

## Approval first

When the user asks to prepare, draft, or review a commit, show a proposal and do not run `git add` or `git commit`. Edits needed to prepare the content are fine, so the user can see the diff. Stage and commit after a clear yes, such as "commit it" or "looks good, go ahead".

When the message already says to commit now, that is the approval: go on and commit.

## Before committing, and for the proposal

1. Read `git status -sb`, `git diff`, `git diff --cached`, and `git log -10 --oneline`. Summarize what will be included.
2. List the `git add` paths. When the change set is large or mixed, split it into separate commits, or suggest `git add -p`.
3. Warn about secrets, such as `.env`, credentials, and keys, and leave them out.
4. If the project keeps a changelog and its rules or hooks expect an entry, add it.

## Quality checks

Find the checks that exist here: `make help`, package scripts, `.pre-commit-config.yaml` or other hooks, and CI. Name only those. Run the project's verify command, unless it already passed on this exact tree or a commit hook runs it. While working, a faster check of the affected tests is enough. If a check fails, show it and ask.

Hooks may run the same checks again on `git commit`. Skipping one, such as with `SKIP=<hook-id>` in pre-commit, is for a user who understands the trade-off.

## Message

Propose a detailed message with a subject and a body, based on the actual diff. Do not invent changes. Use the style of the project's history. With no house style, use [Conventional Commits](https://www.conventionalcommits.org/) as in `assets/gitmessage`. When the user wants that template in their editor, copy it to `.gitmessage` and run `git config commit.template .gitmessage`.

**Subject (first line)**

- `type(scope): imperative summary`, 72 characters at most, lowercase after the colon, no final period.
- Types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `style`, `perf`, `build`, `ci`.
- Scope: an area of this project, such as `api`, `frontend`, `auth`, `docs`, or `repo`. Leave it out when it is noise.

**Body (after a blank line)**

Three to eight short lines, more for a large change, wrapped near 72 characters. Leave it out only for a trivial change. Include what is relevant:

- **What** changed, by area, such as the directories, the tests, or a manifest.
- **Why**: the problem, goal, or trade-off.
- **How to validate**: the commands or manual steps that apply.
- **Risks and follow-ups**, if any.
- Closing keywords, such as `Fixes #123`, when an issue exists.
- For a breaking change, `!` before the colon and a paragraph that starts with `BREAKING CHANGE:` and says what users must do.

**No trailers**

Do not use `git commit --trailer`, and do not end the message with lines such as `Made-with:`, `Co-authored-by:`, or `Signed-off-by:`. Tools may offer them: leave them out. The exception is a project or a user that asks for one, such as a project that requires sign-off. `Fixes #123` is not a trailer in this sense.

## After approval

Stage by name, then commit with `-m` or `-F` and no other flag.

Subject and one paragraph:

```bash
git commit -m "<subject>" -m "<body>"
```

Several lines, on stdin, so quotes and line breaks survive:

```bash
git commit -F - <<'EOF'
type(scope): short subject under 72 chars

First paragraph explaining what and why.

- Bullet if listing files or steps helps.
EOF
```

In a shell without heredocs, write the message to a temporary file outside the repository and use `git commit -F <file>`.

If a hook fails, read its output, fix the cause, and commit again as a new commit. Do not amend an earlier one. `git commit --no-verify` skips the hooks and is only for a user who asks for that.

## Output

**Proposal:** the status summary, the full subject and body, and `git add` and `git commit` commands ready to copy. End with a short line that offers to run them.

**After a commit:** the full message from `git log -1 --format=medium`, and that a pull request message can be drafted next.
