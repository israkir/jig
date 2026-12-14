# Completeness standard

This file is the standard for judging features that already ship. A project cites it from `AGENTS.md`. The audit hardens those features. It does not add a capability.

| Id | Severity | Rule |
|----|----------|------|
| C1 | mandatory | List only features a person can use today: a screen, a command, or a flow the README, the command list, or the routes already name. A capability that is not in the product is neither a finding nor a proposed change. |
| C2 | mandatory | For each feature, name the user and the purpose from the project's own words: the Goal line in `AGENTS.md`, the README, the in-product copy, or the decision log. A purpose the project did not write is a question for the user, not a finding. |
| C3 | mandatory | Judge completeness inside the job the feature already claims: empty, error, partial, and edge data, and the last step that finishes that job. A missing step inside the job is a finding. A step that starts a new job is not. |
| C4 | mandatory | Judge data and integrity: labels, units, freshness, missing values, and the same fact agreeing across the table, the chart, the export, and the next screen that shows it. |
| C5 | mandatory | Judge UX friction: labels, loading, empty, and error states, and how many steps the job takes. A shorter path is in scope only when it stays inside the same feature. |
| C6 | mandatory | Judge insight: a chart, visualization, or infographic answers the decision the feature exists for. A chart that does not change that decision is a finding. A chart for a question the feature does not already ask is not. |
| C7 | mandatory | Report feature, purpose, lens, evidence, and proposed hardening. Lens is completeness, data, integrity, UX, or insight. Wait before any edit. Remove a proposed hardening that adds a capability and hand it to the shape-feature skill as a brief. After approval, a defect goes to `fix-bug`, and a change in behaviour goes to `deliver-feature`. |

## Evidence

C1: the screen, command, or flow, and where it was named. C2: the file or copy the user and purpose were taken from, or the question asked. C3: the missing step inside the existing job, or the pass. C4: the fact and each place it appears, including a disagreement. C5: the states and the step count. C6: the decision the existing chart answers, or the finding that it does not. C7: the table, the wait before edits, and the skill named when a row is removed or approved.
