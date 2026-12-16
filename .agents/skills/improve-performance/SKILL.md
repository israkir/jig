---
name: improve-performance
description: "Measures where time, memory, or tokens go across database, API, network, and browser, then fixes the largest cost and proves results are unchanged. Use when the user says something is slow, heavy, or polls too much, or asks to speed it up."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: build
---

# Improve performance

The result is a number that got better for a user, with the same answers as before.

## Measure first

1. Name the action that is slow and who waits for it, such as "open Briefing, cold". Agree a target, or state one.
2. Measure that action end to end, cold and warm, at least five times. Use realistic data and a production build for a web page. Keep the command, the median, and the slowest.
3. Split the time by layer until it adds up: browser, network, API, calls to other services, database. Use what exists first: request logs, `Server-Timing`, `EXPLAIN (ANALYZE, BUFFERS)`, `pg_stat_statements`, the browser's network and performance tools. Count calls as well as durations, because one fast query run 400 times is slow.
4. Show the breakdown and name the largest part. If nothing stands out, say so and do not optimize by guess.

For memory, measure peak use and what holds it. For tokens, measure input, cached, and output separately.

## Fix the largest cost

Prefer, in order: stop doing the work, do it once, do it in one batch, do it earlier, do it later or in parallel, then make it faster. A cache comes last. It needs a key that covers every input, an invalidation rule, and an answer to who may see it.

Make one change at a time. Keep it only if the same measurement improves by more than the noise. Otherwise revert it. Then measure again, because the largest cost has moved. Stop at the target.

## Prove nothing else changed

- Compare full outputs before and after on real data, not a sample glance.
- Run the project's verify command.
- Check the cold path, the first user after a deploy, and two users at once when a cache was added.
- Leave a guard where it is cheap: a query-count test, a budget, or a timing log.

When the request was only to analyse, stop after the breakdown and the ranked options. Report a table of before and after per step, what you tried and reverted, what still costs the most, and what must restart or rebuild for users to see it.
