# Architecture drift standard

This file is the standard for telling whether the code still matches accepted decisions and whether capacity has been thought about. A project cites it from `AGENTS.md`. How to write a decision stays in `../../record-decision/references/design-contract.md`.

| Id | Severity | Rule |
|----|----------|------|
| H1 | mandatory | Each accepted ADR's implementation paths exist in the tree, or the ADR is marked superseded. A path that is gone is a finding. |
| H2 | mandatory | The verification named on an accepted ADR exists and is runnable. A decision with no check is a finding. |
| H3 | recommended | A hot path names its bottleneck and the load it was measured at. A capacity claim with no measurement is a finding. |
| H4 | conditional | When `writers` is `multi` or `calls` is `external`, the profile or an accepted ADR names the scaling limit the design assumes. A missing limit is a finding. |

## Evidence

H1: the ADR paths and the directories. H2: the named test or command. H3: the measurement, or the claim that has none. H4: the named limit, when `writers` is `multi` or `calls` is `external`.
