<div align="center">

<h1>&#128221; jig</h1>

<p>
  <strong>Conventions and standards for agentic development</strong>
</p>

<p>
  <a href="https://github.com/israkir/jig/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-GPL--2.0-22c55e?style=flat-square" alt="License: GPL-2.0"/>
  </a>
  <img src="https://img.shields.io/badge/Cursor-Ready-7c3aed?style=flat-square&logo=cursor&logoColor=white" alt="Cursor Ready"/>
  <img src="https://img.shields.io/badge/Claude_Code-Compatible-7c3aed?style=flat-square&logo=anthropic&logoColor=white" alt="Claude Code Compatible"/>
  <img src="https://img.shields.io/badge/ChatGPT-Codex-10a37f?style=flat-square" alt="ChatGPT Codex"/>
  <img src="https://img.shields.io/badge/Antigravity-Ready-1a73e8?style=flat-square" alt="Antigravity Ready"/>
  <img src="https://img.shields.io/badge/PRs-Welcome-ec4899?style=flat-square" alt="PRs Welcome"/>
</p>

<p>
  <a href="#start">Start</a>
  &middot;
  <a href="#use">Use</a>
  &middot;
  <a href="#skills">Skills</a>
  &middot;
  <a href="#how">How it works</a>
  &middot;
  <a href="#contributing">Contributing</a>
  &middot;
  <a href="#license">License</a>
</p>

</div>

---

