# Database standard

This file is the database standard. A new project follows it from the first table. An existing database is audited against it. The rules are the Postgres practice shared by the Copinance family: one database per owner, schema-qualified names, and an index only for a measured access path. A project cites this path from `AGENTS.md` and lists exceptions. Do not paste these rules into a second style guide.

Postgres 18. Names are unquoted snake_case, so they fold to lower case. An identifier stays within 63 characters. A name that would be longer keeps a shorter spelling that still starts with its prefix and the table.

## Before a table

Answer these in the change that adds a table or a column. A missing answer means it is not ready.

1. **Owner.** Which database owns the row. A fact a source published, a decision a person made, and another product's record belong to different databases.
2. **Writer and reader.** Which code writes the column, and which reads it, in this change. The column appears in a writer's `INSERT` or `UPDATE` list and in a reader's `SELECT` or model. A column kept for a reason code does not read says so in the migration comment.
3. **Evidence.** For a fact, the source payload that fills the column. A field the source never sends is not a column.
4. **Null.** What NULL means. When NULL cannot happen, the column is `NOT NULL`. A placeholder (`0`, `''`, `'unknown'`) is not stored for an absent value.
5. **Versioning.** Overwrite, source period, revisions, or snapshots, as D9 defines them. The table comment names the policy.
6. **Key and access path.** What identifies a row, and which query reads it. That decides the primary key and whether an index is needed.
7. **Retention.** Kept, pruned by age, or dropped by partition.

## D1. Contexts
Severity: conditional on stack.database

A database has one owner. The database name is that owner. Three kinds of data stay apart when more than one exists.

| Context | Holds | Stays out |
|---------|-------|-----------|
| Person and access | The account, sessions, grants, invitations, the product list, prices | A product's ledger, world facts, document bytes |
| Product | The records a person decided inside this product | Another product's tables, writes of world facts |
| World facts | What a source published, and the collection state for those facts | User ids, portfolio ids, quantities, costs, scores |

One product with no shared fact store is one database. A later product gets its own database, its own role, and its own Alembic chain. It reads another product through that product's API, or through a contract whose copy then lives in the receiver's database.

Each dataset has one class, and the class decides the database.

| Class | Where it lives |
|-------|----------------|
| Source observation or reference | The fact database, once identity, units, provenance, and retention are decided |
| Derived value | The product that computes it. The fact database keeps the inputs |
| Product decision | That product's database |
| Operational cache or coordination | The service that uses it. A cache is a copy, and the source row remains |

A conversation or another document with its own expiry may live in a document store. The relational database remains the system of record for the three contexts. Keys in Redis or a document store start with the service name. A queue key has no TTL. A cache, a rate limit, and a session document have a TTL. Sessions, grants, and prices that are the system of record stay in Postgres.

## D2. Schemas
Severity: conditional on stack.database

The application schema has the database's name and is owned by the owner role. `public` holds extensions and the Alembic version table `alembic_version_<db>`.

A second schema in the same database is a different class of payload, owned by the same role, and named for that class. Document bytes are that case. The row stores the source id, the content hash, the size, and the provenance. Bytes that are kept are stored by content hash, so the same file is stored once.

## D3. References across databases
Severity: conditional on stack.database

A foreign key stays inside one database. A reference to a row in this database is `<entity>_id`. A reference to one fixed other system is an opaque id named for that system (`identity_user_id`, `paddle_customer_id`), with no foreign key. The column comment names the owning database. A source's own identity string is `*_key` (`text`). When the source varies, the columns are `source` and `external_id`.

A code that can be renamed or reused is a dated attribute. It is a primary key when it is permanent and is the lookup itself (`product_code`). A ticker, a symbol, or any other alias that changes over time is a row of its own, with a validity interval, and the entity it names has `id`.

## D4. Roles
Severity: conditional on stack.database

The owner role migrates. The writer role writes. A service role reads, and writes only what a request may write. A context that only reads receives `SELECT` on the tables it may see and `USAGE` on the schema. A context that may ask the owner to do work receives `EXECUTE` on those functions and no table privileges. The function checks its arguments. The caller's identity is the database role, read from `session_user` when the row must record who asked.

