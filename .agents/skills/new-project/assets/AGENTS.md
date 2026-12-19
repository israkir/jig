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

{{working_agreement}}

## Conventions

- Extend the code that exists. Do not add a parallel stack.
- Record a deferral or workaround under Exceptions as `<what>: <reason>, review <date>`. A workaround starts with `WORKAROUND` and names the real fix.
- A failure is reproduced and fixed at its cause, with a test that failed first.

## Rules

1. Secrets stay out of source. The starter database password is only for the loopback container.

## Exceptions

None.
