---
name: audit-security
description: Audits an application's own code against the security standard, covering authentication, authorization, input handling, injection, data exposure, and abuse limits, and waits before editing. Use when the user asks to check, harden, or security-review an API, web app, or service.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.0.1"
  category: dev
  tags: audit,security,authz,injection
---

# Audit application security

The standard is `references/security-contract.md`. Read it before judging the code. Audit the project against it. Do not redesign the project. Cite the contract from `AGENTS.md`. Do not paste the rules into a second style guide or tool-specific rule file.

Secrets follow `../audit-secrets/references/secrets-contract.md`. Do not decrypt the store, and do not print a secret or personal data in the audit.

## Safe by default

This is a code and local-run audit. Read the source and run the project's own tests and local dev server. Never probe production, a staging host you do not own, or a third-party service, and never run an exploit against anything but the local copy. A rule that needs a live check records what you would run and waits for the user.

## Inventory

List every trust boundary (S1): routes, webhooks, jobs, uploads, CLI arguments, model output. Note the auth mechanism, the roles, and where authorization is checked.

```text
route|router|@app|handler|webhook|upload
auth|session|token|jwt|cookie|password
execute|query|f"|format\(|subprocess|exec|eval|innerHTML|dangerouslySet
cors|csrf|helmet|csp|rate|limit
log\.|logger|print\(|traceback
```

For each route, follow one request from the boundary to the data and write down where S2 to S5 are enforced. Check an object-level case by hand: can caller A read caller B's record (S3).

Build this table and stop. Wait for approval before editing.

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Use the rule ids from the reference. A rule that passes still gets a row, with its file and line. A failing row states a concrete exploit input and the wrong result, and ranks `high` (data exposure, authorization bypass, injection), `medium`, or `low`. A proposed change names the rule it fixes and is the root-cause fix. If only a workaround is possible, the row says `WORKAROUND` and what it leaves in place.

## Fix the approved rows

Edit only the approved rows, highest rank first, then in the order the reference lists the rules. For each:

1. Write the regression test that sends the exploit input and fails today (S13).
2. Fix the cause in the project's own structure and conventions, then confirm the test passes.
3. Do not weaken a check, widen a CORS or CSP rule, or add an allow-list entry to make a failure disappear.

A secret that was exposed is reported to the user as exposed, to be rotated by them. Do not rotate it yourself.

## Record the contract

Follow `../new-skill/references/close.md`. Add or update this section in `AGENTS.md`. 
```markdown
## Security
Security standard: `.agents/skills/audit-security/references/security-contract.md`
Boundaries: <routes, webhooks, jobs, uploads>
Roles: <role: may read, may change>
Public routes: <route: reason, or "None.">
Exceptions:
- <one line each, with a review date, or "None.">
```

## Verify

Follow `../new-skill/references/close.md`. Run the project's verify command once after the approved edits (`make check`, or the command `AGENTS.md` names). Report the command, what it printed, and the new tests with the failing output they showed before the fix.