`REVOKE ALL ON ALL FUNCTIONS IN SCHEMA <db> FROM PUBLIC`, then grant `EXECUTE` to the role that calls each function. A function a constraint or a generated column calls is granted to every role that writes that table. `ALTER DEFAULT PRIVILEGES` keeps those grants on objects created later.

`SECURITY DEFINER` is for one privileged write a narrower role must perform. The function checks its arguments and sets `search_path`.

Grants name the role. They are in the migration that introduces the second context. A new project with one writer adds the reader and the requester when that second context exists.

## D5. Tables and columns
Severity: conditional on stack.database

Tables are plural snake_case. The name says what one row is. A per-day grain starts with `daily_`. A header row for one derived series names the series and ends in `_builds` when the days are a child table. Operational status rows end in `_states`. A country or source prefix (`tr_`, `us_`) is for a table whose columns exist only for that source. The same shape from several sources is one table, and a column carries what only one source states.

| Kind | Column |
|------|--------|
| Foreign key | `<entity>_id` |
| Another system's id | `<system>_<entity>_id`, opaque, no foreign key |
| A source's own identity | `*_key`, `text` |
| Code | Ends in `_code`. Our values are lower case. A source's values keep the source's spelling |
| Instant | `*_at`, `timestamptz`. The end of a lease or a validity that is an instant may be `*_until` |
| Calendar day | `*_date`, `date`, or `*_on` for the day something was published or happened. Never a bare `day`, `date`, or `as_of` |
| Range of days | `*_from` and `*_to` |
| Boolean | `is_*` or `has_*` |
| Rate or share | A fraction named `*_fraction`. A source percent is converted at the writer |
| Count | `*_count`. `integer` or `smallint` while it stays under two billion; `bigint` past that |
| Position in a parent | `line_index` or `item_index` |
| Closed set of our values | Lower-case `text`, named `*_type`, or `kind`, `status`, or `state` for a lifecycle |
| Currency pair | `base_currency` and `quote_currency`, in BASE/QUOTE order. The rate is quote units per base unit |
| ISO currency | `text` matching `^[A-Z]{3}$` |
| Free text | `text`. A maximum length is a `CHECK` when the limit is a business rule |

`NOT NULL` is on every column the row cannot do without. A server default covers a value the database knows (`now()`, `uuidv7()`, a real initial status, `0` for a counter). The application supplies a value the database cannot know. A default does not invent a fact. An empty string is stored only where a key must be non-null and the source has none, and the column comment says so.

## D6. Keys
Severity: conditional on stack.database

An entity table has `id uuid DEFAULT uuidv7() NOT NULL`. The default lives in the database, so inserts stay clustered by time. The application mints the id only when the row must exist before the insert returns.

A table whose natural key is complete, non-null, and stable uses that key and has no surrogate `id`. A line table is keyed by its parent and its position, so one index serves the key and the lookup. A natural key with a nullable part keeps `id` and a `UNIQUE NULLS NOT DISTINCT` on that key. A null stays null. A guessed stand-in is a wrong row.

A dimension referenced by the largest tables, or an append-only sequence such as a change feed, may use `bigint GENERATED BY DEFAULT AS IDENTITY`. `BY DEFAULT` lets a copy keep the id. An ordinary insert omits it. The table comment says why a uuid was not used, and the migration records the measurement when the reason is row width.

## D7. Constraint and index names
Severity: conditional on stack.database

Every constraint and index has an explicit name. The revision that creates the table declares every constraint inside `CREATE TABLE`. A column line carries neither `PRIMARY KEY` nor `REFERENCES`. A later revision adds a constraint with `ALTER TABLE ... ADD CONSTRAINT` and the same names.

| Object | Name |
|--------|------|
| Primary key | `pk_<table>` |
| Foreign key | `fk_<table>_<columns>` |
| Unique | `uq_<table>_<columns>`, every key column in key order |
| Unique expression | `uq_<table>_<what>`, as in `uq_users_email_lower` on `lower(email)` |
| Check | `ck_<table>_<condition>`. A check whose name ends in a column name tests that column |
| Exclusion | `ex_<table>_<what>` |
| Index | `ix_<table>_<columns>`. A partial index ends `_live`, `_open`, or names its condition |

