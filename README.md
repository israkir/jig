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
  <a href="#why">Why</a>
  &middot;
  <a href="#principles">Principles</a>
  &middot;
  <a href="#use">Use</a>
  &middot;
  <a href="#standards">Standards</a>
  &middot;
  <a href="#stack">Stack</a>
  &middot;
  <a href="#contributing">Contributing</a>
  &middot;
  <a href="#license">License</a>
</p>

</div>

---

<a name="why"></a>

### Why

In a workshop, a jig is what you clamp on after "I'll just eyeball it" produces a third unique hole. It holds the work so every cut lands in the same place. This repository is that guide for a coding agent: the standard it follows when it starts a project or checks one that already exists. The rules live here once. [Cursor](https://cursor.com), [Claude Code](https://claude.ai/code), ChatGPT Codex, and [Antigravity](https://antigravity.google) read that same copy.

A new project is scaffolded to the standard. An existing project is compared with it, and only the drift is changed.

---

<a name="principles"></a>

### Principles

Four rules hold the rest of the catalog.

- **Standards live in contracts.** A skill says what to do. The rules live in `references/` once, and every agent reads that copy.
- **The profile picks the context.** `profiles/default.yaml` is the Python, FastAPI, Next.js, PostgreSQL, Make, and GitHub Actions scaffold. Another project points `jig.project.yaml` at a profile, sets a stack value to `none`, or records an exception in its own `AGENTS.md`.
- **Work leaves evidence.** A delivery writes a record of the skill, the rules it considered, the files, the commands, and whether a person approved. `./bin/jig evidence <file>` checks that record.
- **Risky steps wait for a person.** An audit reports and waits. A high-risk feature waits for a product brief and a design decision before application code changes.

One path, using files that are already in this repository:

```text
You:    Deliver the export as a feature.
Agent:  Reads jig.project.yaml, classifies the request, and follows
        product-manager. It stops until you approve the brief.
You:    Approved. The slice is the orders table only.
Agent:  Follows write-tests, makes that slice, then review-change.
        Writes the evidence record and runs jig evidence.
```

The record for that shape is [`evals/fixtures/deliver-feature/evidence.yaml`](evals/fixtures/deliver-feature/evidence.yaml). `./bin/jig evidence evals/fixtures/deliver-feature/evidence.yaml` accepts it. A debug run uses [`evals/fixtures/debug/evidence.yaml`](evals/fixtures/debug/evidence.yaml) the same way.

---

<a name="use"></a>

### &#128640; Use

Clone jig once. Link it once. Then any agent, in any folder, can start a project or check one.

```bash
# macOS / Linux
git clone https://github.com/israkir/jig.git ~/git/jig
~/git/jig/bin/jig link --user
```

```powershell
# Windows (PowerShell)
git clone https://github.com/israkir/jig.git "$env:USERPROFILE\git\jig"
python "$env:USERPROFILE\git\jig\bin\jig" link --user
```

The same words work in Cursor, Claude Code, Codex, and Antigravity. Name the skill, then say what you want.

Skills come in five kinds. Each says how it behaves, so you know what to expect.

| Kind | Examples | What the agent does |
|------|----------|---------------------|
| Build | `new-project`, `integrate-service`, `write-tests`, `debug`, `refactor`, `upgrade-dependencies` | Follows the standard while it writes. |
| Review | `review-change` | Reads the diff against the project's contracts. Reports ranked findings and a verdict. Edits nothing. |
| Audit | `audit-*` | Reports a table of rule, status, evidence, and proposed change. Edits only the rows you approve. |
| Product | `product-manager`, `plan-roadmap`, `audit-product` | Questions the request and writes a brief or roadmap. Writes no code until you approve. |
| Design | `design-change` | Writes a technical ADR (options, choice, trade-offs) into `docs/decisions.md`. Writes no code until you approve. |

Say what you want in plain words after the skill name. Name a file, route, or table when you mean one. Without a skill name, the agent may not load the skill. In a project, the Skills section of `AGENTS.md` is the map the agent reads first.

**New project.** `new-project` scaffolds the surfaces you name and links the project to jig. Name no surface and you get an API, a web app, and a database.

| You want | Say this |
|----------|----------|
| API and a database | `Use the new-project skill. The project name is Northwind. I need an API and a database.` |
| A web app | `Use the new-project skill. The project name is Northwind. I need a web app.` |
| API, web, and a database | `Use the new-project skill. The project name is Northwind.` |
| Secrets as well | `Use the new-project skill. The project name is Northwind. I need an API, a database, and secrets.` |
| A database on this repo | `Use the new-project skill. Add a database to this project.` |

**Audit.** A skill whose name starts with `audit-` compares the project with one standard and waits before it edits.

| You want | Say this |
|----------|----------|
| Where a module lives | `Use the audit-source-structure skill. Where does a new route belong?` |
| The HTTP API | `Use the audit-restful-api skill. Audit the order routes.` |
| The agent setup | `Use the audit-agent-setup skill. Audit this project.` |
| The test suite | `Use the audit-tests skill. Audit this project.` |
| Secrets | `Use the audit-secrets skill. Audit this project.` |
| The database | `Use the audit-database skill. Check the orders schema.` |
| A vendor client | `Use the audit-service skill. Audit the Paddle integration.` |
| The roadmap | `Use the audit-product skill. Audit the roadmap.` |
| Packages, dev and test tools, images | `Use the audit-dependencies skill. Audit the dependencies.` |
| Auth, input, and data exposure | `Use the audit-security skill. Check the orders API for authorization gaps.` |
| Accessibility, fetching, performance | `Use the audit-web skill. Audit the orders pages.` |
| Logs, error envelope, health, request ids | `Use the audit-observability skill. Audit logging and /api/ready.` |

**Product.** The agent acts as the product manager. It asks what the user is trying to do, wants evidence and a measure, offers a smaller option, and may answer "not yet" or "no".

| You want | Say this |
|----------|----------|
| A feature questioned before it is built | `Use the product-manager skill. Add CSV export.` |
| An idea reviewed | `Use the product-manager skill. Should we build team workspaces?` |
| What to build next | `Use the plan-roadmap skill. Plan next quarter.` |
| An existing roadmap checked | `Use the audit-product skill. Audit the roadmap.` |

The reply is a brief you approve, cut, or reject. Then the agent builds only the first slice.

**Design.** The technical counterpart to product. Before a large change it writes the options, the decision, and the trade-offs into `docs/decisions.md`, then waits.

| You want | Say this |
|----------|----------|
| An ADR before a large change | `Use the design-change skill. Split billing into its own service.` |
| A choice between two designs | `Use the design-change skill. Postgres or object storage for documents?` |

```text
You:   Use the product-manager skill. Add CSV export.
Agent: Who needs it, and what do they do with the file today? Is there a
       support thread or request behind this? (one message, only what the
       repo could not answer)
You:   Finance, monthly reconciliation. Three requests this month.
Agent: Brief: first slice is the orders table only, success is 3 requests
       closed by 31 Jan. Alternative: a saved report link. Recommendation:
       build smaller. Approve?
```

**Debug.** `debug` reproduces the failure, tests hypotheses one at a time, and fixes the cause: `Use the debug skill. Orders return 500 when the cart is empty.` It stops and asks after three ruled-out hypotheses.

**Review.** `review-change` reports ranked findings with evidence and a verdict, and edits nothing: `Use the review-change skill. Review this branch against main.`

**Refactor.** `refactor` pins behaviour with tests, moves code in small steps, and stops if a test must change: `Use the refactor skill. Split the order service by layer.`

**Dependencies.** `upgrade-dependencies` moves packages to the newest stable releases that install together, reads each major's changelog, and reverts on red: `Use the upgrade-dependencies skill. Upgrade everything in the web app.`

**Other work.** `write-tests` adds one test for one named break: `Use the write-tests skill. A missing order should return 404. Write the test.` `integrate-service` wires a vendor from one real sandbox exchange and the official docs for that pinned version: `Use the integrate-service skill. Add the Paddle webhook.`

Commit, branch, squash, and the pull request draft stay in this repository. The prefix depends on the agent.

| You want | Cursor, Claude Code, Antigravity | Codex | ChatGPT |
|----------|----------------------------------|-------|---------|
| Commit | `/commit` | `$commit` | `@commit` |
| A branch | `/create-branch` | `$create-branch` | `@create-branch` |
| Squash the last 3 commits | `/squash` the last 3 commits | `$squash` the last 3 commits | `@squash` the last 3 commits |
| A pull request message | `/draft-pr-msg` | `$draft-pr-msg` | `@draft-pr-msg` |

Run `~/git/jig/bin/jig doctor --user` any time to confirm every agent sees the skills. It names the broken link and the command that fixes it. `jig link --dry-run` previews a link and `jig unlink` removes only what jig made.

`jig list` prints the skills.

To carry the skills inside one repository, for the people who clone it:

```bash
~/git/jig/bin/jig link /path/to/app
```

---

<a name="standards"></a>

### &#127760; Standards

Setup and source layout, then API.

<table>
  <thead>
    <tr>
      <th>Step</th>
      <th>Standard</th>
      <th>What it sets</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td><a href="./.agents/skills/new-project/SKILL.md"><code>new-project</code></a></td>
      <td>A minimal API, web app, and database, alone or together, and a workflow that runs <code>make check</code>. <a href="./.agents/skills/new-project/references/layout.md">Layout</a>.</td>
    </tr>
    <tr>
      <td>2</td>
      <td><a href="./.agents/skills/audit-source-structure/SKILL.md"><code>audit-source-structure</code></a></td>
      <td>Where a module lives: service directories, the Python package, API layers, and the Next.js tree. <a href="./.agents/skills/audit-source-structure/references/source-structure.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>3</td>
      <td><a href="./.agents/skills/audit-restful-api/SKILL.md"><code>audit-restful-api</code></a></td>
      <td>An existing API is audited against the REST standard. <a href="./.agents/skills/audit-restful-api/references/rest-rules.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>4</td>
      <td><a href="./.agents/skills/audit-agent-setup/SKILL.md"><code>audit-agent-setup</code></a></td>
      <td>A project's own agent setup is audited: one <code>AGENTS.md</code>, one skills tree, one verify command. <a href="./.agents/skills/audit-agent-setup/references/agent-setup-rules.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>5</td>
      <td><a href="./.agents/skills/write-tests/SKILL.md"><code>write-tests</code></a></td>
      <td>Tests guard one named break in product behaviour, at the cheapest tier that can catch it. <a href="./.agents/skills/audit-tests/references/testing-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>6</td>
      <td><a href="./.agents/skills/audit-tests/SKILL.md"><code>audit-tests</code></a></td>
      <td>An existing suite is audited against the testing standard. <a href="./.agents/skills/audit-tests/references/testing-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>7</td>
      <td><a href="./.agents/skills/audit-secrets/SKILL.md"><code>audit-secrets</code></a></td>
      <td>Secrets are SOPS + age: a schema, in-memory injection, and a separate production store. <a href="./.agents/skills/audit-secrets/references/secrets-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>8</td>
      <td><a href="./.agents/skills/audit-database/SKILL.md"><code>audit-database</code></a></td>
      <td>Postgres for a new project: one database per owner, a constraint for every invariant, and an index only for a measured access path. <a href="./.agents/skills/audit-database/references/database-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>9</td>
      <td><a href="./.agents/skills/integrate-service/SKILL.md"><code>integrate-service</code></a></td>
      <td>A third-party call is checked against one real sandbox exchange and the official docs for the pinned version. <a href="./.agents/skills/audit-service/references/service-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="./.agents/skills/audit-service/SKILL.md"><code>audit-service</code></a></td>
      <td>An existing vendor client is audited against that same standard. <a href="./.agents/skills/audit-service/references/service-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>11</td>
      <td><a href="./.agents/skills/product-manager/SKILL.md"><code>product-manager</code></a></td>
      <td>An agent questions a feature request as a product manager: user, outcome, evidence, alternatives, and a first slice, then a recommendation before any code. <a href="./.agents/skills/product-manager/references/product-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="./.agents/skills/plan-roadmap/SKILL.md"><code>plan-roadmap</code></a></td>
      <td>A roadmap of scored bets ordered now, next, and later, each with an outcome measure and evidence. <a href="./.agents/skills/product-manager/references/product-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>13</td>
      <td><a href="./.agents/skills/audit-product/SKILL.md"><code>audit-product</code></a></td>
      <td>An existing roadmap, backlog, and decision log are audited against that same standard. <a href="./.agents/skills/product-manager/references/product-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>14</td>
      <td><a href="./.agents/skills/debug/SKILL.md"><code>debug</code></a></td>
      <td>A failure is reproduced, narrowed with evidence, fixed at its cause, and guarded by a test that failed first. The agent stops after three ruled-out hypotheses. <a href="./.agents/skills/debug/references/debugging-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>15</td>
      <td><a href="./.agents/skills/review-change/SKILL.md"><code>review-change</code></a></td>
      <td>A diff, branch, or pull request is reviewed against the project's own contracts. Findings are ranked and carry evidence, and the reviewer makes no edit. <a href="./.agents/skills/review-change/references/review-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>16</td>
      <td><a href="./.agents/skills/audit-security/SKILL.md"><code>audit-security</code></a></td>
      <td>An application's own code is audited for authentication, object-level authorization, input handling, injection, data exposure, and abuse limits. The audit stays local. <a href="./.agents/skills/audit-security/references/security-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>17</td>
      <td><a href="./.agents/skills/refactor/SKILL.md"><code>refactor</code></a></td>
      <td>Code is restructured without changing behaviour: pinned by tests first, moved in small steps, reverted on red, and never mixed with a fix. <a href="./.agents/skills/refactor/references/refactor-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>18</td>
      <td><a href="./.agents/skills/audit-dependencies/SKILL.md"><code>audit-dependencies</code></a></td>
      <td>Every library, dev and test tool, container image, and CI action is checked for staleness, conflicts, advisories, and unused packages. <a href="./.agents/skills/audit-dependencies/references/dependency-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>19</td>
      <td><a href="./.agents/skills/upgrade-dependencies/SKILL.md"><code>upgrade-dependencies</code></a></td>
      <td>Packages move to the newest stable releases that install together, one manifest and one major at a time, with changelogs read and a revert on red. <a href="./.agents/skills/audit-dependencies/references/dependency-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>20</td>
      <td><a href="./.agents/skills/design-change/SKILL.md"><code>design-change</code></a></td>
      <td>A technical ADR before a large change: options, decision, and trade-offs in <code>docs/decisions.md</code>, then a wait for approval. <a href="./.agents/skills/design-change/references/design-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>21</td>
      <td><a href="./.agents/skills/audit-web/SKILL.md"><code>audit-web</code></a></td>
      <td>A web app is audited for accessibility, state and data fetching, and performance budgets. <a href="./.agents/skills/audit-web/references/web-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>22</td>
      <td><a href="./.agents/skills/audit-observability/SKILL.md"><code>audit-observability</code></a></td>
      <td>Structured logs, one error envelope, health and ready checks, and request ids, so debug has evidence. <a href="./.agents/skills/audit-observability/references/observability-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>23</td>
      <td><a href="./.agents/skills/deliver-feature/SKILL.md"><code>deliver-feature</code></a></td>
      <td>A feature request is classified, gated, and carried to an evidence record. The workflow cites the product, design, test, and review skills. <a href="./.agents/skills/deliver-feature/references/gates.md">Gates</a>.</td>
    </tr>
    <tr>
      <td>24</td>
      <td><a href="./.agents/skills/fix-bug/SKILL.md"><code>fix-bug</code></a></td>
      <td>A failure is reproduced through the debug skill, guarded by a regression test, and recorded as evidence. The workflow stops at the debug skill's stop conditions. <a href="./.agents/skills/fix-bug/references/gates.md">Gates</a>.</td>
    </tr>
    <tr>
      <td>25</td>
      <td><a href="./.agents/skills/change-architecture/SKILL.md"><code>change-architecture</code></a></td>
      <td>An architecture change records implementation paths and the verification that keeps the decision true, then waits. <a href="./.agents/skills/change-architecture/references/gates.md">Gates</a>.</td>
    </tr>
    <tr>
      <td>26</td>
      <td><a href="./.agents/skills/audit-distributed-systems/SKILL.md"><code>audit-distributed-systems</code></a></td>
      <td>Races, timeouts, duplicate effects, and queue behaviour. Rules apply only when the profile says the project has multiple writers, external calls, or messaging. <a href="./.agents/skills/audit-distributed-systems/references/distributed-systems-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>27</td>
      <td><a href="./.agents/skills/audit-production-readiness/SKILL.md"><code>audit-production-readiness</code></a></td>
      <td>A ready or not-ready report covering objectives, rollback, restore, incidents, and cost. A missing database restore is critical when the profile has a database. <a href="./.agents/skills/audit-production-readiness/references/production-readiness-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>28</td>
      <td><a href="./.agents/skills/audit-architecture/SKILL.md"><code>audit-architecture</code></a></td>
      <td>Accepted decisions are compared with the tree and the tests that keep them true, including capacity. <a href="./.agents/skills/audit-architecture/references/architecture-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>29</td>
      <td><a href="./.agents/skills/design-ai-system/SKILL.md"><code>design-ai-system</code></a></td>
      <td>Architecture for a model call, its tools, and the evaluation set. Security rule S11 is cited, not copied. Select the <code>ai-engineering</code> profile. <a href="./.agents/skills/design-ai-system/references/ai-system-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>30</td>
      <td><a href="./.agents/skills/audit-ai-agents/SKILL.md"><code>audit-ai-agents</code></a></td>
      <td>Tool scope, time and iteration bounds, interrupt, idempotent side effects, output checks, and traces. Applies when the profile calls a model. <a href="./.agents/skills/audit-ai-agents/references/ai-agents-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>31</td>
      <td><a href="./.agents/skills/audit-ai-integration/SKILL.md"><code>audit-ai-integration</code></a></td>
      <td>The pinned model, the fallback, and retrieval freshness. Retrieval rules apply only when the profile uses retrieval. <a href="./.agents/skills/audit-ai-integration/references/ai-integration-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>32</td>
      <td><a href="./.agents/skills/audit-ai-evaluation/SKILL.md"><code>audit-ai-evaluation</code></a></td>
      <td>A golden set and a regression check for model changes. The project chooses the baseline. The audit does not invent the number. <a href="./.agents/skills/audit-ai-evaluation/references/ai-evaluation-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>33</td>
      <td><a href="./.agents/skills/audit-ai-observability/SKILL.md"><code>audit-ai-observability</code></a></td>
      <td>Traces and token cost for model calls, tied to the request id from the observability standard. The project chooses any budget. <a href="./.agents/skills/audit-ai-observability/references/ai-observability-contract.md">Standard</a>.</td>
    </tr>
  </tbody>
</table>

Each standard is a skill: a short procedure plus a contract in `references/`. The app records local facts and exceptions in its own `AGENTS.md` and cites the contract. It does not keep a second copy.

`./bin/jig list` prints the live catalog.

---

<a name="stack"></a>

### &#9881; Stack

`bin/jig` needs Python 3.

`new-project` scaffolds the default profile: Python, FastAPI, Next.js, PostgreSQL, Make, and GitHub Actions. Use it when the new project matches. Another project selects a profile in `jig.project.yaml` or records an exception in that project's `AGENTS.md`. `./bin/jig context <dir>` prints which contracts apply.

| Piece | Requirement |
|-------|-------------|
| Tasks | GNU Make |
| API | Python 3.12 or newer, and uv |
| Web | Node.js 20.9 or newer, and the npm shipped with it |
| Database | Docker or Podman. Postgres 18 runs in a container on `127.0.0.1` |
| CI | GitHub Actions. `.github/workflows/check.yml` runs `make check` |

Library floors live in one manifest per surface: [`apps/api/pyproject.toml`](./.agents/skills/new-project/assets/api/pyproject.toml) for the Python API and [`apps/web/package.json`](./.agents/skills/new-project/assets/web/package.json) for the Next.js app. A new project raises each direct dependency to the newest stable release that resolves with the others in that manifest and passes that surface's checks. The procedure is [`references/libraries.md`](./.agents/skills/new-project/references/libraries.md). A later language or framework adds a row there. A package manager may select a newer release above a floor.

Copied floors, which the new project raises:

| Surface | Libraries |
|---------|-----------|
| API | FastAPI 0.162.4, Pydantic 2.14.3, uvicorn 0.54.0 |
| API dev | httpx2 2.16.0, mypy 2.4.1, pytest 9.2.0, Ruff 0.17.4 |
| Database | Alembic 1.20.1, psycopg 3.3.8, SQLAlchemy 2.1.8 |
| Web | Next.js 16.4.5, React 19.1.0, TypeScript 5.8.3, ESLint 9.26.0, Vitest 3.1.2, Prettier 3.5.3 |

---

<a name="contributing"></a>

### &#129309; Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

1. Run `./bin/jig new <id> --category <category>`. Put the rules in `references/` and cite them.
2. Add a row to the table above.
3. Run `./bin/jig check` and `python3 -m unittest discover tests`.

---

<a name="license"></a>

### &#128196; License

GPL-2.0 &copy; [israkir](https://github.com/israkir)

---

<div align="center">
  One standard, read by every coding agent
</div>
