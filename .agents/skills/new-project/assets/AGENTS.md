# {{title}}

Surfaces: {{surfaces}}.

## Commands

`make help` lists every target.

| Task | Command |
|------|---------|
| Install | `make install` |
| Verify everything | `make check` |
| Run | See the quick start in `make help` |

## Verify

Run `make check` after every change and before you say the work is done. Report what it printed. A failing check is fixed or reported, never skipped.

## Conventions

- Extend the code that exists. Do not add a parallel stack.
- Read a file before you change it. Keep a change to what was asked.
- Record a deferral or workaround under Exceptions as `<what>: <reason>, review <date>`. A workaround starts with `WORKAROUND` and names the real fix.
- Record a dated product or design decision in `docs/decisions.md`.
- A failure is reproduced and fixed at its cause, with a test that failed first. A change is reviewed against the contracts this file cites.

## Skills

Name the skill in your plan and read it before the work. Take the first row that fits.

| Situation | Skill |
|-----------|-------|
| Start a project, or add an API, web app, database, or secrets | `new-project` |
| Deliver a feature through to a verified change | `deliver-feature` |
| Question whether a feature should be built | `shape-feature` |
| Harden features that already ship, without adding one | `audit-completeness` |
| What to build next | `plan-roadmap` |
| Change the architecture and keep the decision verifiable | `change-architecture` |
| Record an ADR or choose between designs | `record-decision` |
| Design an application that calls a model | `design-ai-system` |
| A failure, a failing test, a crash, or wrong behaviour | `fix-bug` |
| Restructure code and keep its behaviour | `refactor` |
| Add or change a test | `write-tests` |
| Whether the program does what it claims | `audit-behavior` |
| Call a vendor API, SDK, or webhook | `integrate-service` |
| Add, upgrade, or remove a package | `upgrade-dependencies` |
| A change is ready to merge | `review-change` |
| Audit a live feature, page, or component | `audit-screen` |
| Check the project against a standard | the `audit-*` skill for that subject |

An audit reports a table and waits. Edit only the rows the user approves. Linked skills are in `.agents/skills`.

## Rules

1. Secrets stay out of source. The starter database password is only for the loopback container.
2. Commit and push only when asked.

## Exceptions

None.