A constraint is a named table constraint. A name is shortened only when the full spelling exceeds 63 characters, and the shorter name still starts with its prefix and the table.

A writer that uses `ON CONFLICT ON CONSTRAINT` names a constraint that exists in the migration. A renamed constraint is a failed write the first time it runs.

## D8. Types and invariants
Severity: conditional on stack.database

An unknown value is `NULL`. A writer stores the source's amount, unit, and identity. A row that cannot be mapped is an error, counted and listed. It is not inserted with a filled-in identity.

A price, quantity, or amount is `numeric(24,8)`. A fraction is `numeric(9,6)`. A ratio or factor is `numeric(28,10)`. A bare `numeric` stays only when the migration comment says why no scale fits. A world-fact table that stores a source's published number without rounding is that case. Instants are `timestamptz`, stored in UTC. A calendar day is `date`. Every string is `text`, with no `varchar(n)`, no `char(n)`, no `serial`, and no PostgreSQL enum. A closed set is `text` plus a named `CHECK`, so a later revision extends the list by replacing the constraint. `jsonb` is only a payload no query filters, joins, or sums. There is no `json`. An array is only a short list read whole with its row. A value a query searches by element is a child table. Anything a query reads is a column or a child table.

A `CHECK` refuses a row whose parts disagree. A price that cannot be negative says so. A range whose low is above its high is refused. Two columns that are a pair are both set or both null, `(a IS NULL) = (b IS NULL)`. Exactly one of a group is set with `num_nonnulls(a, b, c) = 1`. Several kinds of parent in one table are those typed columns and that check. The tables that point at it store the id. The writer surfaces the refusal. It does not retry with a silent default.

A period that must not overlap is an exclusion constraint, `EXCLUDE USING gist`. A trigger that reads other rows is not safe under concurrent writes. A rule several tables share is one `IMMUTABLE` function the checks call, so a new case is added in one place.

A trigger is for what a constraint cannot express and must stay atomic with the write: `set_updated_at`, an append-only guard, a derived bookkeeping column. Business rules stay in the application.

Every foreign key is `ON UPDATE RESTRICT ON DELETE RESTRICT`. A parent that still has children cannot be deleted, and a key cannot be rewritten underneath them.

A rule that must hold no matter who writes is a constraint in the database. Application code detects a problem and records the evidence. A person confirms a fact the stored data cannot prove. Confirmation is a column the person sets, with its source and its time, and a `CHECK` requires all three together.

## D9. Time columns and versions
Severity: conditional on stack.database

A fact read from a source has `fetched_at timestamptz NOT NULL` and no `created_at` or `updated_at`. Every update of that row is a re-read, so a second clock would repeat `fetched_at`. A line table has none of the three. Its parent carries the time.

A row written by a person or the product has `created_at timestamptz NOT NULL DEFAULT now()`. `updated_at` is present where such a row changes. One function, `<db>.set_updated_at`, assigns `now()`, and each of those tables has a `BEFORE UPDATE` trigger named `<table>_set_updated_at`. Statements leave `updated_at` alone. The trigger is the only writer, including where an ORM would set `onupdate`.

An upsert of a fact never lets an older reading replace a newer one: `ON CONFLICT ... DO UPDATE ... WHERE <table>.fetched_at <= EXCLUDED.fetched_at`.

A fact that is read again uses one policy. The table comment names it.

| Policy | Use | Key |
|--------|-----|-----|
| Overwrite | The newest reading is enough. This is the default | The fact's natural key. `fetched_at` shows when the source was read |
| Source period | The source states the period | The key includes that date (`filed_on`, `as_of_date`). The same period is overwritten. A new period is a new row |
| Revisions | A reader needs the value that was known at an earlier time | `fetched_at` is part of the key. A new row is written only when the content differs from the newest row, under an advisory lock per fact |
| Snapshots | Each reading differs by nature | Each reading is a row. Retention removes rows outside the window |

A change that is later reverted is a new revision. A collector that skips a period it already holds does not see a restatement. That choice is the revisions policy with the skip written down, or it is overwrite.

