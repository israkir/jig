# Decisions

## 2026-12-14: Agent operating model

Status: Accepted

Force: Skills are independent entry points. Stack defaults read as universal rules, so another project with the same engineering skills still has to fork jig or ignore a contract. Lexical eval checks prompt wording, not whether work left evidence.

Status quo: Procedures live in `.agents/skills/<id>/SKILL.md`. Contracts live in `references/` next to the skill. `bin/jig` checks names, citations, rule ids, and eval files. Frontmatter is a fixed key set (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`, `disable-model-invocation`). There is no project profile, no rule severity, and no workflow that orders product, design, build, and review. `jig check` validates this clone only.

Options:

| Option | Benefits | Costs and risks | Reversible? |
|--------|----------|-----------------|-------------|
| Keep status quo | No new files. Hosts keep reading frontmatter only. | Another stack treats PostgreSQL, the source tree, and Make as mandatory. Nothing records that an agent followed a gate. | n/a |
| Relocate standards under `core/` and generate host adapters | Matches a green-field layout. | Copies or splits the one skill tree. Hosts already load `.agents/skills/`. | Hard: every link and citation moves. |
| Sibling execution file, project profile, and severity on the existing contracts | One procedure tree stays. Host frontmatter stays portable. A project selects which contracts apply. Workflows cite skills instead of copying them. | Every skill gains a `jig.yaml`. Every contract rule gains a severity. Agents must be told to read both. | Yes: delete `jig.yaml`, `profiles/`, and the severity column. |

Decision: Sibling execution file, project profile, and severity on the existing contracts. The trade-off accepted is more files next to the current tree, so hosts keep their own frontmatter and another stack does not fork jig.

Consequences: easier: `jig check` can reject a skill with no execution contract, and `jig context` can skip contracts a profile does not select; harder: a new skill is incomplete until `jig.yaml` exists, and a contract edit must name a severity; deferred: moving the tree into `core/` (signal: a host cannot read `.agents/skills/`); one skill per review topic that already shares a contract (signal: a `SKILL.md` would pass 500 lines, or eval prompts cannot separate two modes); a license change (signal: a downstream user cannot ship the CLI under GPL-2.0); a live multi-agent defect comparison (signal: a baseline metric is chosen).

First slice: record this decision and the roadmap, then check a `jig.yaml` execution contract on every skill.

Implementation:

- `bin/jig`
- `.agents/skills/`
- `profiles/`

Verification:

- `./bin/jig check`
- `python3 -m unittest discover tests`

Risks needing the user: none. The audience is people who want these skills, including projects that are not the default Python, Next.js, and PostgreSQL scaffold. GPL-2.0 stays.
