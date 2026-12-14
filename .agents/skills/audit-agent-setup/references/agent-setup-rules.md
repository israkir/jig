# Agent setup standard

One source of truth per fact. Short files. A command the agent can run to know whether it is done. V1 applies when the profile stack `build` is `make`. V2 applies when `ci` is `github-actions`.

| Id | Severity | Rule |
|----|----------|------|
| A1 | recommended | `AGENTS.md` exists at the root and is the canonical instruction file. Aim for under 150 lines. |
| A2 | recommended | `AGENTS.md` has Commands, Verify, Conventions, and Exceptions sections. Exceptions says `None.` when empty. |
| A3 | recommended | `CLAUDE.md` contains only `@AGENTS.md`. |
| A4 | recommended | No second copy of the rules in `.cursor/rules`, `GEMINI.md`, `.codex`, or another tool-specific file. |
| A5 | recommended | Skills live in `.agents/skills/<id>/SKILL.md`. `.claude/skills` is one symlink to that directory. |
| A6 | recommended | Every skill description says what it does and when to use it, in the third person. `SKILL.md` stays under 500 lines. Detail goes in `references/` or `assets/`. |
| A7 | recommended | A skill with side effects (commit, push, deploy, delete) is explicit-invoke only: `disable-model-invocation: true` and `agents/openai.yaml` with `allow_implicit_invocation: false`. |
| V1 | conditional | One command verifies the whole project (`make check`). `AGENTS.md` tells the agent to run it after every change and before it reports done. |
| V2 | conditional | `.github/workflows/check.yml` runs the verify command and adds no other lint or test. The agent and CI cannot disagree. |
| V3 | recommended | The command exits non-zero on failure and prints what failed. No interactive prompts. |
| G1 | mandatory | Commit, push, PR, deploy, and delete happen only when the user asks. |
| G2 | mandatory | No secrets in the tree. `.env` is ignored and `.env.example` is committed. |
| A8 | recommended | Every exception and deferral has one line in the form `<what>: <reason>, review <date>`, under `## Exceptions` or in the section of the standard it departs from. A workaround line starts with `WORKAROUND` and names the root cause left in place and the real fix. A dated decision or a rejected idea goes in `docs/decisions.md`, not in `AGENTS.md`. |
| A9 | recommended | `AGENTS.md` has a Skills section that maps each situation the project meets to one skill: a feature, a design choice before a large change, a failure (including a failing test), a restructure, a test change, a vendor call, a package change, a review before merge, and an audit. Each concrete name is a directory in `.agents/skills`. The audit row may name the `audit-*` skill for that subject. The section names skills and does not copy their rules. |
| P1 | recommended | Multi-file work starts with a short plan the user can approve. Independent tasks may run in parallel. |
| P2 | recommended | Permission allowlists and format-on-save hooks are a per-tool setting. `AGENTS.md` names them. The shared tree holds no tool-specific copy. |

## Evidence

A1 and A2: line count and headings. A3 and A4: file contents and the tree listing. A5 and A7: `jig doctor` and frontmatter. A6: the description and the line count of each `SKILL.md`. A9: the Skills section and a listing of `.agents/skills`. A8: each exception line has a reason and a review date, and each `WORKAROUND` line names its real fix. V1 to V3: run the command and read the exit code. V2: `.github/workflows/check.yml` contains that command and no further lint or test step. G1: the line that commit, push, PR, deploy, and delete happen only when asked. G2: `.gitignore` ignores `.env` and `.env.example` is committed. P1: the plan before a multi-file change. P2: the per-tool settings named in `AGENTS.md`.
