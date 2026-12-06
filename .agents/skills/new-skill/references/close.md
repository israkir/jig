# Closing a skill

Shared end for skills that record a contract and wait. Cite this file instead of pasting a second copy. The skill still owns its `AGENTS.md` section body.

## Record

Create `CLAUDE.md` containing `@AGENTS.md` only when that file is missing. Add or update the section the skill names. Point at the contract path. Do not paste the contract rules into `AGENTS.md` or a tool-specific file.

## Verify

Run the project's verify command once after the approved edits (`make check`, or the command `AGENTS.md` names). Report the command and what it printed.

The work is unfinished while a failing rule is neither fixed nor recorded under `## Exceptions` in `AGENTS.md`.
