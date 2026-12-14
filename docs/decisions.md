# Decisions

## 2026-12-15: Audit shipped features for completeness

Status: Accepted
Reason: A request to harden features that already ship, and not add a capability, had no skill. `shape-feature` decides whether to build. `audit-product` checks the plan. `audit-behavior` checks claims the project wrote. `audit-web` checks accessibility, fetching, and performance.
Choice: Add `audit-completeness`. It reports a table and waits. A finding that adds a capability is handed to `shape-feature`. A separate chart standard stays deferred until a finding cannot be stated as completeness, data, integrity, friction, or insight.
