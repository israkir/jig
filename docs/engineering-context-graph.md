# Engineering context graph

This page records the long-term goal. The current goal stays the one in `AGENTS.md`: a linked project turns one feature request into a checkable evidence record. This goal is the next shape of that record. The pieces already exist as files. The work, when it is promoted, is to connect them with explicit references.

## Problem

A maintainer, or an agent working in a linked project, can read each file. Following one file stops short of why a rule applies, which workflow depends on a decision, or which approval a later change puts in doubt. `./bin/jig context <dir>` prints which contracts apply and which are skipped. The reason a single rule is mandatory, and the decision or approval a later change might disturb, are still reconstructed by hand.

Evidence for this gap is the architectural review of 14 December 2026, which the maintainer adopted as the intention. This repository has no counted defect log and no skill-failure rate. Until one of the questions below fails on a real project in a way that can be counted, the bet stays in `later` and needs evidence.

## Outcome

Unset. A feature with no measure is not ready to build. The outcome, when the maintainer sets it, is one measurable change: a person or an agent answers one named question by following references, with a count of questions answered without reconstructing the links by hand, and the date that count is read. Reach, impact, confidence, and effort are unset. No score is invented here.

The signal that promotes this bet is a maintainer asking one of the questions below about a linked project and finding that the files cannot answer it.

## The graph

Projects such as Shop, Payments, and AI Gateway sit at the top. Each one selects a profile and records its own decisions. The profile and those decisions select the contracts that apply. Skills carry the procedures. Workflows run the skills through stages and gates. The run leaves evidence: the change, the tests, the findings, the approval, and the outcome.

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

## Where each node lives today

| Node | Today | Reference still missing |
|------|--------|-------------------------|
| Project | `jig.project.yaml`: `name`, `profile`, `stack`, `skip`, `constraints`. The shape is [`profiles/schema.md`](../profiles/schema.md). | A project file does not list the decisions or evidence that belong to it. |
| Profiles | [`profiles/<id>.yaml`](../profiles/default.yaml): `stack` and `contracts`, with `when` on a stack key. | Maturity has no field. Constraints live on the project file (`constraints.security: high`), not on the profile. |
| Decisions | A project records an ADR in `docs/decisions.md` and an exception under `## Exceptions` in its `AGENTS.md`. This repository's log is [`docs/decisions.md`](decisions.md). | An ADR does not name the workflows or contracts that depend on it. |
| Applicable contracts | Numbered rules in `references/` beside each skill. Severity is `mandatory`, `recommended`, `conditional`, or `advisory`. A profile selects the skill. `when` is the condition. | Rules cite other contracts in prose. There is no dependency field from one rule to another. |
| Skills | `.agents/skills/<id>/SKILL.md` is the procedure. [`jig.yaml`](../.agents/skills/new-skill/references/execution-contract.md) is the execution contract: mode, whether it writes, whether it waits, inputs, outputs. | A skill does not point at the evidence records of its runs. |
| Workflows | Gates on [`deliver-feature`](../.agents/skills/deliver-feature/references/gates.md), [`fix-bug`](../.agents/skills/fix-bug/references/gates.md), and [`change-architecture`](../.agents/skills/change-architecture/references/gates.md). Each gate names the next skill and the evidence file. | A workflow does not point at the ADR it is carrying out. |
| Execution evidence | [`docs/jig-evidence/<slug>.yaml`](../.agents/skills/new-skill/references/evidence.md): `skill`, `mode`, `rules`, `files`, `commands`, `approval` (`pending`, `approved`, `rejected`). `./bin/jig evidence <file>` checks the file. | The record does not name the coding agent, the project, the decision, or a defect the rules produced. `approval` does not point at a later change that might invalidate it. |

## Questions the links would answer

Each question is a path through the graph. None of these paths is complete today.

| Question | Path |
|----------|------|
| Why is this security rule mandatory for this project? | Project → profile stack and `constraints` → contract `when` and rule severity. |
| Which workflows depend on this architecture decision? | ADR → workflows whose gates require that decision (`change-architecture` C1–C2, `deliver-feature` F3). |
| Which changes might invalidate an existing approval? | Approved evidence → `files` and `rules` → a later change that touches those paths. |
| Which projects are affected by a change in a standard? | Changed rule → profiles whose `contracts` include that skill → project files whose `profile` selects it and whose `skip` does not drop it. |
| Which rules repeatedly generate defects? | Rule id → evidence whose findings name that rule. |
| Which skills have the highest failure rate across coding agents? | Skill → evidence `approval: rejected` or a failed command, grouped by the agent that ran it. |

The cross-project question needs each project's `jig.project.yaml` in reach. This repository holds the standards. Each linked project holds its own project file. The first form answers the question in the project that is open, and across projects where those files can be read. A central registry of projects is a separate bet.

## Store

The first form is the files that are already version-controlled. A reference is an id in YAML or a path in Markdown: a project names its profile, a profile names contract ids, a workflow names skill ids, an evidence record names the skill, the rule ids, and the files. An agent follows those ids. `./bin/jig context` and `./bin/jig evidence` stay the checks. New references extend those files.

A reference that lags the file it names can send an agent to the wrong contract. When references are added, they belong under the same `./bin/jig check` that already rejects a skill citing a missing rule.

| Option | Why it is here |
|--------|----------------|
| Do nothing | The files stay as they are. A person reconstructs the links. This is the current state, and it remains correct until the promotion signal appears. |
| Explicit references in the YAML and Markdown already in git | Accepted on 2026-12-14 as the store for the first form, when the bet is promoted. It is the smallest change that lets someone follow a link. The cost is keeping the references true when a rule, a skill, or a profile changes. |
| Neo4j or another graph database | Rejected on 2026-12-14. The standards agents read are the files. A second database would drift from them, and it adds a service this repository does not run. |

## First slice, deferred

When the bet is promoted, the first slice is one question on one linked project: why one named security rule is mandatory there. The acceptance example is: given that project and that rule id, following the references states the profile, the stack or constraint, and the severity, and `./bin/jig context` still agrees. Everything else on this page stays deferred. The signal that brings the next question back is that the first answer was used again on a second rule or a second project.

## Non-goals

- A graph database, a query service, or a dashboard of failure rates.
- A maturity field, an agent id on evidence, or a defect count, until a project records that fact.
- An inventory, in this repository, of every linked project.
- Changing how a skill runs today. References are added to the files the skills already read and write.

## Open, owned by the maintainer

- The outcome number and the date it is read.
- The time horizon and the capacity that would move this from `later` to `now`.

Review when a linked project hits the promotion signal, or when the maintainer sets the measure.
