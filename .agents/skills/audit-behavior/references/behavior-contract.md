# Behaviour standard

This file is the standard for checking that a program delivers the outcomes it states. A project cites it from `AGENTS.md`. The audit records the project's claims. It does not invent them.

| Id | Severity | Rule |
|----|----------|------|
| B1 | mandatory | Take claims only from the project's own words: the README, the command help or command list, and the Goal line in `AGENTS.md`. A claim the project did not write is neither a finding nor a pass. |
| B2 | mandatory | Each claim names one outcome a person can observe: an exit status, a file in a stated place, a response body, or a restored path. A claim with no observable outcome is a fail. |
| B3 | mandatory | For each claim, run the cheapest check that fails when the outcome is absent. Prefer a test the project already has. Otherwise run one command against a disposable copy. Do not use the user's live home, production data, or real credentials. Record the command and the output. |
| B4 | mandatory | Report claim, check, result, and evidence. Result is pass, fail, or unproven. Wait before any edit. After approval, a fail is handed to `fix-bug`, and a claim with no check is handed to `write-tests`. |
| B5 | recommended | The check calls the program the user runs: the command, the route, or the screen. It does not replace the program's own code with a mock. |

## Evidence

B1: the file or help text each claim was copied from. B2: the observable outcome for each claim, or the fail when a claim has none. B3: the command or test and the output, and the disposable copy when one was used. B4: the result table and the wait before edits. B5: the public command, route, or screen the check called.
