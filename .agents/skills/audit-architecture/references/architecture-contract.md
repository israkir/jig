# Architecture standard

Does the code still match the decisions, are the boundaries real, and does it behave under concurrency and failure? Read the recorded decisions first, in a log, the docs, or the commit history. A missing log is not a finding. A rule that does not fit the system (one process, no queue) is not applicable, and the report says why.

| Id | Severity | Rule |
|----|----------|------|
| ARC1 | mandatory | Each accepted decision is still true in the tree, or is marked superseded. |
| ARC2 | recommended | A decision that matters has a check that fails when it is broken: a test, a lint rule, an import boundary. |
| ARC3 | mandatory | Each fact has one owner that writes it. Others read through the owner's contract, not its tables. The same rule computed in two places is a finding. |
| ARC4 | mandatory | Dependencies point one way. A cycle, a layer that is skipped, and a product that needs a change in several repositories for one new case are findings, each shown with a real example. |
| ARC5 | recommended | Complexity earns its place. An abstraction with one user, a service that could be a module, and a path nothing calls are findings with a proposed removal. |
| ARC6 | conditional | With concurrent writers, a shared invariant is held by a constraint, a transaction, or a lock, and a test runs two callers together. |
| ARC7 | conditional | A call to another service has a timeout. A retry is bounded, backs off, and repeats only what is safe to repeat. What the user sees when the call fails is a decision, not an accident. |
| ARC8 | conditional | A repeated request or message has one effect, keyed by an id the caller already carries. |
| ARC9 | conditional | A queue or scheduled job states its ordering, where failures go, what a second delivery does, and what stops one bad item from blocking the rest. |
| ARC10 | conditional | Where a reader can see an old value, the bound is stated and the reader can tell. |
| ARC11 | recommended | A capacity claim has a measurement and names the first limit that will be hit. |

## Evidence

ARC1 and ARC2: the decision, the path, and the check. ARC3: the writers of one fact. ARC4: the import or the change that crossed the boundary. ARC5: the search that found one user or none. ARC6: the constraint and the two-caller test. ARC7: the timeout and the failure branch. ARC8: the key. ARC9: the job and its failure path. ARC10: the stated bound. ARC11: the measurement.
