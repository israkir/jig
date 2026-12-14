---
name: integrate-service
description: Integrates a third-party service by checking a real request and response against the official docs for the pinned version. Use when the user asks to add, call, or wire an external API, SDK, or webhook.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.2.0"
  category: dev
  tags: integration,http,sdk,webhooks
---

# Integrate a third-party service

The standard is `../audit-integration/references/service-contract.md`. Read it before calling the vendor. That file is the only copy. Cite it from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file. To check an existing integration, use the audit-integration skill.

Credentials follow `../audit-secrets/references/secrets-contract.md`. A test of the vendor call follows the Live tier in `../audit-tests/references/testing-contract.md`.

## New integration

Write the `## Services` section in `AGENTS.md` before the first call.

1. Name the vendor, the product, and the version the code will call. Open that version's official reference and note the operation, the required request, and the documented response.
2. Send one real request to the vendor's sandbox or test mode and read the response. Record the method, the path, the required headers, the body, the status, and the body shape. Redact secrets and account data the reference marks sensitive.
3. Compare that exchange to the official reference for the pinned version. Where they disagree, the captured exchange wins, and the disagreement is one line under `## Services`.
4. Implement the client from that exchange. Pin the vendor SDK, or the API version when that version publishes no maintained SDK for this language. Add the SDK with the upgrade-dependencies skill, which checks the package name, its licence, and that it resolves with the manifest.
5. Cover the success and the failure you captured with a recorded fixture. The default test run does not call the vendor.

A missing sandbox credential stops the work. Ask for a sandbox call or a redacted response. Do not decrypt the secrets store, and do not put a key in source, a command argument, or a log. A guessed schema does not stand in for the exchange.

## Record the contract

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`. 
```markdown
## Services
Service standard: `.agents/skills/audit-integration/references/service-contract.md`
<Vendor product>: version <pinned>, docs <url>, sandbox <base url>
Exceptions:
- <one line each, or "None.">
```

## Verify

Follow `../new-skill/references/close.md`. Run the project's verify command (`make check`, or the command `AGENTS.md` names). Report the command, what it printed, the pinned version, the docs URL, and the redacted status and body shape of the real exchange. A live call stays out of that command.

The integration is unfinished while I2 has neither a redacted real exchange nor a recorded reason.
