# Cost standard

This file is the standard for infrastructure and operational cost. A project cites it from `AGENTS.md`. Token cost of model calls stays in `../../audit-ai-observability/references/ai-observability-contract.md`. Do not copy that contract. The audit names the driver. It does not require a saving and it does not set a price.

| Id | Severity | Rule |
|----|----------|------|
| Z1 | advisory | The main driver of infrastructure and operational cost is named. |
| Z2 | recommended | A recurring cost nobody can explain, such as an idle resource or an environment with no owner, is a medium finding. |
| Z3 | advisory | The unit the project uses, such as a request, a seat, or a tenant, is named. |

## Evidence

Z1: the named cost driver, or its absence as advice. Z2: an unexplained recurring cost, or the statement that none was found. Z3: the named unit, or its absence as advice.
