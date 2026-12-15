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
  <a href="#context">Context</a>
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
- **The profile picks the context.** A project points `jig.project.yaml` at a profile, sets a stack value to `none`, or records an exception in its own `AGENTS.md`. The profiles are under [Stack](#stack).
- **Work leaves evidence.** A delivery writes a record of the skill, the rules it considered, the files, the commands, and whether a person approved. `./bin/jig evidence <file>` checks that record.
- **Risky steps wait for a person.** An audit reports and waits. A high-risk feature waits for a product brief and a design decision before application code changes.

---

<a name="use"></a>

### &#128640; Use

Clone jig once. Link it for this machine, or into one repository.

```bash
# macOS / Linux — every project on this machine
git clone https://github.com/israkir/jig.git ~/git/jig
~/git/jig/bin/jig link --user
```

```powershell
# Windows (PowerShell)
git clone https://github.com/israkir/jig.git "$env:USERPROFILE\git\jig"
python "$env:USERPROFILE\git\jig\bin\jig" link --user
```

`~/git/jig/bin/jig doctor --user` checks those links and prints the command that repairs a broken one. `jig link --dry-run` previews a link. `jig unlink` removes only what jig made. `jig list` prints the skills.

`link --user` is this machine. Cursor and Codex read `~/.agents/skills`. Claude Code reads `~/.claude/skills`. Antigravity reads `~/.gemini/config/skills`. Those directories are one tree, so open any project.

To carry the skills inside one repository, for the people who clone it:

```bash
~/git/jig/bin/jig link /path/to/app
~/git/jig/bin/jig doctor /path/to/app
```

Open that repository. Cursor, Codex, and Antigravity read its `.agents/skills`. Claude Code reads `.claude/skills`, which points at that directory.

<a name="try"></a>

**Try it.** Doctor checks the links. You check the agent: open a project there and enter one skill. `audit-observability` reports a table and waits, and it edits a row only after you approve it. jig's own checks stop at the links. This is the step you run.

| Agent | Open a project and enter |
|-------|--------------------------|
| Claude Code | `/audit-observability` |
| Cursor | `/audit-observability` |
| Antigravity | `/audit-observability` |
| Codex | `$audit-observability` |
| ChatGPT | `@audit-observability` |

The words after the name are the same in every agent. A sentence works too: `Use the audit-observability skill. A failed ready check during the onsale leaves no request id.`

`link` installs the distributed skills, including every `audit-*` skill. Commit, branch, squash, and the pull request draft stay in this repository. Call them when jig itself is the project you have open. The Git table uses these same prefixes.

Skills come in six kinds. The examples below follow this order. [Standards](#standards) is the full list.

| Kind | Examples | What the agent does |
|------|----------|---------------------|
| Build | `new-project`, `integrate-service`, `write-tests`, `debug`, `refactor`, `upgrade-dependencies` | Follows the standard while it writes. |
| Review | `review-change` | Reads the diff against the project's contracts. Reports ranked findings and a verdict. Edits nothing. |
| Audit | `audit-*` | Reports a table of rule, status, evidence, and proposed change. Edits only the rows you approve. |
| Product | `shape-feature`, `plan-roadmap`, `audit-product`, `audit-completeness` | Questions the request, writes a brief or roadmap, or audits the features that already ship. Writes no code until you approve. |
| Design | `record-decision`, `design-ai-system` | Writes a technical ADR (options, choice, trade-offs) into `docs/decisions.md`. Writes no code until you approve. |
| Orchestrate | `deliver-feature`, `fix-bug`, `change-architecture` | Orders the other skills and stops at their gates. |

Say what you want in plain words after the skill name. Name a file, route, or table when you mean one. Without a skill name, the agent may not load the skill. In a project, the Skills section of `AGENTS.md` is the map the agent reads first.

Every prompt below is the same project: Half Light, a club, on the night it sells out.

**Build.** The skill follows the standard while it writes.

`new-project` scaffolds the surfaces you name and links the project to jig. Name no surface and you get an API, a web app, and a database.

| You want | Say this |
|----------|----------|
| API and a database | `Use the new-project skill. The project name is Half Light. I need an API and a database.` |
| A web app | `Use the new-project skill. The project name is Half Light. I need a web app.` |
| API, web, and a database | `Use the new-project skill. The project name is Half Light.` |
| Secrets as well | `Use the new-project skill. The project name is Half Light. I need an API, a database, and secrets.` |
| A database on this repo | `Use the new-project skill. Add a database to this project.` |
| One test for one named break | `Use the write-tests skill. Someone who jumps the queue should get 409. Write the test.` |
| A failure fixed at its cause | `Use the debug skill. The waiting room returns 500 when the line is empty.` |
| A restructure that keeps behaviour | `Use the refactor skill. Split checkout by layer.` |
| A vendor API, SDK, or webhook | `Use the integrate-service skill. Add the card-network webhook.` |
| Packages at the newest stable set | `Use the upgrade-dependencies skill. Upgrade the web app before doors.` |

`debug` stops and asks after three ruled-out hypotheses. `refactor` stops if a test must change. `upgrade-dependencies` reads each major's changelog and reverts on red.

**Review.** `review-change` reports ranked findings with evidence and a verdict, and edits nothing: `Use the review-change skill. Review the onsale branch against main.`

**Audit.** A skill whose name starts with `audit-` compares the project with one standard and waits before it edits.

**Project**

| You want | Say this |
|----------|----------|
| Where a module lives | `Use the audit-source-structure skill. Where does the scan route belong?` |
| The HTTP API | `Use the audit-restful-api skill. Audit the waiting-room routes.` |
| The agent setup | `Use the audit-agent-setup skill. Audit this project.` |
| The database | `Use the audit-database skill. Check the waiting-room schema.` |
| Secrets | `Use the audit-secrets skill. Audit the scanner keys.` |

**Quality**

| You want | Say this |
|----------|----------|
| The test suite | `Use the audit-tests skill. The suite is slow, and nothing guards someone who jumps the queue.` |
| Whether it does what it claims | `Use the audit-behavior skill. The README says checkout admits 200 people at a time. Prove it.` |
| Auth, input, and data exposure | `Use the audit-security skill. A scanner can refund only a ticket that door sold.` |
| Accessibility, fetching, performance | `Use the audit-web skill. Sold out has to reach someone who cannot see the color.` |
| A live page, feature, or component | `Use the audit-screen skill. Open checkout and check the API, the mapping, and the look.` |
| Logs, error envelope, health, request ids | `Use the audit-observability skill. A failed ready check during the onsale leaves no request id.` |
| Packages, dev and test tools, images | `Use the audit-dependencies skill. Audit the dependencies before doors.` |
| A vendor client | `Use the audit-integration skill. Audit the card-network webhook.` |

**Operations**

| You want | Say this |
|----------|----------|
| Architecture and capacity | `Use the audit-architecture skill. The decision says checkout and the door are separate. Check the tree.` |
| Races, timeouts, and queues | `Use the audit-distributed-systems skill. The same webhook opens two charges.` |
| Ready to ship | `Use the audit-production-readiness skill. Doors are at 19:00. Is this service ready?` |
| Availability and latency | `Use the audit-slo skill. Checkout has to answer within 300 milliseconds while the room hits it. Check the error budget.` |
| Release and rollback | `Use the audit-deployment skill. The last release double-sold aisle 4. Can this release be undone?` |
| An outage | `Use the audit-incident-readiness skill. The scanners died at doors. Who is told, and how does traffic stop?` |
| Backup and restore | `Use the audit-backup-recovery skill. Has anyone restored last night's waiting room onto a copy?` |
| Spend | `Use the audit-cost-efficiency skill. The card-network bill tripled on a show that sold the same number of tickets.` |

**Models**

| You want | Say this |
|----------|----------|
| An agent loop | `Use the audit-ai-agents skill. The door agent can comp a ticket. Check its tools and the way a supervisor stops it.` |
| A model and its fallback | `Use the audit-ai-integration skill. The reply model is pinned. What answers when it times out at the door?` |
| A golden set | `Use the audit-ai-evaluation skill. Last month's transfer threads are the golden set. Check this model change against them.` |
| Model traces and token cost | `Use the audit-ai-observability skill. One transfer answer burned 40,000 tokens. Tie it to the request.` |

**Product.** The agent acts as the product manager. It asks what the user is trying to do, wants evidence and a measure, offers a smaller option, and may answer "not yet" or "no".

| You want | Say this |
|----------|----------|
| A feature questioned before it is built | `Use the shape-feature skill. Open checkout to everyone at once.` |
| An idea reviewed | `Use the shape-feature skill. Should the door agent comp a ticket?` |
| What to build next | `Use the plan-roadmap skill. Plan the summer season.` |
| An existing roadmap checked | `Use the audit-product skill. The roadmap has no outcome for the onsale. Audit it.` |
| Features that already ship, made robust | `Use the audit-completeness skill. The door screen already sells the ticket. Make that screen robust. No new feature.` |

The reply is a brief you approve, cut, or reject. Code waits for that approval. For "open checkout to everyone at once" the brief comes back like this:

| Field | What comes back |
|-------|-----------------|
| User | Box office, during an onsale |
| Problem | The page dies and people get an error |
| Evidence | The last drop, 400 people wrote in |
| First slice | A waiting room that admits 200 people at a time |
| Outcome | The next drop stays up |
| Alternative | Sell the next show from a list |
| Recommendation | Build the smaller slice |

You answer `Approved`, or you cut the slice. The path from that approval through the test, the change, and the evidence record is under Orchestrate.

**Design.** The technical counterpart to product. Before a large change it writes the options, the decision, and the trade-offs into `docs/decisions.md`, then waits.

| You want | Say this |
|----------|----------|
| An ADR before a large change | `Use the record-decision skill. Split checkout into its own service.` |
| A choice between two designs | `Use the record-decision skill. A counter in Postgres, or a separate tally, for the seats that remain?` |
| An application that calls a model | `Use the design-ai-system skill. Design the door agent, the tools it may call, and the threads we grade it on.` |

**Orchestrate.** `deliver-feature`, `fix-bug`, and `change-architecture` order the other skills and stop at their gates.

| You want | Say this |
|----------|----------|
| A feature carried through to evidence | `Use the deliver-feature skill. Add the waiting room.` |
| A bug fixed through the workflow | `Use the fix-bug skill. The waiting room returns 500 when the line is empty.` |
| An architecture change that stays checkable | `Use the change-architecture skill. Split checkout into its own service.` |

Open the project and send:

```text
Use the deliver-feature skill. Checkout falls over when the onsale starts. Add a waiting room.
```

Claude Code, Cursor, and Antigravity take that as `/deliver-feature` plus the sentence. Codex uses `$deliver-feature`. ChatGPT uses `@deliver-feature`.

The agent reads `jig.project.yaml`, follows `shape-feature`, and stops. The reply is a brief in the shape above. Reply with the slice:

```text
Approved. Admit 200 people at a time. Success is the next drop staying up.
```

The agent then:

1. Writes the test for that limit before the implementation.
2. Builds the slice.
3. Reviews the diff and leaves the findings in the reply.
4. Writes `docs/jig-evidence/waiting-room.yaml` and runs `jig evidence` on it.

```bash
./bin/jig evidence docs/jig-evidence/waiting-room.yaml
```

Sample records of that shape are already in this repository. Both pass:

```bash
./bin/jig evidence evals/fixtures/deliver-feature/evidence.yaml
./bin/jig evidence evals/fixtures/debug/evidence.yaml
```

The [first](evals/fixtures/deliver-feature/evidence.yaml) is a delivery. The [second](evals/fixtures/debug/evidence.yaml) is a debug run.

**Git.** Commit, branch, squash, and the pull request draft stay in this repository. Call them with the same prefix as [Try it](#try).

| You want | Cursor, Claude Code, Antigravity | Codex | ChatGPT |
|----------|----------------------------------|-------|---------|
| Commit | `/commit` | `$commit` | `@commit` |
| A branch | `/create-branch` | `$create-branch` | `@create-branch` |
| Squash the last 3 commits | `/squash` the last 3 commits | `$squash` the last 3 commits | `@squash` the last 3 commits |
| A pull request message | `/draft-pr` | `$draft-pr` | `@draft-pr` |

---

<a name="standards"></a>

### &#127760; Standards

Grouped as in [Use](#use). Audits are project, quality, operations, and models.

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
      <td colspan="3"><strong>Build</strong></td>
    </tr>
    <tr>
      <td>1</td>
      <td><a href="./.agents/skills/new-project/SKILL.md"><code>new-project</code></a></td>
      <td>A minimal API, web app, and database, alone or together, and a workflow that runs <code>make check</code>. <a href="./.agents/skills/new-project/references/layout.md">Layout</a>.</td>
    </tr>
    <tr>
      <td>2</td>
      <td><a href="./.agents/skills/write-tests/SKILL.md"><code>write-tests</code></a></td>
      <td>Tests guard one named break in product behaviour, at the cheapest tier that can catch it. <a href="./.agents/skills/audit-tests/references/testing-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>3</td>
      <td><a href="./.agents/skills/debug/SKILL.md"><code>debug</code></a></td>
      <td>A failure is reproduced, narrowed with evidence, fixed at its cause, and guarded by a test that failed first. The agent stops after three ruled-out hypotheses. <a href="./.agents/skills/debug/references/debugging-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>4</td>
      <td><a href="./.agents/skills/refactor/SKILL.md"><code>refactor</code></a></td>
      <td>Code is restructured without changing behaviour: pinned by tests first, moved in small steps, reverted on red, and never mixed with a fix. <a href="./.agents/skills/refactor/references/refactor-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>5</td>
      <td><a href="./.agents/skills/integrate-service/SKILL.md"><code>integrate-service</code></a></td>
      <td>A third-party call is checked against one real sandbox exchange and the official docs for the pinned version. <a href="./.agents/skills/audit-integration/references/service-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>6</td>
      <td><a href="./.agents/skills/upgrade-dependencies/SKILL.md"><code>upgrade-dependencies</code></a></td>
      <td>Packages move to the newest stable releases that install together, one manifest and one major at a time, with changelogs read and a revert on red. <a href="./.agents/skills/audit-dependencies/references/dependency-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Review</strong></td>
    </tr>
    <tr>
      <td>7</td>
      <td><a href="./.agents/skills/review-change/SKILL.md"><code>review-change</code></a></td>
      <td>A diff, branch, or pull request is reviewed against the project's own contracts. Findings are ranked and carry evidence, and the reviewer makes no edit. <a href="./.agents/skills/review-change/references/review-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Audit: project</strong></td>
    </tr>
    <tr>
      <td>8</td>
      <td><a href="./.agents/skills/audit-source-structure/SKILL.md"><code>audit-source-structure</code></a></td>
      <td>Where a module lives: service directories, the Python package, API layers, and the Next.js tree. <a href="./.agents/skills/audit-source-structure/references/source-structure.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>9</td>
      <td><a href="./.agents/skills/audit-restful-api/SKILL.md"><code>audit-restful-api</code></a></td>
      <td>An existing API is audited against the REST standard. <a href="./.agents/skills/audit-restful-api/references/rest-rules.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>10</td>
      <td><a href="./.agents/skills/audit-agent-setup/SKILL.md"><code>audit-agent-setup</code></a></td>
      <td>A project's own agent setup is audited: one <code>AGENTS.md</code>, one skills tree, one verify command. <a href="./.agents/skills/audit-agent-setup/references/agent-setup-rules.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>11</td>
      <td><a href="./.agents/skills/audit-database/SKILL.md"><code>audit-database</code></a></td>
      <td>Postgres for a new project: one database per owner, a constraint for every invariant, and an index only for a measured access path. <a href="./.agents/skills/audit-database/references/database-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>12</td>
      <td><a href="./.agents/skills/audit-secrets/SKILL.md"><code>audit-secrets</code></a></td>
      <td>Secrets are SOPS + age: a schema, in-memory injection, and a separate production store. <a href="./.agents/skills/audit-secrets/references/secrets-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Audit: quality</strong></td>
    </tr>
    <tr>
      <td>13</td>
      <td><a href="./.agents/skills/audit-tests/SKILL.md"><code>audit-tests</code></a></td>
      <td>An existing suite is audited against the testing standard. <a href="./.agents/skills/audit-tests/references/testing-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>14</td>
      <td><a href="./.agents/skills/audit-behavior/SKILL.md"><code>audit-behavior</code></a></td>
      <td>Each outcome the project itself promises is checked with one command or test that can fail. The audit waits before editing. <a href="./.agents/skills/audit-behavior/references/behavior-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>15</td>
      <td><a href="./.agents/skills/audit-security/SKILL.md"><code>audit-security</code></a></td>
      <td>An application's own code is audited for authentication, object-level authorization, input handling, injection, data exposure, and abuse limits. The audit stays local. <a href="./.agents/skills/audit-security/references/security-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>16</td>
      <td><a href="./.agents/skills/audit-web/SKILL.md"><code>audit-web</code></a></td>
      <td>A web app is audited for accessibility, state and data fetching, and performance budgets. <a href="./.agents/skills/audit-web/references/web-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>17</td>
      <td><a href="./.agents/skills/audit-screen/SKILL.md"><code>audit-screen</code></a></td>
      <td>A running feature, page, or component is exercised for API integration, contract mapping, correctness, and look and feel. <a href="./.agents/skills/audit-screen/references/screen-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>18</td>
      <td><a href="./.agents/skills/audit-observability/SKILL.md"><code>audit-observability</code></a></td>
      <td>Structured logs, one error envelope, health and ready checks, and request ids, so debug has evidence. <a href="./.agents/skills/audit-observability/references/observability-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>19</td>
      <td><a href="./.agents/skills/audit-dependencies/SKILL.md"><code>audit-dependencies</code></a></td>
      <td>Every library, dev and test tool, container image, and CI action is checked for staleness, conflicts, advisories, and unused packages. <a href="./.agents/skills/audit-dependencies/references/dependency-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>20</td>
      <td><a href="./.agents/skills/audit-integration/SKILL.md"><code>audit-integration</code></a></td>
      <td>An existing vendor client is audited against that same standard. <a href="./.agents/skills/audit-integration/references/service-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Audit: operations</strong></td>
    </tr>
    <tr>
      <td>21</td>
      <td><a href="./.agents/skills/audit-architecture/SKILL.md"><code>audit-architecture</code></a></td>
      <td>Accepted decisions are compared with the tree and the tests that keep them true, including capacity. <a href="./.agents/skills/audit-architecture/references/architecture-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>22</td>
      <td><a href="./.agents/skills/audit-distributed-systems/SKILL.md"><code>audit-distributed-systems</code></a></td>
      <td>Races, timeouts, duplicate effects, and queue behaviour. Rules apply only when the profile says the project has multiple writers, external calls, or messaging. <a href="./.agents/skills/audit-distributed-systems/references/distributed-systems-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>23</td>
      <td><a href="./.agents/skills/audit-production-readiness/SKILL.md"><code>audit-production-readiness</code></a></td>
      <td>A single ready or not-ready verdict. A critical finding in a cited operational standard makes the service not ready. <a href="./.agents/skills/audit-production-readiness/references/production-readiness-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>24</td>
      <td><a href="./.agents/skills/audit-slo/SKILL.md"><code>audit-slo</code></a></td>
      <td>Availability, latency, and error budgets. A missing objective is high when the service already takes production traffic. <a href="./.agents/skills/audit-slo/references/slo-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>25</td>
      <td><a href="./.agents/skills/audit-deployment/SKILL.md"><code>audit-deployment</code></a></td>
      <td>The release artifact and how to roll it back. An untested rollback is a high finding. <a href="./.agents/skills/audit-deployment/references/deployment-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>26</td>
      <td><a href="./.agents/skills/audit-incident-readiness/SKILL.md"><code>audit-incident-readiness</code></a></td>
      <td>Who is told, where the logs are, and how to stop traffic during an outage. <a href="./.agents/skills/audit-incident-readiness/references/incident-readiness-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>27</td>
      <td><a href="./.agents/skills/audit-backup-recovery/SKILL.md"><code>audit-backup-recovery</code></a></td>
      <td>Backup coverage and a restore that has been run. A missing database restore is critical when the profile has a database. <a href="./.agents/skills/audit-backup-recovery/references/backup-recovery-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>28</td>
      <td><a href="./.agents/skills/audit-cost-efficiency/SKILL.md"><code>audit-cost-efficiency</code></a></td>
      <td>The main infrastructure and operational cost driver. The audit does not require a saving. <a href="./.agents/skills/audit-cost-efficiency/references/cost-efficiency-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Audit: models</strong></td>
    </tr>
    <tr>
      <td>29</td>
      <td><a href="./.agents/skills/audit-ai-agents/SKILL.md"><code>audit-ai-agents</code></a></td>
      <td>Tool scope, time and iteration bounds, interrupt, idempotent side effects, output checks, and traces. Applies when the profile calls a model. <a href="./.agents/skills/audit-ai-agents/references/ai-agents-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>30</td>
      <td><a href="./.agents/skills/audit-ai-integration/SKILL.md"><code>audit-ai-integration</code></a></td>
      <td>The pinned model, the fallback, and retrieval freshness. Retrieval rules apply only when the profile uses retrieval. <a href="./.agents/skills/audit-ai-integration/references/ai-integration-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>31</td>
      <td><a href="./.agents/skills/audit-ai-evaluation/SKILL.md"><code>audit-ai-evaluation</code></a></td>
      <td>A golden set and a regression check for model changes. The project chooses the baseline. The audit does not invent the number. <a href="./.agents/skills/audit-ai-evaluation/references/ai-evaluation-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>32</td>
      <td><a href="./.agents/skills/audit-ai-observability/SKILL.md"><code>audit-ai-observability</code></a></td>
      <td>Traces and token cost for model calls, tied to the request id from the observability standard. The project chooses any budget. <a href="./.agents/skills/audit-ai-observability/references/ai-observability-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Product</strong></td>
    </tr>
    <tr>
      <td>33</td>
      <td><a href="./.agents/skills/shape-feature/SKILL.md"><code>shape-feature</code></a></td>
      <td>An agent questions a feature request as a product manager: user, outcome, evidence, alternatives, and a first slice, then a recommendation before any code. <a href="./.agents/skills/shape-feature/references/product-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>34</td>
      <td><a href="./.agents/skills/plan-roadmap/SKILL.md"><code>plan-roadmap</code></a></td>
      <td>A roadmap of scored bets ordered now, next, and later, each with an outcome measure and evidence. <a href="./.agents/skills/shape-feature/references/product-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>35</td>
      <td><a href="./.agents/skills/audit-product/SKILL.md"><code>audit-product</code></a></td>
      <td>An existing roadmap, backlog, and decision log are audited against that same standard. <a href="./.agents/skills/shape-feature/references/product-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>36</td>
      <td><a href="./.agents/skills/audit-completeness/SKILL.md"><code>audit-completeness</code></a></td>
      <td>Features that already ship are judged for completeness, data integrity, UX friction, and insight. A new capability is out of scope. The audit waits before editing. <a href="./.agents/skills/audit-completeness/references/completeness-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Design</strong></td>
    </tr>
    <tr>
      <td>37</td>
      <td><a href="./.agents/skills/record-decision/SKILL.md"><code>record-decision</code></a></td>
      <td>A technical ADR before a large change: options, decision, and trade-offs in <code>docs/decisions.md</code>, then a wait for approval. <a href="./.agents/skills/record-decision/references/design-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td>38</td>
      <td><a href="./.agents/skills/design-ai-system/SKILL.md"><code>design-ai-system</code></a></td>
      <td>Architecture for a model call, its tools, and the evaluation set. Security rule S11 is cited, not copied. Select the <code>ai-engineering</code> profile. <a href="./.agents/skills/design-ai-system/references/ai-system-contract.md">Standard</a>.</td>
    </tr>
    <tr>
      <td colspan="3"><strong>Orchestrate</strong></td>
    </tr>
    <tr>
      <td>39</td>
      <td><a href="./.agents/skills/deliver-feature/SKILL.md"><code>deliver-feature</code></a></td>
      <td>A feature request is classified, gated, and carried to an evidence record. The workflow cites the product, design, test, and review skills. <a href="./.agents/skills/deliver-feature/references/gates.md">Gates</a>.</td>
    </tr>
    <tr>
      <td>40</td>
      <td><a href="./.agents/skills/fix-bug/SKILL.md"><code>fix-bug</code></a></td>
      <td>A failure is reproduced through the debug skill, guarded by a regression test, and recorded as evidence. The workflow stops at the debug skill's stop conditions. <a href="./.agents/skills/fix-bug/references/gates.md">Gates</a>.</td>
    </tr>
    <tr>
      <td>41</td>
      <td><a href="./.agents/skills/change-architecture/SKILL.md"><code>change-architecture</code></a></td>
      <td>An architecture change records implementation paths and the verification that keeps the decision true, then waits. <a href="./.agents/skills/change-architecture/references/gates.md">Gates</a>.</td>
    </tr>
  </tbody>
</table>

Each standard is a skill: a short procedure plus a contract in `references/`. The app records local facts and exceptions in its own `AGENTS.md` and cites the contract. It does not keep a second copy.

`./bin/jig list` prints the live catalog. Each `evals/<id>.yaml` lists requests that should load that skill and requests that should load a different one. `./bin/jig eval <id> --run` scores the wording.

---

<a name="stack"></a>

### &#9881; Stack

`bin/jig` needs Python 3. `./bin/jig context <dir>` prints which contracts apply.

| Profile | What it covers |
|---------|----------------|
| [`profiles/default.yaml`](profiles/default.yaml) | Python, FastAPI, Next.js, PostgreSQL, Make, and GitHub Actions. `new-project` scaffolds this profile. |
| [`profiles/ai-engineering.yaml`](profiles/ai-engineering.yaml) | An application that calls a model. Extra stack keys: `model` and `retrieval`. |

Point `jig.project.yaml` at one profile. Set a stack value to `none` when that surface is absent. An exception stays in that project's `AGENTS.md`.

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

<a name="context"></a>

### Context

The same files are one graph. A project picks a profile and records decisions. Those select the contracts. Skills carry the procedures, workflows run them, and the run leaves evidence. The long-term goal is to make those links explicit, in the YAML and Markdown already in git. The questions that graph would answer, and the decision to keep it in the files, are in [Engineering context graph](docs/engineering-context-graph.md).

```mermaid
flowchart TD
  project["Project<br/>Shop, Payments, AI Gateway"]
  profiles["Profiles<br/>stack, constraints, maturity"]
  decisions["Decisions<br/>ADRs and exceptions"]
  contracts["Applicable contracts<br/>rules, conditions, severity, dependencies"]
  skills["Skills<br/>execution procedures"]
  workflows["Workflows<br/>stages and gates"]
  evidence["Execution evidence<br/>changes, tests, findings, approvals, outcomes"]

  project --> profiles
  project --> decisions
  profiles --> contracts
  decisions --> contracts
  contracts --> skills
  skills --> workflows
  workflows --> evidence
```

| Layer | Where it lives |
|-------|----------------|
| Project | `jig.project.yaml`, described in [`profiles/schema.md`](profiles/schema.md) |
| Profiles | [`profiles/`](profiles/schema.md): stack and the contracts it selects |
| Decisions | `docs/decisions.md` and `## Exceptions` in the project's `AGENTS.md`, via [`record-decision`](.agents/skills/record-decision/SKILL.md) |
| Applicable contracts | `references/` beside each skill. Severity is in [`profiles/schema.md`](profiles/schema.md) |
| Skills | `.agents/skills/<id>/SKILL.md` and the execution contract in [`jig.yaml`](.agents/skills/new-skill/references/execution-contract.md) |
| Workflows | Gates for [`deliver-feature`](.agents/skills/deliver-feature/references/gates.md), [`fix-bug`](.agents/skills/fix-bug/references/gates.md), and [`change-architecture`](.agents/skills/change-architecture/references/gates.md) |
| Execution evidence | [`docs/jig-evidence/*.yaml`](.agents/skills/new-skill/references/evidence.md), checked by `./bin/jig evidence` |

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
