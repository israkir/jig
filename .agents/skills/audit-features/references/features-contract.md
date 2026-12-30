# Shipped features standard

Does each feature that ships do what it says, and finish the job it was built for? This hardens what exists. It adds nothing new.

| Id | Severity | Rule |
|----|----------|------|
| FEA1 | mandatory | Judge only what a person can use today: a screen, command, or flow. Something the product does not have is not a finding. |
| FEA2 | mandatory | Take the user, the purpose, and every claim from the project's own words: README, help text, product copy, docs, decisions. A purpose nobody wrote is a question for the owner. |
| FEA3 | mandatory | Each claim gets the cheapest check that fails when the outcome is absent, run against the real command, route, or screen on local or disposable data. Result is pass, fail, or unproven. A claim with no observable outcome is a fail. |
| FEA4 | mandatory | The job can be finished. Empty, partial, error, and edge cases are handled, and the last step confirms the result. |
| FEA5 | mandatory | The same fact has the same value, unit, and time wherever it appears: table, chart, export, next screen. A missing value says why. |
| FEA6 | mandatory | The path is short. Extra steps, unclear labels, duplicate panels, and two names for one concept are findings. Removing or merging is a valid fix, and often the best one. |
| FEA7 | mandatory | A chart, score, or insight answers the question the feature exists for, and a reader could act on it. One that changes no decision is a finding. |
| FEA8 | mandatory | A fix stays inside the feature. One that adds a capability leaves the report and goes to the shape-feature skill. |
| FEA9 | mandatory | The figures are right, and not only the same everywhere. Take the few the user decides by, recompute each from its inputs by hand or with a separate query, and include one ordinary case and one that is hard: a gap, a zero, the largest, or the newest. A difference is a finding with both values. A figure whose inputs cannot be reached is unproven. |
| FEA10 | mandatory | The job is easy to do. Walk it as the user in FEA2 would, against VIS24 and VIS25 in `../../improve-design/references/visual-contract.md`: each need has a part that serves it, each action shows what it did, and a costly mistake is hard to make. Each point where that user would hesitate, go wrong, or give up is a finding that names what it costs them. |

## Evidence

FEA1: where the feature is reached. FEA2: the quoted source of the purpose. FEA3: the command or click and its output. FEA4: the state that breaks. FEA5: each place and its value. FEA6: the step count or the duplicate. FEA7: the decision it informs. FEA8: the item handed over. FEA9: the inputs, the recomputed value, and the shown value. FEA10: the steps walked and the point where the user stops.
