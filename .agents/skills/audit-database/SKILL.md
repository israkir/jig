---
name: audit-database
description: "Audits a Postgres schema: tables, names, types, keys, constraints, indexes, and migrations. Use when the user asks to check, design, or clean up a database schema, unused tables or columns, or a migration. To check the values inside, use audit-data."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit the database

The standard is `references/database-contract.md`. For a new table, answer its "Before a table" questions and read the sections that apply. For an audit, read it all.

## Look

The migrations are the authority on the schema, and the live database is the authority on use. From the migrations, list tables, types, keys, constraints, and comments. From the database, read-only, take row counts, null rates, table and index sizes, `pg_stat_user_indexes`, and the slowest statements, and note how long statistics have been collected.

Find each column's writer and reader in code, including other repositories that use this schema. A column with neither is a removal. One with a writer and no reader, or a reader and no writer, is a question.

State what the numbers rest on: an index with no scans on a laptop database proves nothing about production.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. A change to a table that holds rows is a new revision, with counts before and after. An applied revision is never edited. Test upgrade, downgrade, and upgrade again on a copy. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
