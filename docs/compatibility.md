# Agent compatibility

Same skill files are not the same behaviour. This page records what the test suite actually checks.

## Tested

`tests/test_jig.py` checks the catalog and the install path.

| Capability | What the test shows |
|------------|---------------------|
| Skill files | `jig check` agrees names, contracts, evals, versions, and profiles. |
| Link | `link` is idempotent, accepts a nested destination, and a dry run writes nothing. |
| Doctor | A removed link is reported, and `link` again heals it. |
| Unlink | Only links and copies that point into jig are removed. |
| Evidence and context | `jig evidence` and `jig context` accept the fixtures in `evals/fixtures/`. |

Linking installs one tree for Cursor, Claude Code, Codex, and Antigravity. That is file install. It is what `link`, `doctor`, and `unlink` prove.

## Unproven

No test in this repository runs Cursor, Claude Code, Codex, or Antigravity. These are unproven until a person runs them and records the result:

| Capability | Status |
|------------|--------|
| Skill discovery by the host | Unproven |
| Explicit invocation | Unproven |
| The host loading `references/` | Unproven |
| Approval before a mutating skill | Unproven |
| Subagent orchestration | Unproven |
| A live agent following an eval prompt | Unproven |

Do not describe an unproven row as supported. `jig eval --run` scores prompt wording. It does not run an agent.
