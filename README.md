<div align="center">

<h1>&#128221; jig</h1>

<p>
  <strong>Conventions and standards for agentic development</strong>
</p>

<p>
  <a href="https://github.com/israkir/jig/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-GPL--2.0-22c55e?style=flat-square" alt="License: GPL-2.0"/></a>
  <img src="https://img.shields.io/badge/Claude_Code-Ready-7c3aed?style=flat-square&logo=anthropic&logoColor=white" alt="Claude Code"/>
  <img src="https://img.shields.io/badge/Codex_and_ChatGPT-Ready-10a37f?style=flat-square" alt="Codex and ChatGPT"/>
  <img src="https://img.shields.io/badge/Cursor-Ready-7c3aed?style=flat-square&logo=cursor&logoColor=white" alt="Cursor"/>
  <img src="https://img.shields.io/badge/Antigravity-Ready-1a73e8?style=flat-square" alt="Antigravity"/>
</p>

<p>
  <a href="#start">Start</a>
  &middot;
  <a href="#manage">Update or remove</a>
  &middot;
  <a href="#use">Use</a>
  &middot;
  <a href="#skills">Skills</a>
  &middot;
  <a href="#how">How it works</a>
  &middot;
  <a href="#contributing">Contributing</a>
</p>

</div>

---

