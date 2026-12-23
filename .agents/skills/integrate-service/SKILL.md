---
name: integrate-service
description: "Adds a third-party API, SDK, or webhook, built from a real sandbox exchange and the official docs for the pinned version. Use when the user asks to add, connect, or call an external service or provider. To check an existing one, use audit-integration."
license: GPL-2.0
metadata:
  version: "2.2.0"
  category: build
---

# Integrate a third-party service

The standard is `../audit-integration/references/service-contract.md`. Read it before the first call. Credentials follow `../audit-security/references/secrets-contract.md`.

1. **Read (INT1).** Name the vendor, product, and version. Open that version's official reference for the operation. When the vendor ships its own skill, plugin, or MCP server and it is available, use it.
2. **Exchange (INT2).** Ask before the first request leaves this machine, naming the host and what it carries. Then send one real request in sandbox or test mode, and keep the request and response, redacted. Try one failure too. For a source of public data, sample several real responses, because their shapes differ.
3. **Compare (INT3).** Where the docs and the exchange disagree, the exchange wins. Write the difference down.
4. **Build (INT4, INT6, INT7).** One client per product, with the vendor's SDK when it is maintained. Set a timeout, bounded retries, idempotency, and webhook signature checks. Add the package with the upgrade-dependencies skill.
5. **Test (INT8).** Record the captured success and failure as fixtures. The default run never calls the vendor.
6. **Write down (INT9).** Version, docs URL, sandbox URL, limits, and the steps to go live.

No sandbox access stops the work: ask for a test key placed where the project keeps secrets, or a redacted response. Never guess a schema, and never put a key in source, an argument, or a log. Going live, and anything that spends money, is the user's step.

Run the verify command. Report what it printed, the version, the docs URL, and the status and shape of the real exchange.
