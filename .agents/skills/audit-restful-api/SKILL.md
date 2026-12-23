---
name: audit-restful-api
description: "Audits an HTTP API: routes, verbs, status codes, error shape, pagination, caching, versioning, and OpenAPI. Use when the user asks to check or design API routes or asks if a change breaks clients."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit an HTTP API

The standard is `references/rest-contract.md`. Read it first. For a new route, follow it as you write. Object-level authorization is `audit-security`.

## Look

Generate or open the OpenAPI document and list the routes from the code, and note where they differ. Find the error handler, pagination helper, auth dependency, and any gateway. Call a sample against the local app: one success, one validation failure, one missing record, one unauthenticated.

Find who calls the API before calling anything breaking. Group one problem repeated across routes into one row.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Work in this order: truthful status codes and one error shape, then validation and schemas, then pagination and caching, then naming. Keep published routes working. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
