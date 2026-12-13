# Roadmap

Date: 2026-12-14. Review: 2027-03-14.

Audience: the maintainer, and other people who want this same set of engineering skills on Cursor, Claude Code, Codex, and Antigravity.

Outcome for the first slice: a person clones jig, links it, and a feature request on a linked project writes a checkable evidence record. Read that on the first run of the no-database fixture and one other linked repo after `deliver-feature` lands. No adoption count is assumed.

Reach for scoring is treated as 1. The number of other people is unknown. Impact is toward that evidence record (3 required, 2 high, 1 medium). Confidence and effort are guessed from the code as of this date.

## Now

| Bet | Problem and user | Outcome and measure | Score and guessed inputs | Depends on | Evidence |
|-----|------------------|---------------------|--------------------------|------------|----------|
| Operating model on record | A large change had no accepted decision | `docs/decisions.md` status Accepted | impact 2, confidence 0.8, effort 0.5 day | none | No decision log existed |
| Skill execution contract | Hosts share files, not behavior metadata | `jig check` fails a skill with no valid `jig.yaml` | impact 3, confidence 0.8, effort 1 day | this decision | Frontmatter has no mode; eval is lexical |
| Project profile | Stack defaults read as universal | `jig context` on a project with no database skips PostgreSQL | impact 3, confidence 0.7, effort 1.5 days | execution contract | Scaffold names one stack and no profile file |
| Rule severity | Agents obey a default that does not apply | Every contract rule has mandatory, recommended, conditional, or advisory | impact 3, confidence 0.7, effort 2 days | profile | Rule tables are id and text |
| Evidence check | A matching description is not proof | `jig evidence` accepts one valid record and rejects a broken one | impact 3, confidence 0.6, effort 1 day | execution contract | `eval --run` scores wording |
| Feature delivery | Skills do not say what happens first | `deliver-feature` writes an evidence record and stops for approval | impact 3, confidence 0.4, effort 2 days | profile, evidence | `AGENTS.md` lists independent skills |
| Adoption path | Another person cannot see the profile or the record | README shows the four principles and one request-to-evidence example | impact 2, confidence 0.6, effort 0.5 day | feature delivery | README stops at link commands |

## Next

Each row is one commit after the first slice has produced an evidence record. Scores are guessed: impact 1 or 2, confidence 0.5, effort 1 to 2 days. They depend on the execution contract, the profile, and `deliver-feature`.

| Bet | Problem and user | Outcome and measure |
|-----|------------------|---------------------|
| Bug-fix workflow | A failure has a skill and no ordered gates | `fix-bug` cites `debug` and `write-tests` and writes the same evidence file |
| Architecture workflow | An ADR can be written and then ignored | `change-architecture` requires implementation paths and verification on the ADR |
| Compatibility record | Badges can be read as proof of host behavior | A reference lists what `tests/test_jig.py` covers and marks host behavior unproven |
| Distributed-systems audit | Agents miss retries, races, and duplicate effects | One audit, rules conditional on the profile |
| Test invariants | A suite can pass while a business rule is untested | Testing contract flags missing invariants and assertions that cannot fail |
| Failure and contract tests | Timeouts and published interfaces have no conditional rule | Those rules apply only when the profile has the matching surface |
| Production readiness | Observability is necessary and not the whole release bar | One report: ready or not, with ranked findings |
| Architecture drift | Accepted decisions are not compared with the tree | One audit against ADRs and the profile, including capacity |
| AI engineering profile | Model work has one security rule and no architecture path | `profiles/ai-engineering.yaml` and `design-ai-system` cite S11 |
| Agent execution audit | An agent can hold tools and loops with no bound | `audit-ai-agents` checks scope, bounds, and traces |
| Model and retrieval audit | Routing and retrieval have no contract | One skill covers both |
| AI evaluation audit | A model change has no golden set | The project records its own baseline; jig does not invent the number |
| AI operations audit | Token cost and traces are outside the log contract | One skill cites observability and adds cost |

## Later

Needs evidence. Do not build these on the strength of this roadmap alone.

| Bet | Signal that promotes it |
|-----|-------------------------|
| Team policy, enterprise profiles, quality dashboards, adoption analytics | A second team asks to share one policy across repos |
| An engineering context graph as its own model | `deliver-feature` selects the wrong skill on a real request |
| Live comparison of agents with and without jig | A defect-rate or review-time baseline is chosen |
| A license split | A downstream user cannot ship or embed the CLI under GPL-2.0 |

## Not doing

| Idea | Reason |
|------|--------|
| Move the skill tree under `core/` | `.agents/skills/` is already the one copy hosts load |
| One skill per distributed-systems or production topic | Those topics share a contract. Split only if a skill would pass 500 lines or eval prompts cannot separate it |
| New README badges for host behavior | File install is tested. Host behavior is not |
| Change GPL-2.0 in this sequence | The license already allows other people to use the skills |

## Decisions

Recorded in `docs/decisions.md` on 2026-12-14. The accepted shape is a sibling `jig.yaml`, a project profile, and severity on the existing contracts.
