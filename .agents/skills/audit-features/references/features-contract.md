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

## Evidence

FEA1: where the feature is reached. FEA2: the quoted source of the purpose. FEA3: the command or click and its output. FEA4: the state that breaks. FEA5: each place and its value. FEA6: the step count or the duplicate. FEA7: the decision it informs. FEA8: the item handed over.
