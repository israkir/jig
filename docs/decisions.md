# Decisions

## 2026-12-15: Audit a live screen

Status: Accepted
Reason: A request to exercise a running feature, page, or component — API integration, contract mapping, correctness, and look and feel — had no skill. `audit-web` checks accessibility, fetching, and performance in source. `audit-restful-api` checks the HTTP API. `audit-behavior` checks claims the docs make. `audit-completeness` checks whether a shipped feature finishes its job.
Choice: Add `audit-screen`. It opens the running target, maps the screen to the API contract the project already has, and reports a table. A pass on the live rules requires the running screen. A defect goes to `fix-bug` after approval. A redesign goes to `shape-feature`.

## 2026-12-15: Audit shipped features for completeness

Status: Accepted
Reason: A request to harden features that already ship, and not add a capability, had no skill. `shape-feature` decides whether to build. `audit-product` checks the plan. `audit-behavior` checks claims the project wrote. `audit-web` checks accessibility, fetching, and performance.
Choice: Add `audit-completeness`. It reports a table and waits. A finding that adds a capability is handed to `shape-feature`. A separate chart standard stays deferred until a finding cannot be stated as completeness, data, integrity, friction, or insight.