A row a person entered cannot be recomputed.

- It has `created_at`, and `updated_at` when the row can change.
- The first such table adds `<db>.audit_events` and `<db>.write_audit_log()`. Its columns are `id uuid DEFAULT uuidv7() NOT NULL`, `table_name text NOT NULL`, `action text NOT NULL` checked to `update` or `delete`, `row_id text NOT NULL`, `actor text NOT NULL`, `acted_at timestamptz NOT NULL DEFAULT now()`, and `old_row jsonb NOT NULL`. The function is `SECURITY DEFINER`, owned by the owner role. It writes the table name, the operation, the primary key rendered as text, `session_user`, and `to_jsonb(OLD)`. The writer has `EXECUTE` on the function and no privilege on `audit_events`.
- Each such table has an `audit_<table>` trigger, `AFTER UPDATE OR DELETE` `FOR EACH ROW`, that executes `<db>.write_audit_log()`.
- `TRUNCATE` is revoked from every role except the owner.
- An append-only record refuses `UPDATE` and `DELETE` with a `BEFORE` trigger.

`audit_events` is itself append-only. Queries filter on `table_name`, `row_id`, and `acted_at`. `old_row` is the payload.

A value the product computes is disposable. The row has `computed_at` and the fingerprint in D11. The table comment says the value is computed. It is not stored as a fact a source published.

## D10. Indexes
Severity: conditional on stack.database

An index exists for one named access path. The primary key, a unique constraint, or an exclusion constraint that already starts with those columns is that path's index. A second index on the same leading columns is not created.

Every foreign-key column has an index, so a parent delete can find the children. A nullable foreign key that is null on most rows uses a partial index `WHERE <column> IS NOT NULL`. A foreign key whose parent row is never deleted may omit the index when `EXPLAIN` shows the index is only write cost. The omission and the measurement stay in the migration comment.

| Access path | Index |
|-------------|-------|
| Newest rows for one parent | `(parent_id, <time> DESC)` |
| One date across parents | A single column on that date, when the plan uses it |
| A rare state | Partial, `WHERE state = '…'` or `WHERE revoked_at IS NULL` |
| A hot lookup that returns a few extra columns | `INCLUDE` those columns, so the plan is index-only |
| A lookup the partition key already prunes | No extra index |

Before an index is added, take the query from `pg_stat_statements` or from the call site and compare `EXPLAIN (ANALYZE, BUFFERS)` with and without it. Before an index is dropped, read `pg_stat_user_indexes.idx_scan` after a full cycle of real use. The change reports both numbers, and the size of the index next to the size of the table. A column a hot table rewrites on every update stays out of indexes unless that measurement says the plan needs it.

An index on a table that already serves traffic is created `CONCURRENTLY`, outside the migration's transaction. On an empty database the migration creates it inside the transaction.

## D11. Growth
Severity: conditional on stack.database

A table that grows fastest and is read by time is range-partitioned by month on that time column. The primary key and every unique constraint include the partition key. There is no default partition. A row whose month has no partition fails the insert, so a missing month is an error. Readers query the parent table and bound the partition key in the predicate. A daily job creates the partitions for the coming months and drops month partitions that have aged out of the retention window. The same job runs `ANALYZE` on the parent, because autovacuum does not analyze a partitioned table.

Retention is a named job with a window per table. A table that exists to keep history has no window. Dropping a month partition is the delete. A row-by-row delete of an expired month is the path a partition was meant to avoid.

A table that is updated constantly sets `fillfactor = 70` and `autovacuum_vacuum_scale_factor = 0.02` in its own `WITH (...)`. A different number is recorded with the measurement. Storage parameters live in that `WITH` clause. It is not indexed on the column those updates rewrite unless a measured plan needs that index. A large append-mostly table sets a lower autovacuum scale factor than the server default. The migration records the numbers. A crash drops planner statistics, so a worker that reads a large table runs `ANALYZE` when that table reports no rows.

A derived table stores a fingerprint of the inputs it was built from. The reader uses the stored rows while the fingerprint matches and otherwise computes the same answer. The fact database does not gain a column for the derivation.

## D12. Migrations
Severity: conditional on stack.database

