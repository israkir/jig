---
name: audit-service
description: Audits an existing third-party integration against the service standard, including the pinned version, a real request and response, and webhook handling. Use when the user asks to check or audit a vendor client, SDK, or webhook.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.0"
  category: dev
  tags: audit,integration,http,sdk,webhooks
---

# Audit a third-party service

The standard is `references/service-contract.md`. Read it before judging a client. Audit the project against it. Do not redesign the project. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

Credentials follow `../audit-secrets/references/secrets-contract.md`. Do not decrypt the store, and do not print a secret value.

## Inventory

Locate each vendor client, its manifest pin, webhook handlers, recorded fixtures, and any docs URL already in `AGENTS.md`.

```text
api_key|secret|webhook|signature|idempoten
base_url|sandbox|live
timeout|retry|backoff
```

Open the official reference for the pinned version and compare the client to it. A recorded fixture is evidence for I2 and I3. A missing fixture is a failing I2; the proposed change is to capture one real sandbox exchange. Do not send that call until the user approves the row. Production is never the target.

Build this table and stop. Wait for approval before editing.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Use the rule ids from the reference. One table per vendor product. A rule that passes still gets a row, with its evidence. Evidence for I5 names the secrets section and prints no value. A proposed change names the rule it fixes. A project with no vendor client records that under `## Exceptions`.

## Fix the approved rows

Edit only the rows the user approved, in the order the reference lists the rules. Extend the project's HTTP client. Do not add a second client for the same product.

An approved I2 row is one real sandbox request and its response, redacted. Where that exchange and the official reference disagree, the captured exchange of the pinned version wins, and the disagreement is one line under `## Services`.

## Record the contract

Add or update this section in `AGENTS.md`. Create `CLAUDE.md` containing `@AGENTS.md` only when that file is missing.

```markdown
## Services
Service standard: `.agents/skills/audit-service/references/service-contract.md`
<Vendor product>: version <pinned>, docs <url>, sandbox <base url>
Exceptions:
- <one line each, or "None.">
```

## Verify

Run the project's verify command once after the approved edits (`make check`, or the command `AGENTS.md` names). Report the command, what it printed, and, for an approved I2 row, the redacted status and body shape. A live call stays out of that command.

The audit is unfinished while a failing rule is neither fixed nor recorded under `## Exceptions` in `AGENTS.md`.