In a workshop, a jig holds the work so every cut lands in the same place. This repository does that for a coding agent: 36 skills that take a request to a verified change, and the engineering standards they check against. [Claude Code](https://claude.com/product/claude-code), [Codex and ChatGPT](https://learn.chatgpt.com/docs), [Cursor](https://cursor.com), and [Antigravity](https://antigravity.google) read the same files and follow the same steps.

<a name="start"></a>

## Start

**1. Install.** You need [Node.js](https://nodejs.org) 22.20 or newer.

```bash
npx skills add israkir/jig -g -y -a claude-code codex
```

**2. Open a project** in your agent and start a new session.

**3. Ask:**

> Check how this repo is set up for agents.

It reports what to fix and changes nothing until you choose. That is all you need. The rest of this page is for when you want more.

<a name="manage"></a>

## Update or remove

| To | Run |
|----|-----|
| See what is installed | `npx skills list -g` |
| See what is out of date | `npx skills check -g --source israkir/jig` |
| Update | `npx skills update -g` |
| Remove one skill | `npx skills remove commit -g` |
| Remove all of jig | `npx skills remove israkir/jig -g` |

<a name="install-options"></a>

### Other ways to install

<details>
<summary><strong>Only some skills</strong></summary>

Name them after `-s`:

```bash
npx skills add israkir/jig -g -y -a claude-code codex -s commit fix-bug audit-tests
```

Some skills read a standard that belongs to another one. The tables under [Skills](#skills) list those under "Also install". Here `fix-bug` needs `audit-tests`, and `commit` needs nothing. Run the command again with other names to add more.

</details>

<details>
<summary><strong>For a team, inside one project</strong></summary>

Run the install command without `-g` inside the project and commit what it adds. Everyone who clones the project has the skills.

| To | Run in the project |
|----|--------------------|
| See what is installed | `npx skills list` |
| See what is out of date | `npx skills check -p --source israkir/jig` |
| Update | `npx skills update -p -y --prune` |
| Remove one skill | `npx skills remove commit` |
| Remove all of jig | `npx skills remove israkir/jig` |

</details>

<details>
<summary><strong>Cursor, Antigravity, and agents in the cloud</strong></summary>

The install command covers all four agents: Cursor and Antigravity read the folder that `codex` installs to. For the standalone Antigravity IDE, add `antigravity` to the end.

ChatGPT on the web and Cursor's cloud agents do not read the skills on your machine. For Cursor's cloud agents, use the team install. For a chat that cannot load skills, [CONTRIBUTING.md](CONTRIBUTING.md#try-your-change) shows how to print one and paste it.

</details>

<details>
<summary><strong>New and retired skills, and usage data</strong></summary>

- **Get new skills:** add `--discover` to the update command: `npx skills update -g --discover`, or `npx skills update -p -y --discover --prune` in a project. Leave it out if you chose only some skills, because it installs the rest.
- **Retired skills:** the machine update asks before it removes your copy, and with `-y` it removes nothing. In a project, `--prune` removes the copy unless someone edited it.
- **Skills from other places** are in the list too. The ones from here show `Source: israkir/jig`.
- **Usage data:** the installer is the open-source [`skills`](https://github.com/vercel-labs/skills) tool. It sends anonymous usage data. Set `DISABLE_TELEMETRY=1` to turn that off.

</details>

<a name="use"></a>

## Use

Say what you want, and the agent picks the skill from your words.

| You want to | Say something like | Skill |
|-------------|--------------------|-------|
| Fix something | *Checkout returns 500 when the cart is empty* | `fix-bug` |
| Decide what to build | *Users ask for a loyalty program. Is it worth doing?* | `shape-feature` |
| Build it | *The plan looks good, implement all of it* | `deliver-feature` |
| Improve a feature | *Is search complete, correct, and easy to use?* | `audit-features` |
| Improve a screen | *The dashboard is all text, make it look better* | `improve-design` |
| Check the result | *Another agent finished this plan. Is it really done?* | `verify-delivery` |
| Save it | *Commit this and open a pull request* | `commit` |
| Put it live | *Everything is merged, release it* | `release-project` |

To be certain which one runs, name it: `/audit-agent-setup` in Claude Code, Cursor, or Antigravity, `$audit-agent-setup` in Codex, `@audit-agent-setup` in the ChatGPT desktop app.

**Every skill keeps to this:**

- **It asks once, or not at all.** A clear request starts right away. A vague or risky one gets one message with the brief and the design together.
- **An audit changes nothing.** It reports what fails, with evidence, and waits for you to choose. Then say "fix the top five".
- **"Done" comes with proof.** You get the commands that were run, what they printed, and what could not be checked.
- **Your project's rules win.** When `AGENTS.md` or a doc it links disagrees with a standard here, the skill follows the project.

<details>
<summary><strong>Make every agent work the same way in a project</strong></summary>

Skills load only when a task needs them, so they cannot set an agent's everyday habits. `AGENTS.md` can, because all four agents read it in every session. Ask once in each project:

> Make every agent work the same way in this repo.

The agent proposes a short [How to work](.agents/skills/audit-agent-setup/assets/working-agreement.md) section for your `AGENTS.md`. `new-project` includes it from the start.

</details>

<a name="skills"></a>

## Skills

Open a group to see its skills. "Also install" matters only when you [install some of the skills](#install-options): it names the skills whose files this one reads.

<details>
<summary><strong>Build</strong>: start, change, fix, and improve a project</summary>

| Skill | What it is for | Also install |
|-------|----------------|--------------|
| [`new-project`](.agents/skills/new-project/SKILL.md) | Start an API, web app, database, or sign-in, or add one to a repository | `audit-agent-setup`, `audit-architecture`, `audit-database`, `audit-security` |
| [`deliver-feature`](.agents/skills/deliver-feature/SKILL.md) | Take an agreed feature or plan to a tested, working change | `improve-design` |
| [`fix-bug`](.agents/skills/fix-bug/SKILL.md) | Find the cause of a failure and fix it with a test | `audit-tests` |
| [`refactor`](.agents/skills/refactor/SKILL.md) | Change the shape of code and not its behaviour | `audit-architecture`, `audit-tests` |
| [`simplify-change`](.agents/skills/simplify-change/SKILL.md) | Make the change you just wrote shorter and plainer | |
| [`clean-project`](.agents/skills/clean-project/SKILL.md) | Clear unused files, old config, stale docs, and merged branches, asking when unsure | `audit-dependencies`, `audit-tests`, `refactor` |
| [`free-disk-space`](.agents/skills/free-disk-space/SKILL.md) | Check the known places for caches, builds, containers, models, and agents' data, and remove only what you say yes to | `clean-project` |
| [`write-tests`](.agents/skills/write-tests/SKILL.md) | Guard one named break | `audit-tests` |
| [`integrate-service`](.agents/skills/integrate-service/SKILL.md) | Add a vendor API, SDK, or webhook | `audit-integration`, `audit-security` |
| [`upgrade-dependencies`](.agents/skills/upgrade-dependencies/SKILL.md) | Add or upgrade packages | `audit-dependencies`, `new-project` |
| [`improve-performance`](.agents/skills/improve-performance/SKILL.md) | Find the largest cost, fix it, show before and after | |
| [`improve-design`](.agents/skills/improve-design/SKILL.md) | Redesign a page, component, or design system so each panel answers its reader's question, with visuals over text | `audit-frontend` |
| [`improve-seo`](.agents/skills/improve-seo/SKILL.md) | Set up and improve how search engines and AI answers find a site, and judge the last round | `audit-frontend` |
| [`commit`](.agents/skills/commit/SKILL.md) | Commit, branch, squash, or draft and open a pull request, only when asked | |
| [`release-project`](.agents/skills/release-project/SKILL.md) | Put finished versions live in a safe order, or take them back, only when asked | |

`deliver-feature` also hands steps to `shape-feature`, `compare-designs`, `write-tests`, `simplify-change`, `review-change`, `commit`, and `release-project`.

</details>

<details>
<summary><strong>Decide</strong>: what to build, in which order, and how</summary>

| Skill | What it is for | Also install |
|-------|----------------|--------------|
| [`shape-feature`](.agents/skills/shape-feature/SKILL.md) | Question an idea and cut it to a first version | `improve-design` |
| [`plan-roadmap`](.agents/skills/plan-roadmap/SKILL.md) | Find, number, log, and pick up backlog items, or check the roadmap | `shape-feature` |
| [`compare-designs`](.agents/skills/compare-designs/SKILL.md) | Compare ways to build something and recommend one | `audit-ai-system` |

</details>

<details>
<summary><strong>Check work</strong>: a change, a delivery, or a live problem</summary>

| Skill | What it is for | Also install |
|-------|----------------|--------------|
| [`review-change`](.agents/skills/review-change/SKILL.md) | Review a diff, branch, or pull request | `audit-tests` |
| [`verify-delivery`](.agents/skills/verify-delivery/SKILL.md) | Check that work reported as done is done, and runs | |
| [`investigate-production`](.agents/skills/investigate-production/SKILL.md) | Go from an alert to its cause, read-only | |

</details>

<details>
<summary><strong>Audit</strong>: find what is wrong in one area, and change nothing</summary>

| Skill | What it is for | Also install |
|-------|----------------|--------------|
| [`audit-agent-setup`](.agents/skills/audit-agent-setup/SKILL.md) | `AGENTS.md`, working rules, skills, hooks, and local start, for every agent | |
| [`audit-ai-system`](.agents/skills/audit-ai-system/SKILL.md) | Model calls, tools, loop limits, evaluation, and token cost | `audit-security` |
| [`audit-architecture`](.agents/skills/audit-architecture/SKILL.md) | Boundaries, coupling, races, retries, and where code belongs | `audit-frontend` |
| [`audit-data`](.agents/skills/audit-data/SKILL.md) | Whether figures are right, complete, and fresh | |
| [`audit-database`](.agents/skills/audit-database/SKILL.md) | Postgres schema, indexes, and migrations | |
| [`audit-dependencies`](.agents/skills/audit-dependencies/SKILL.md) | Outdated, vulnerable, and unused packages | `audit-security`, `new-project` |
| [`audit-features`](.agents/skills/audit-features/SKILL.md) | Whether shipped features do what they claim, with right figures, and are easy to use | `improve-design` |
| [`audit-frontend`](.agents/skills/audit-frontend/SKILL.md) | A live page in the browser, accessibility, data fetching, and bundle size | `audit-architecture`, `audit-restful-api`, `audit-security`, `audit-tests` |
| [`audit-integration`](.agents/skills/audit-integration/SKILL.md) | Existing vendor clients and webhooks | |
| [`audit-legal`](.agents/skills/audit-legal/SKILL.md) | What the law and vendor terms allow: licences to operate, financial advice, privacy, data rights, and liability | `audit-dependencies` |
| [`audit-observability`](.agents/skills/audit-observability/SKILL.md) | Logs, errors, health checks, and alerts | `audit-security` |
| [`audit-production-readiness`](.agents/skills/audit-production-readiness/SKILL.md) | Release, rollback, backup, limits, and cost | `audit-observability`, `audit-security` |
| [`audit-restful-api`](.agents/skills/audit-restful-api/SKILL.md) | Routes, status codes, errors, and OpenAPI | `audit-observability`, `audit-security` |
| [`audit-security`](.agents/skills/audit-security/SKILL.md) | Sign-in, permissions, input handling, and stored secrets | `audit-integration`, `audit-tests`, `fix-bug` |
| [`audit-tests`](.agents/skills/audit-tests/SKILL.md) | Missing, useless, duplicate, and slow tests | |

</details>

<a name="how"></a>

## How it works

A skill is a folder in `.agents/skills/`. `SKILL.md` is the procedure, `references/` holds the standard it checks against, with numbered rules such as `SEC3`, and `assets/` holds templates.

**What it costs.** Agents that list names and descriptions spend about 2,000 tokens per session on this set. A skill's text is read only when it is used: a few hundred tokens for the procedure, and usually 1,000 to 2,000 for its standard. `audit-database` and `improve-design` are the largest, at about 7,000 each in all.

**What the standards assume.** Most apply to any stack. `audit-database` is written for Postgres, the layout part of `audit-architecture` and `new-project` for FastAPI and Next.js, and the secrets part of `audit-security` for SOPS and age. A project with its own written standard is judged by that one first.

**What has been tested.** CI checks the files and the command-line tool. `jig eval` asks a model which skill it would load for more than 120 realistic requests. That shows the right skill is chosen, and not that its result is good. Try a skill on your own project before you rely on it.

**Why it works this way.** [Evidence](docs/evidence.md) gives the reason and the source for each planning, release, and format decision, and says which ones are only our own judgment.

<a name="contributing"></a>

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) says how to change a skill. Pull requests are welcome.

<a name="license"></a>

## License

[GPL-2.0](LICENSE)
