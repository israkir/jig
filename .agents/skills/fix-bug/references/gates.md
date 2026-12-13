# Bug-fix gates

This file says when a failure uses the debug skill and when the work stops. The debugging contract stays in `../../debug/references/debugging-contract.md`.

| Id | Severity | Rule |
|----|----------|------|
| B1 | mandatory | Follow the debug skill. Reproduce the failure and record expected against actual before any edit. |
| B2 | mandatory | Stop when that skill's stop conditions are met. A workaround is labelled and waits for approval. |
| B3 | mandatory | The regression test follows `write-tests` and fails for the reason the reproduction shows before the fix. |
| B4 | mandatory | Write `docs/jig-evidence/<slug>.yaml` naming `fix-bug`, the rules considered, the files, the commands, and the approval. |

## Evidence

B1: the reproduction output. B2: the stop, or the labelled workaround. B3: the test that failed first. B4: the evidence file and the `jig evidence` output.
