# Architecture-change gates

This file orders an architecture change. The design contract stays in `../../record-decision/references/design-contract.md`.

| Id | Severity | Rule |
|----|----------|------|
| C1 | mandatory | Follow the record-decision skill. The ADR names implementation paths and the verification that fails when the decision is broken. |
| C2 | mandatory | Stop while the ADR status is `Proposed`. Application code waits for acceptance. |
| C3 | mandatory | After acceptance, edits stay inside the paths the ADR names. A path outside that list is a new decision. |
| C4 | mandatory | Run the verification named in the ADR and write the evidence record. `approval` stays `pending` until the ADR is accepted and the verification has passed. |

## Evidence

C1: the ADR, including Implementation and Verification. C2: the stop before code. C3: the diff limited to the named paths. C4: the command output and the evidence file.
