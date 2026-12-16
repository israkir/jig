# Decisions

## 2026-12-16: Install with `npx skills`

Status: Accepted
Why now: a new user had to clone this repository, have Python, and learn `jig link`. `jig link <project>` wrote links to one person's checkout, so they broke for everyone else who cloned the project.

| Option | Gains | Costs and risks | Can we go back? |
|--------|-------|-----------------|-----------------|
| Keep `jig link` | No new dependency | The problems above | |
| A plugin per agent | Official channels | One package per agent. Names become `/jig:fix-bug` in Claude Code, and its updates are off by default | Yes |
| `npx skills` | One command, no clone, team installs are real files | Needs Node 22.20, sends anonymous usage data, and is a third party's tool | Yes, the skill folders do not change |

Choice: `npx skills add israkir/jig` is the way in. `jig link` stays for work on the skills and only links this machine. `metadata.internal` replaces `metadata.distribute`, because the installer reads it.
Retired skills: the installer compares what it installed with this repository. An update offers to remove what is gone, `--prune` does it in a project, and `remove israkir/jig` followed by `add` does it in a script. So jig keeps no list of retired names and ships no cleanup tool.
Gets harder: a machine-wide update with `-y` keeps retired skills, so the README gives the reinstall command.
Deferred: plugins, until people ask to install from an agent's own catalogue.
Holds as long as: `jig check` rejects frontmatter that a strict YAML parser would reject, since the installer skips such a skill.

## 2026-12-16: Fewer skills, and no process records

Status: Accepted
Why now: 46 skills overlapped, so agents and people had to guess between neighbours. Each also carried a `jig.yaml`, a profile, and an evidence record that no agent loads by itself. Frequent jobs, such as checking another agent's work, tracing a wrong figure, making something faster, and reading a production alert, had no skill.
Choice: 31 distributed skills and two for this repository. Merge what answers the same request: the four `audit-ai-*` skills, features with behaviour, and release with backup, incident, objectives, and cost. Add `verify-delivery`, `audit-data`, `improve-performance`, and `investigate-production`. Remove profiles, execution contracts, evidence records, and the context graph. A skill looks at the repository instead of reading a profile.
Gets harder: a narrow audit, such as backups only, is now one part of a larger skill, so the request has to name it.
Holds as long as: `jig check` limits the size of the list, and `jig eval` picks the right skill.

## 2026-12-16: Test routing with a model

Status: Accepted
Why now: the old test compared the words of a prompt with the words of a description. The prompts were written to match, so it always passed.
Choice: prompts as people type them, sent to a model in one call, run by a person after a change. CI keeps the free checks, so it needs no key.
Gets harder: routing is not checked on every push.

## 2026-12-16: Approve once, and let the project's rules win

Status: Accepted
Why now: one feature could stop for a brief, then a design, then a plan that had already been approved. Standards also overruled working conventions in existing projects, and some rules contradicted each other, such as sessions in the REST and security standards.
Choice: one combined approval, and none when the user has already approved a plan. A project's own written standard comes first. Each rule id is unique, and one standard owns each subject.

## 2026-12-15: Audit a live screen

Status: Accepted. `audit-behavior` and `audit-completeness` are now `audit-features`.
Reason: A request to exercise a running feature, page, or component — API integration, contract mapping, correctness, and look and feel — had no skill. `audit-web` checks accessibility, fetching, and performance in source. `audit-restful-api` checks the HTTP API. `audit-behavior` checks claims the docs make. `audit-completeness` checks whether a shipped feature finishes its job.
Choice: Add `audit-screen`. It opens the running target, maps the screen to the API contract the project already has, and reports a table. A pass on the live rules requires the running screen. A defect goes to `fix-bug` after approval. A redesign goes to `shape-feature`.

## 2026-12-15: Audit shipped features for completeness

Status: Superseded by `audit-features` on 2026-12-16
Reason: A request to harden features that already ship, and not add a capability, had no skill. `shape-feature` decides whether to build. `audit-product` checks the plan. `audit-behavior` checks claims the project wrote. `audit-web` checks accessibility, fetching, and performance.
Choice: Add `audit-completeness`. It reports a table and waits. A finding that adds a capability is handed to `shape-feature`. A separate chart standard stays deferred until a finding cannot be stated as completeness, data, integrity, friction, or insight.
