# Agent setup standard

What an agent loads every session should be short, true, and impossible to find by reading the code. Everything else is loaded when needed, or enforced by a tool.

| Id | Severity | Rule |
|----|----------|------|
| AGT1 | mandatory | `AGENTS.md` at the root is the one shared instruction file: what the project is, commands, the verify command, boundaries, and exceptions. Under 150 lines. Rules for one area live in an `AGENTS.md` in that directory. |
| AGT2 | mandatory | Every line is true today and earns its place. A wrong command, a dead link, a rule a linter already enforces, and a description of the file tree are removed. |
| AGT3 | mandatory | `CLAUDE.md` imports `@AGENTS.md`. It may add notes that apply only to Claude Code, such as hooks or launch settings. No rule is copied into `.cursor/rules`, `GEMINI.md`, or another provider file. |
| AGT4 | mandatory | One command verifies the project, exits non-zero on failure, says what failed, and asks nothing. CI runs the same command. A full run that is slow has a fast subset for use while working. |
| AGT5 | mandatory | What must never happen is enforced by a hook, a permission rule, or CI, not only asked for: protected files, secrets, applied migrations. A rule agents keep breaking moves here. |
| AGT6 | mandatory | Commit, push, deploy, and delete happen only when the user asks. No secret is in the tree or in an agent's reach. |
| AGT7 | recommended | Project skills live in `.agents/skills/<name>/SKILL.md`, and `.claude/skills` points there. Each holds a procedure this project repeats, with a description that says what it does and when to use it. |
| AGT8 | recommended | Names are distinct. Two skills that answer the same request, and a project skill with the same name as a personal one (Claude Code loads the personal one), are findings. |
| AGT9 | recommended | A skill with side effects is run only when named: `disable-model-invocation: true`, and `allow_implicit_invocation: false` in `agents/openai.yaml` for Codex. |
| AGT10 | recommended | The app can be started and checked by an agent: a documented dev command, seed or sample data, and a test account that is not a person's. |
| AGT11 | recommended | A correction the user has made twice becomes one line here, a skill, or a hook. A decision goes in `docs/decisions.md`. An exception has a reason and a review date. |

## Evidence

AGT1: the line count. AGT2: each command run, each link followed. AGT3: the provider files. AGT4: the command, its exit code, and the CI step. AGT5: the hook or rule for each "never". AGT6: the ignore rules and permissions. AGT7 to AGT9: the skill list, names compared with the user's own skills. AGT10: the app started from the documented steps. AGT11: the last few corrections found in the history or given by the user.
