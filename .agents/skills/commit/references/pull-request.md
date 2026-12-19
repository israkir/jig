# Pull request

Drafting the message is separate from creating the branch, committing, and opening the pull request. "Draft" or "write" means the file below and nothing on the host. "Open" or "create" means the message and then the pull request.

## Inputs

1. The base: the branch the user names, else the remote's default branch. Prefer the remote copy, because the local one may be old.

```bash
git log origin/<base>..HEAD --oneline
git diff origin/<base>...HEAD --stat
```

Read the whole diff, and describe the final state of the branch, not its steps. If it holds unrelated changes, say so: one change per pull request is easier to review.

2. The project's template, in `.github/`, `docs/`, or the root. Mirror its sections. With none, use `assets/pull_request_template.md`, so the body is still complete: Description, Type of Change, Related Issues, Changes Made, Testing, Code Quality, Documentation, Architecture Compliance, Screenshots/Examples, Deployment Notes, Checklist, Additional Notes, Reviewer Notes.

3. The project's real command names, from its Makefile, package scripts, or `AGENTS.md`. Do not invent a target.

## The draft file

Create or overwrite `PULL_REQUEST.md` in the repository root, beside `README.md`. If that file is tracked or holds something other than a draft, ask for another name.

- **First line:** `# <Title>`, imperative, such as `Add order export`, 72 characters at most, no final period.
- **Blank line, then the full body** as Markdown, with everything that belongs in the description. Keep the template's sections. Write "Not applicable" under one that does not apply.
- **Checkboxes:** `[x]` only for what is true and was checked, `[ ]` for the rest.
- **Testing and Code Quality:** the commands that ran here, what they printed, and what was not checked.
- **Breaking changes, migrations, new settings, and release order:** named, with the risk.
- **Issues:** linked only when the number is known.
- No code fence around the whole file. It has to read as normal Markdown when pasted.

It is a draft: do not stage it. Suggest adding it to `.gitignore` when the project does not ignore it.

Reply in one short paragraph: the path, the title, and that the body is in the file below the title. Mention the branch or commit step if it is still missing.

## Opening it

1. On the default branch, create a branch first with `branch.md`, and say so.
2. Commit what belongs, if the user asked for that. Otherwise say what stays uncommitted.
3. If a pull request is already open for the branch, update that one.
4. Push the branch, and open the pull request with the host's tool. On GitHub: `gh pr create --base <base> --title "<title>" --body-file <file>`, with the title line left out of the file.
5. With no tool or no sign-in, push, write the draft, and give the link where the user can open it.

Open it as a draft pull request when checks fail or work remains. Do not merge, request reviewers, or turn on auto-merge unless asked. Do not run destructive git commands. Give the link.
