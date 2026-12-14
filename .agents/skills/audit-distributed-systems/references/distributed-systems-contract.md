# Distributed systems standard

This file is the standard for races, timeouts, duplicate effects, and queue behaviour. A project cites it from `AGENTS.md`. A rule applies only when the profile stack matches the condition in the rule. Otherwise it is skipped.

`writers: single` means one process writes a row. `calls: local` means the process does not depend on another service to finish the operation. `messaging: none` means there is no queue.

| Id | Severity | Rule |
|----|----------|------|
| X1 | conditional | When `writers` is `multi`, a shared row has a transaction or a lock that names the invariant, and a test runs two callers together. |
| X2 | conditional | When `calls` is `external`, every outbound call sets a timeout. A retry is bounded, backs off, and repeats only an operation that is safe to repeat. |
| X3 | conditional | When `calls` is `external` or `messaging` is not `none`, a duplicate request or delivery has one effect. The key is the one the caller or the message already carries. |
| X4 | conditional | When `messaging` is not `none`, the consumer states the ordering it relies on, the dead-letter path, and what a second delivery does. |
| X5 | conditional | When `writers` is `multi` or `messaging` is not `none`, the consistency a caller can observe is named. A read that can see a stale write says so where the read happens. |

## Evidence

X1: the transaction or lock, and the two-caller test, when `writers` is `multi`. X2: the timeout and the retry bound, when `calls` is `external`. X3: the idempotency key and the duplicate test, when `calls` is `external` or `messaging` is not `none`. X4: the consumer's ordering and dead-letter path, when `messaging` is not `none`. X5: the named consistency, when `writers` is `multi` or `messaging` is not `none`. A skipped rule names the stack value that skipped it.