In a workshop, a jig holds the work so every cut lands in the same place. This repository does that for a coding agent: 30 skills that take a request to a verified change, and the engineering standards they check against. [Claude Code](https://claude.com/claude-code), [Codex and ChatGPT](https://learn.chatgpt.com/docs), [Cursor](https://cursor.com), and [Antigravity](https://antigravity.google) read the same files and follow the same steps.

<a name="start"></a>

## Start

You need [Node.js](https://nodejs.org) 22.20 or newer. Run this once:

```bash
npx skills add israkir/jig -g -y -a claude-code codex
```

The skills now work in every project on this machine, in all four agents: Cursor and Antigravity read the folder that `codex` installs to. Nothing is added to your projects. If you use the standalone Antigravity IDE, add `antigravity` to the end of the command, because its documentation lists only its own folder.

Open a project, start a new session, and ask:

> Check how this repo is set up for agents.

It reads, reports what to fix, and changes nothing until you choose. To name the skill yourself:

| Agent | Type |
|-------|------|
| Claude Code, Cursor, Antigravity | `/audit-agent-setup` |
| Codex | `$audit-agent-setup` |
| ChatGPT desktop app | `@audit-agent-setup` |

| To | Run |
|----|-----|
| Update, get new skills, and drop retired ones | `npx skills update -g --discover` |
| See what is installed | `npx skills list -g` |
| Remove | `npx skills remove -g`, then choose |

**For a team,** run the same command without `-g` inside the project and commit what it adds. Everyone who clones the project has the skills. To update, run this and commit the result:

```bash
npx skills update -p -y --discover --prune
```

**Retired skills.** When a skill is removed or merged here, the update lists your old copy. On your machine, answer Yes to remove it. In a project, `--prune` removes it, unless someone edited it: then it stays and the output says why.

With `-y`, or in a script, the machine-wide update removes nothing. Reinstall instead:

```bash
npx skills remove israkir/jig -g -y && npx skills add israkir/jig -g -y -a claude-code codex
```

This removes only what came from jig, including any edits you made to those copies. Your other skills stay.

Install the whole set. Some skills read a standard that belongs to another one.

The installer is the open-source [`skills`](https://github.com/vercel-labs/skills) tool. It sends anonymous usage data. Set `DISABLE_TELEMETRY=1` to turn that off.

<a name="use"></a>

## Use

Say what you want. The agent picks the skill from your words. Name a skill when you want to be certain, because agents do not always load one by themselves.

- *Checkout returns 500 when the cart is empty.*
- *Another agent finished this plan. Check that it is really done.*
- */audit-data the revenue on the dashboard does not match the bank*

A large piece of work usually goes: `shape-feature`, `deliver-feature`, `verify-delivery`, `commit`. A check usually goes: an `audit-*` skill, then "fix the top five".

You can expect the same behaviour from each one:

- **It asks once, or not at all.** A small, clear request starts right away. A vague or risky one gets one message with the brief and the design together.
- **An audit changes nothing.** It reports what fails, with evidence, and waits for you to choose.
- **"Done" comes with proof.** You get the commands that were run, what they printed, and what could not be checked.
- **Your project's rules win.** When `AGENTS.md` or a doc it links disagrees with a standard here, the skill follows the project.

### The same in every agent

Each agent has habits of its own: how much it asks, how much it changes, when it says "done". Skills load only when a task needs them, so they cannot set those habits. `AGENTS.md` can, because all four agents read it in every session.

Ask once in each project:

> Make every agent work the same way in this repo.

The agent proposes a short [How to work](.agents/skills/audit-agent-setup/assets/working-agreement.md) section for your `AGENTS.md`: look first, ask rarely, change little, prove it, and wait for a yes before anything hard to undo. `new-project` includes it from the start.

The models and their tools still differ. Where an agent has no browser or no second agent, the skill says what it could not check.

ChatGPT on the web and Cursor's cloud agents do not read the skills on your machine. For Cursor's cloud agents, use the team install above. For a chat that cannot load skills, [CONTRIBUTING.md](CONTRIBUTING.md#try-your-change) shows how to print one and paste it.

<a name="skills"></a>

## Skills

| | Skill | What it is for |
|-|-------|----------------|
| Build | [`new-project`](.agents/skills/new-project/SKILL.md) | Start an API, web app, or database, or add one to a repository |
|  | [`deliver-feature`](.agents/skills/deliver-feature/SKILL.md) | Take an agreed feature or plan to a tested, working change |
|  | [`fix-bug`](.agents/skills/fix-bug/SKILL.md) | Find the cause of a failure and fix it with a test |
|  | [`refactor`](.agents/skills/refactor/SKILL.md) | Change the shape of code and not its behaviour |
|  | [`simplify-change`](.agents/skills/simplify-change/SKILL.md) | Make the change you just wrote shorter and plainer |
|  | [`write-tests`](.agents/skills/write-tests/SKILL.md) | Guard one named break |
|  | [`integrate-service`](.agents/skills/integrate-service/SKILL.md) | Add a vendor API, SDK, or webhook |
|  | [`upgrade-dependencies`](.agents/skills/upgrade-dependencies/SKILL.md) | Add or upgrade packages |
|  | [`improve-performance`](.agents/skills/improve-performance/SKILL.md) | Find the largest cost, fix it, show before and after |
|  | [`commit`](.agents/skills/commit/SKILL.md) | Commit, branch, squash, or draft and open a pull request, only when asked |
| Decide | [`shape-feature`](.agents/skills/shape-feature/SKILL.md) | Question an idea and cut it to a first slice |
|  | [`plan-roadmap`](.agents/skills/plan-roadmap/SKILL.md) | Number, log, and pick up backlog items, or check the roadmap |
|  | [`compare-designs`](.agents/skills/compare-designs/SKILL.md) | Compare ways to build something and recommend one |
| Check work | [`review-change`](.agents/skills/review-change/SKILL.md) | Review a diff, branch, or pull request |
|  | [`verify-delivery`](.agents/skills/verify-delivery/SKILL.md) | Check that work reported as done is done, and runs |
|  | [`investigate-production`](.agents/skills/investigate-production/SKILL.md) | Go from an alert to its cause, read-only |
| Audit | [`audit-agent-setup`](.agents/skills/audit-agent-setup/SKILL.md) | `AGENTS.md`, working rules, skills, and hooks, for every agent |
|  | [`audit-ai-system`](.agents/skills/audit-ai-system/SKILL.md) | Model calls, tools, loop limits, evaluation, and token cost |
|  | [`audit-architecture`](.agents/skills/audit-architecture/SKILL.md) | Boundaries, coupling, races, retries, and where code belongs |
|  | [`audit-data`](.agents/skills/audit-data/SKILL.md) | Whether figures are right, complete, and fresh |
|  | [`audit-database`](.agents/skills/audit-database/SKILL.md) | Postgres schema, indexes, and migrations |
|  | [`audit-dependencies`](.agents/skills/audit-dependencies/SKILL.md) | Outdated, vulnerable, and unused packages |
|  | [`audit-features`](.agents/skills/audit-features/SKILL.md) | Whether shipped features do what they claim |
|  | [`audit-frontend`](.agents/skills/audit-frontend/SKILL.md) | A live page in the browser, accessibility, data fetching, and bundle size |
|  | [`audit-integration`](.agents/skills/audit-integration/SKILL.md) | Existing vendor clients and webhooks |
|  | [`audit-observability`](.agents/skills/audit-observability/SKILL.md) | Logs, errors, health checks, and alerts |
|  | [`audit-production-readiness`](.agents/skills/audit-production-readiness/SKILL.md) | Release, rollback, backup, limits, and cost |
|  | [`audit-restful-api`](.agents/skills/audit-restful-api/SKILL.md) | Routes, status codes, errors, and OpenAPI |
|  | [`audit-security`](.agents/skills/audit-security/SKILL.md) | Sign-in, permissions, input handling, and stored secrets |
|  | [`audit-tests`](.agents/skills/audit-tests/SKILL.md) | Missing, useless, duplicate, and slow tests |

<a name="how"></a>

## How it works

A skill is a folder in `.agents/skills/`. `SKILL.md` is the procedure, usually 250 to 500 words. `references/` holds the standard it checks against, with numbered rules such as `SEC3`. `assets/` holds templates.

**What it costs.** Agents that list names and descriptions spend about 2,000 tokens per session on this set. A skill's text is read only when it is used: a few hundred tokens for the procedure, and usually 1,000 to 2,000 for its standard.

**What the standards assume.** Most apply to any stack. `audit-database` is written for Postgres, the layout part of `audit-architecture` and `new-project` for FastAPI and Next.js, and the secrets part of `audit-security` for SOPS and age. A project with its own written standard is judged by that one first.

**What has been tested.** CI checks the files and the command-line tool. `jig eval` asks a model which skill it would load for about 100 realistic requests. That shows the right skill is chosen, and not that its result is good. Try a skill on your own project before you rely on it.

<a name="contributing"></a>

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) says how to change a skill.

<a name="license"></a>

## License

[GPL-2.0](LICENSE)