Alembic is the schema authority. A running application does not call `create_all`. The version table is `alembic_version_<db>` in `public`, so two chains on one server do not share `alembic_version`.

The migration connection pins `search_path=public`. A login role whose name matches a schema would otherwise put that schema first on the path, and Alembic's comparison would miss it. Every object in a revision is schema-qualified (`<db>.<table>`).

Revisions are numbered from `0001`. A revision no database has applied may be edited in place. Once any database has applied it, the next change is the next file. One revision is one change, and its message says what and why. A change other readers already use expands first: the new shape is added and both are written, then the old shape is dropped in a later revision once no reader uses it. The upgrade takes a transaction-scoped advisory lock. The lock constant is recorded next to the version table name, and it is different per database.

When `alembic_version_<db>` names a revision this tree does not contain, the run stops and leaves the table as it is.

A revision that deletes or rewrites stored data states the predicate, counts the rows before it changes them, copies what it keeps before it drops a table, and refuses a row it cannot map. The docstring says what the downgrade cannot put back. A downgrade does not invent amounts, units, or identities. The init revision's downgrade drops the schema only on a throwaway database. It refuses while any application table holds rows, unless the docstring records that the drop itself is the downgrade and names the data it removes.

The init script creates the role, the database, and the schema, owned by the role, on an empty volume. The first revision also runs `CREATE SCHEMA IF NOT EXISTS <db> AUTHORIZATION <db>`, so the script and the migration agree in either order.

A function sets `search_path` to `pg_catalog`, then the application schema when the function reads tables, and names those tables with the schema. Tables are created before the functions that read them, so `check_function_bodies` stays on. An extension the schema needs is created in `public` by the revision that needs it, and the revision uses it. A function body names tables and columns that revision creates.

An ORM mapping, when the application has one, names the same tables, columns, constraints, and indexes as the migration, including a partial index's `WHERE` and a table's storage parameters. The migration remains the authority.

Autogenerate misses `NUMERIC` precision, server defaults, and check constraints. The generated file is read against this contract before it is applied. A proof on a clone is: upgrade, downgrade one step, upgrade, then `alembic check` reports no drift. A destructive proof uses a backup of that clone.

## D13. Connections
Severity: conditional on stack.database

Each process uses a small pool. `(pool size + overflow) × processes` stays under `max_connections`, with headroom for the migration and an admin session. The project records the pool sizes.

A request path sets `statement_timeout`. A worker that runs a long read sets its own, higher, timeout. A migration sets `lock_timeout`, so a lock it cannot take fails the revision. Idle transactions are ended by `idle_in_transaction_session_timeout`. The project records the durations.

Application SQL uses bound parameters and names its columns. There is no `SELECT *`, and no `INSERT` that omits its column list. A conflict target is the constraint name or the full column list. Many keys are read with `= ANY` or a join. Many rows are written with `executemany`, `unnest`, or `COPY`. A page uses a keyset, `WHERE (a, b) > (%s, %s) ORDER BY a, b LIMIT n`. A screen that needs many parents loads them in one query and groups them in the application. A page load reads stored rows. It does not call a provider, and it does not run the retention job.

## D14. Comments
Severity: conditional on stack.database

Every table has `COMMENT ON TABLE`: what a row is, who writes it, and its versioning policy. A column whose meaning is not obvious from its name and type has a comment in the migration that adds it: the unit, what NULL means, and which source fills it.

## A new project's first database

The scaffold is one role, one database, one schema, and `alembic_version_<db>` in `public`. Reader and requester roles, a second schema, partitions, retention, and `audit_events` arrive with the context or the table that needs them. The questions under Before a table, and D5 through D10 and D14, apply to the first table.

A project with no database records that under `## Exceptions`. It does not gain an empty schema to satisfy this contract.

## Evidence

Before a table: the change that added the column. D1–D4: the database list, the schemas, and the grants. D5–D10 and D14: the migration SQL. D11: the partition and retention job, and each partitioned query's predicate. D12: `alembic/env.py`, the version table, an unknown-revision refusal, and the ORM mapping when one exists. D13: pool settings, timeouts, and the SQL at the call site. A rule that passes still cites the file that shows it.
