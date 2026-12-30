# Agent setup standard

What an agent loads every session should be short, true, and impossible to find by reading the code. Everything else is loaded when needed, or enforced by a tool.

| Id | Severity | Rule |
|----|----------|------|
| AGT1 | mandatory | `AGENTS.md` at the root is the one shared instruction file: what the project is, commands, the verify command, boundaries, and exceptions. Under 150 lines. Rules for one area live in an `AGENTS.md` in that directory. |
| AGT2 | mandatory | Every line is true today and earns its place. A wrong command, a dead link, a rule a linter already enforces, and a description of the file tree are removed. |
| AGT3 | mandatory | When `CLAUDE.md` exists, it imports `@AGENTS.md`, because Claude Code then reads only `CLAUDE.md`. With no `CLAUDE.md`, Claude Code 2.1.277 and newer reads `AGENTS.md` itself. It may add notes that apply only to Claude Code, such as hooks or launch settings. No rule is copied into `.cursor/rules`, `GEMINI.md`, or another provider file. |
| AGT4 | mandatory | One command verifies the project, exits non-zero on failure, says what failed, and asks nothing. CI runs the same command. A full run that is slow has a fast subset for use while working. |
| AGT5 | mandatory | What must never happen is enforced by a hook, a permission rule, or CI, not only asked for: protected files, secrets, applied migrations. A rule agents keep breaking moves here. |
| AGT6 | mandatory | Commit, push, deploy, and delete happen only when the user asks. No secret is in the tree or in an agent's reach. |
| AGT7 | recommended | Project skills live in `.agents/skills/<name>/SKILL.md`, and `.claude/skills` points there. Each holds a procedure this project repeats, with a description that says what it does and when to use it. |
| AGT8 | recommended | Names are distinct. Two skills that answer the same request, and a project skill with the same name as a personal one (Claude Code loads the personal one), are findings. |
| AGT9 | recommended | A skill with side effects is safe even when an agent loads it unasked: its text acts only on what the user asked for. `disable-model-invocation: true` (Claude Code, Cursor) and `allow_implicit_invocation: false` in `agents/openai.yaml` (Codex) are an extra guard. Antigravity has no such setting, so they are never the only one. |
| AGT10 | recommended | The app can be started, signed in to, and checked by an agent, as `local-development.md` describes, with seed or sample data where an empty app shows nothing. |
| AGT11 | recommended | A correction the user has made twice becomes one line here, a skill, or a hook. A missing decision log is not a finding, and none is created unasked. An exception has a reason and the issue that tracks it, not an expiry date. |
| AGT12 | recommended | `AGENTS.md` says how to work, not only what the project is: when to ask, how much to change, what counts as done, and what needs a yes. Agents differ most here when nothing is written. |
| AGT13 | recommended | A shared skill uses only what every agent supports: the frontmatter keys `name`, `description`, `license`, and `metadata`, plain Markdown, and paths relative to the skill. It names an action, such as "search the code", and not one product's tool. Its name alone says when to use it, because Codex lists names without descriptions. |

## What each agent reads

Checked against the vendors' documentation in December 2026. Look again before you rely on a row.

| | Claude Code | Codex, ChatGPT desktop | Cursor | Antigravity |
|-|-------------|------------------------|--------|-------------|
| Project instructions | `AGENTS.md` through AGT3 | `AGENTS.md` | `AGENTS.md`, nested too | `AGENTS.md`, in the workspace folder and above |
| Personal instructions | `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.md` | User Rules, in its settings | `~/.gemini/AGENTS.md` |
| Project skills | `.claude/skills` | `.agents/skills` | `.agents/skills` | `.agents/skills` |
| Personal skills | `~/.claude/skills` | `~/.agents/skills` | `~/.agents/skills` | `~/.agents/skills` (app and CLI), `~/.gemini/config/skills` (all, with the IDE) |
| Name a skill | `/name` | `$name`, or `@name` in ChatGPT | `/name` | `/name` |
| Same name twice | Personal hides project | Both are listed | Not documented | `~/.gemini/config` hides `~/.agents` |

## Evidence

AGT1: the line count. AGT2: each command run, each link followed. AGT3: the provider files. AGT4: the command, its exit code, and the CI step. AGT5: the hook or rule for each "never". AGT6: the ignore rules and permissions. AGT7 to AGT9: the skill list, names compared with the user's own skills. AGT10: the evidence for the rules in `local-development.md`. AGT11: the last few corrections found in the history or given by the user. AGT12: the lines that say it. AGT13: the frontmatter keys and any tool named in the skill.
