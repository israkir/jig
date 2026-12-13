# Refactoring standard

This file is the standard an agent follows when it changes the structure of code without changing what the code does. A project cites it from `AGENTS.md` and records only its own verify command and any area it asks agents not to refactor.

Where code belongs follows `../../audit-source-structure/references/source-structure.md`. Tests follow `../../audit-tests/references/testing-contract.md`. This file does not repeat either.

Behaviour is what a caller can observe: return values, errors, side effects, ordering, public names, routes, schemas, messages, and config keys. A refactor changes none of them.

| Id | Severity | Rule |
|----|----------|------|
| F1 | mandatory | Name the goal in one line and the smell it removes (duplication, a long function, a wrong layer, a confusing name, a dead path). A refactor with no stated goal is not started. The scope is a list of files and does not grow without telling the user. |
| F2 | mandatory | Behaviour is pinned before the first edit. Run the project's verify command and record that it is green. Where the code under change has no test that would fail if its behaviour changed, write a characterization test first that records today's real output, following `../../write-tests/SKILL.md`. Red before you start means stop and use the debug skill. |
| F3 | mandatory | A refactor changes structure only. A bug fix, a feature, a dependency upgrade, a formatting sweep, and a rename of a public name are separate changes. A bug found on the way is reported, not fixed in the same change. |
| F4 | mandatory | Work in small steps, each one a named move (extract function, move to the right layer, rename, inline, replace a conditional, remove dead code). After each step run the fastest check that covers it, and run the verify command at the end of each group of steps. A step that turns a check red is reverted, not patched forward. |
| F5 | mandatory | A test that must change is a stop sign. If a test fails after a move, the move changed behaviour, so revert it. The one exception is a test of an internal detail the refactor removes; say so, show that the observable behaviour it covered is still covered by another test, and get the user's approval. Never loosen, skip, or delete a test to get green. |
| F6 | mandatory | The result lives in the project's own structure and naming. Read `AGENTS.md` and the contracts it cites, and place code where the structure standard says. A refactor that leaves the code in a shape the project's standards reject is not done. |
| F7 | mandatory | Public contracts are frozen unless the user asks for a change. A changed route, schema, exported name, message, or config key is a contract change with its own migration, outside this skill. A rename of a private name is in scope. |
| F8 | mandatory | Remove dead code only with evidence it is unreachable: no references from source, tests, config, or generated files, and no dynamic lookup of its name. A suspected but unproven dead path is left and listed. |
| F9 | mandatory | Do not refactor what is not under test and cannot be pinned, such as generated files, vendored code, or code that depends on live production state. Say so and leave it. |
| F10 | mandatory | Each step group is a reviewable unit. The change reads as a sequence of moves, and a reviewer can check each one is behaviour-preserving without running the code. Performance is not claimed without a measurement before and after. |
| F11 | mandatory | Bound the work. After two reverted steps in a row, or when the scope has to grow, stop and report what was tried and what you need. Do not rewrite a module to get unstuck. |
| F12 | mandatory | Report: the goal, the scope, the characterization tests added, the moves in order, the verify result before and after, what was left alone and why, and any bug or product question found on the way. State "behaviour unchanged" only with the green run to back it. |

## Evidence

F1: the goal line and the file list. F2: the green run before the first edit, and the characterization test with its recorded value. F3: a diff with no behaviour change. F4: the move list and the check after each. F5: no test file changed, or the approved exception. F6: the placement against the structure standard. F7: the public names before and after. F8: the search for references. F9: the list of left-alone files. F10: the step list. F11: the stop report. F12: the report.

A change of only whitespace, comments, or import order skips F2, F4, and F10 and keeps F3, F5, and F12.
