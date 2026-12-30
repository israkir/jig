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

In a workshop, a jig holds the work so every cut lands in the same place. This repository does that for a coding agent: 34 skills that take a request to a verified change, and the engineering standards they check against. [Claude Code](https://claude.com/claude-code), [Codex and ChatGPT](https://learn.chatgpt.com/docs), [Cursor](https://cursor.com), and [Antigravity](https://antigravity.google) read the same files and follow the same steps.

<a name="start"></a>

## Start

You need [Node.js](https://nodejs.org) 22.20 or newer. Install all the skills for every project on this machine:

```bash
npx skills add israkir/jig -g -y -a claude-code codex
```

This covers all four agents: Cursor and Antigravity read the folder that `codex` installs to. For the standalone Antigravity IDE, add `antigravity` to the end.

Open a project, start a new session, and ask:

> Check how this repo is set up for agents.

It reports what to fix and changes nothing until you choose. To name the skill yourself, type `/audit-agent-setup` in Claude Code, Cursor, or Antigravity, `$audit-agent-setup` in Codex, or `@audit-agent-setup` in the ChatGPT desktop app.

### Install only some skills

Name them after `-s`:

```bash
npx skills add israkir/jig -g -y -a claude-code codex -s commit fix-bug audit-tests
```

Some skills read a standard that belongs to another one. The [Skills](#skills) table lists those under "Also install". Here `fix-bug` needs `audit-tests`, and `commit` needs nothing. Run the command again with other names to add more.

### Install for a team

Run either command without `-g` inside the project and commit what it adds. Everyone who clones the project has the skills.

### List, update, or remove

| To | On your machine | In a project |
|----|-----------------|--------------|
| See what is installed | `npx skills list -g` | `npx skills list` |
| Update what you installed | `npx skills update -g` | `npx skills update -p -y --prune` |
| Update, and add every skill you do not have | `npx skills update -g --discover` | `npx skills update -p -y --discover --prune` |
| Remove one | `npx skills remove commit -g` | `npx skills remove commit` |
| Remove all of jig | `npx skills remove israkir/jig -g` | `npx skills remove israkir/jig` |

The list includes skills from other places too. The ones from here show `Source: israkir/jig`.

If you chose only some skills, leave out `--discover`: it installs the rest.

When a skill is retired here, the machine update asks before it removes your copy, and with `-y` it removes nothing. In a project, `--prune` removes the copy unless someone edited it.

The installer is the open-source [`skills`](https://github.com/vercel-labs/skills) tool. It sends anonymous usage data. Set `DISABLE_TELEMETRY=1` to turn that off.

<a name="use"></a>

## Use

Say what you want, and the agent picks the skill from your words. Name a skill when you want to be certain.

- *Checkout returns 500 when the cart is empty.*
- *Another agent finished this plan. Check that it is really done.*
- */audit-data the revenue on the dashboard does not match the bank*

A large piece of work usually goes: `shape-feature`, `deliver-feature`, `verify-delivery`, `commit`. A check usually goes: an `audit-*` skill, then "fix the top five".

Every skill keeps to this:

- **It asks once, or not at all.** A clear request starts right away. A vague or risky one gets one message with the brief and the design together.
- **An audit changes nothing.** It reports what fails, with evidence, and waits for you to choose.
- **"Done" comes with proof.** You get the commands that were run, what they printed, and what could not be checked.
- **Your project's rules win.** When `AGENTS.md` or a doc it links disagrees with a standard here, the skill follows the project.

### The same in every agent

Skills load only when a task needs them, so they cannot set an agent's everyday habits. `AGENTS.md` can, because all four agents read it in every session. Ask once in each project:

> Make every agent work the same way in this repo.

The agent proposes a short [How to work](.agents/skills/audit-agent-setup/assets/working-agreement.md) section for your `AGENTS.md`. `new-project` includes it from the start.

ChatGPT on the web and Cursor's cloud agents do not read the skills on your machine. For Cursor's cloud agents, use the team install. For a chat that cannot load skills, [CONTRIBUTING.md](CONTRIBUTING.md#try-your-change) shows how to print one and paste it.

<a name="skills"></a>

## Skills

"Also install" matters only when you [install some of the skills](#install-only-some-skills): it names the skills whose files this one reads. `deliver-feature` also hands steps to `shape-feature`, `compare-designs`, `write-tests`, `simplify-change`, `review-change`, and `commit`.

| | Skill | What it is for | Also install |
|-|-------|----------------|--------------|
| Build | [`new-project`](.agents/skills/new-project/SKILL.md) | Start an API, web app, or database, or add one to a repository | `audit-agent-setup`, `audit-architecture`, `audit-database`, `audit-security` |
|  | [`deliver-feature`](.agents/skills/deliver-feature/SKILL.md) | Take an agreed feature or plan to a tested, working change | `improve-design` |
|  | [`fix-bug`](.agents/skills/fix-bug/SKILL.md) | Find the cause of a failure and fix it with a test | `audit-tests` |
|  | [`refactor`](.agents/skills/refactor/SKILL.md) | Change the shape of code and not its behaviour | `audit-architecture`, `audit-tests` |
|  | [`simplify-change`](.agents/skills/simplify-change/SKILL.md) | Make the change you just wrote shorter and plainer | |
|  | [`clean-project`](.agents/skills/clean-project/SKILL.md) | Clear unused files, old config, stale docs, and merged branches, asking when unsure | `audit-dependencies`, `audit-tests`, `refactor` |
|  | [`write-tests`](.agents/skills/write-tests/SKILL.md) | Guard one named break | `audit-tests` |
|  | [`integrate-service`](.agents/skills/integrate-service/SKILL.md) | Add a vendor API, SDK, or webhook | `audit-integration`, `audit-security` |
|  | [`upgrade-dependencies`](.agents/skills/upgrade-dependencies/SKILL.md) | Add or upgrade packages | `audit-dependencies`, `new-project` |
|  | [`improve-performance`](.agents/skills/improve-performance/SKILL.md) | Find the largest cost, fix it, show before and after | |
|  | [`improve-design`](.agents/skills/improve-design/SKILL.md) | Improve how a page, component, or design system looks and shows information | `audit-frontend` |
|  | [`improve-seo`](.agents/skills/improve-seo/SKILL.md) | Set up and improve how search engines and AI answers find a site, and judge the last round | `audit-frontend` |
|  | [`commit`](.agents/skills/commit/SKILL.md) | Commit, branch, squash, or draft and open a pull request, only when asked | |
| Decide | [`shape-feature`](.agents/skills/shape-feature/SKILL.md) | Question an idea and cut it to a first slice | `improve-design` |
|  | [`plan-roadmap`](.agents/skills/plan-roadmap/SKILL.md) | Find, number, log, and pick up backlog items, or check the roadmap | `shape-feature` |
|  | [`compare-designs`](.agents/skills/compare-designs/SKILL.md) | Compare ways to build something and recommend one | `audit-ai-system` |
| Check work | [`review-change`](.agents/skills/review-change/SKILL.md) | Review a diff, branch, or pull request | `audit-tests` |
|  | [`verify-delivery`](.agents/skills/verify-delivery/SKILL.md) | Check that work reported as done is done, and runs | |
|  | [`investigate-production`](.agents/skills/investigate-production/SKILL.md) | Go from an alert to its cause, read-only | |
| Audit | [`audit-agent-setup`](.agents/skills/audit-agent-setup/SKILL.md) | `AGENTS.md`, working rules, skills, and hooks, for every agent | |
|  | [`audit-ai-system`](.agents/skills/audit-ai-system/SKILL.md) | Model calls, tools, loop limits, evaluation, and token cost | `audit-security` |
|  | [`audit-architecture`](.agents/skills/audit-architecture/SKILL.md) | Boundaries, coupling, races, retries, and where code belongs | `audit-frontend` |
|  | [`audit-data`](.agents/skills/audit-data/SKILL.md) | Whether figures are right, complete, and fresh | |
|  | [`audit-database`](.agents/skills/audit-database/SKILL.md) | Postgres schema, indexes, and migrations | |
|  | [`audit-dependencies`](.agents/skills/audit-dependencies/SKILL.md) | Outdated, vulnerable, and unused packages | `audit-security`, `new-project` |
|  | [`audit-features`](.agents/skills/audit-features/SKILL.md) | Whether shipped features do what they claim, with right figures, and are easy to use | `improve-design` |
|  | [`audit-frontend`](.agents/skills/audit-frontend/SKILL.md) | A live page in the browser, accessibility, data fetching, and bundle size | `audit-architecture`, `audit-restful-api`, `audit-security`, `audit-tests` |
|  | [`audit-integration`](.agents/skills/audit-integration/SKILL.md) | Existing vendor clients and webhooks | |
|  | [`audit-legal`](.agents/skills/audit-legal/SKILL.md) | What the law and vendor terms allow: licences to operate, financial advice, privacy, data rights, and liability | `audit-dependencies` |
|  | [`audit-observability`](.agents/skills/audit-observability/SKILL.md) | Logs, errors, health checks, and alerts | `audit-security` |
|  | [`audit-production-readiness`](.agents/skills/audit-production-readiness/SKILL.md) | Release, rollback, backup, limits, and cost | `audit-observability`, `audit-security` |
|  | [`audit-restful-api`](.agents/skills/audit-restful-api/SKILL.md) | Routes, status codes, errors, and OpenAPI | `audit-observability`, `audit-security` |
|  | [`audit-security`](.agents/skills/audit-security/SKILL.md) | Sign-in, permissions, input handling, and stored secrets | `audit-integration`, `audit-tests`, `fix-bug` |
|  | [`audit-tests`](.agents/skills/audit-tests/SKILL.md) | Missing, useless, duplicate, and slow tests | |

<a name="how"></a>

## How it works

A skill is a folder in `.agents/skills/`. `SKILL.md` is the procedure, usually 250 to 500 words. `references/` holds the standard it checks against, with numbered rules such as `SEC3`. `assets/` holds templates.

**What it costs.** Agents that list names and descriptions spend about 2,000 tokens per session on this set. A skill's text is read only when it is used: a few hundred tokens for the procedure, and usually 1,000 to 2,000 for its standard.

**What the standards assume.** Most apply to any stack. `audit-database` is written for Postgres, the layout part of `audit-architecture` and `new-project` for FastAPI and Next.js, and the secrets part of `audit-security` for SOPS and age. A project with its own written standard is judged by that one first.

**What has been tested.** CI checks the files and the command-line tool. `jig eval` asks a model which skill it would load for more than 120 realistic requests. That shows the right skill is chosen, and not that its result is good. Try a skill on your own project before you rely on it.

<a name="contributing"></a>

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) says how to change a skill.

<a name="license"></a>

## License

[GPL-2.0](LICENSE)
