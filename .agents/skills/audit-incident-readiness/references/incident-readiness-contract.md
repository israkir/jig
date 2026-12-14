# Incident readiness standard

This file is the standard for responding to an outage. A project cites it from `AGENTS.md`. How logs are shaped stays in `../../audit-observability/references/observability-contract.md`. Do not copy that contract.

| Id | Severity | Rule |
|----|----------|------|
| N1 | recommended | An incident note names who is told and how to reach them. A missing note is a high finding. |
| N2 | recommended | The note names where the logs for this service are. A missing location is a high finding. |
| N3 | recommended | The note names how to stop traffic or shed load. A missing stop is a high finding. |
| N4 | recommended | The note names who declares the outage over and where the write-up is kept. A missing close is a medium finding. |

## Evidence

N1: who is told and how. N2: where the logs are. N3: how traffic is stopped. N4: who closes the outage and where the write-up is kept.
