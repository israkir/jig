# Layout

One repository. Processes run on the host. Postgres runs in a container and listens on `127.0.0.1` only.

## Tokens

| Token | Rule | Example for "Half Light" |
|-------|------|---------------------------|
| `{{slug}}` | Lowercase letters, digits, and hyphens. Used in paths, the compose project, and the container name | `half-light` |
| `{{db}}` | `{{slug}}` with hyphens replaced by underscores. Must match `^[a-z][a-z0-9_]*$`. Database name, role, and schema | `half_light` |
| `{{title}}` | The name a person reads | `Half Light` |
| `{{web_port}}` | 3000 plus the offset below | `3050` |
| `{{api_port}}` | 8000 plus the offset | `8050` |
| `{{db_port}}` | 5432 plus the offset. The port on the host: inside the container Postgres keeps 5432 | `5482` |

The database password in the starter is `{{db}}`. It is for the loopback container only.

### Ports

Each project keeps its own fixed ports, so several run at the same time. Choose one offset for all three: the smallest multiple of 10, from 10 up, where all three ports are free. Offset 0 is not used, because those are the defaults other tools take.

A port is free when nothing listens on it and no other project on this machine claims it. A project that is stopped now still owns its ports. Check both:

- Listening: `lsof -nP -iTCP -sTCP:LISTEN`
- Claimed: search the projects beside this one for each port, in their `Makefile`, `package.json`, Compose files, `.env.example`, and `.claude/launch.json`

In a repository that already has a surface, keep its ports and give the new surface the same offset when that port is free.

## Tree

```
Makefile
AGENTS.md
CLAUDE.md          @AGENTS.md
README.md          warns which tools a clone needs
compose.yaml       database surface
postgres/initdb/   database surface
apps/api/          API surface
apps/web/          web surface
.sops.yaml         secrets surface
.env.example       secrets surface, non-secret settings only
scripts/local_stack.py      API and web
.claude/launch.json         API or web
secrets/           secrets surface
infra/secrets/     secrets surface
.github/workflows/check.yml   API, web, or secrets
```

Copy only the rows for the chosen surfaces.

| Surface | From | To |
|---------|------|----|
| Any | `assets/Makefile` | `Makefile` |
| Any | `assets/AGENTS.md` | `AGENTS.md` |
| Any | `assets/CLAUDE.md` | `CLAUDE.md` |
| Any | `assets/README.md` | `README.md` |
| Any | `assets/gitignore` | `.gitignore` |
| API | `assets/api/` | `apps/api/` |
| Web | `assets/web/` | `apps/web/` |
| Database | `assets/compose.yaml` | `compose.yaml` |
| Database | `assets/postgres/` | `postgres/` |
| API or web | `assets/claude/launch.json` | `.claude/launch.json` |
| API and web | `assets/scripts/` | `scripts/` |
| Sign-in | `assets/sign-in/` | The map in Sign-in below |
| Secrets | `assets/secrets/sops.yaml` | `.sops.yaml` |
| Secrets | `assets/secrets/env.example` | `.env.example` |
| Secrets | `assets/secrets/README.md` | `secrets/README.md` |
| Secrets | `assets/secrets/infra/` | `infra/secrets/` |
| API, web, or secrets | `assets/github/workflows/check.yml` | `.github/workflows/check.yml` |

`.gitignore` is copied for every project. It lists the artifacts of the API toolchain (uv, pytest, mypy, ruff, hatchling) and the web toolchain (npm, Next.js, TypeScript, Vitest), and it ignores `.env` and `.env.*` while keeping `.env.example`. Postgres data is the named volume `pg`. There is no database directory to ignore. `assets/dockerignore` is copied only with a Dockerfile, as Delivery describes.

When the API is copied without the database, delete `apps/api/alembic.ini`, `apps/api/alembic/`, and `apps/api/src/app/infrastructure/db.py`. In `apps/api/pyproject.toml`, delete the `# surface: database` block. In `apps/api/src/app/api/routes.py`, delete the `psycopg` import, the `JSONResponse` import, the `ping` import, and `ready`. Leave `README.md` as copied. It tells a clone which tools to install from the directories that exist.

## API

Python 3.12 or newer. uv installs the project. The distribution name is `{{slug}}`. The import package is `app`, and it lives in `src/` so tests import the installed package rather than a folder sitting next to them.

The source-structure standard is `../../audit-architecture/references/source-structure.md`. The scaffold is the part of that tree this skill copies. The next module follows the standard.

```
apps/api/src/app/domain            pure rules, no framework and no IO
apps/api/src/app/application       use cases
apps/api/src/app/infrastructure    Postgres and other IO
apps/api/src/app/api               HTTP
apps/api/tests
apps/api/alembic                   only with the database surface
```

`GET /api/health` returns `{"status": "ok"}`. With the database surface, `GET /api/ready` runs `SELECT 1` and answers 503 when Postgres cannot be reached. The app and Alembic both read `DATABASE_URL`, or `postgresql://{{db}}:{{db}}@127.0.0.1:{{db_port}}/{{db}}`. A host other than loopback is refused. The migration connection pins `search_path=public`. Tables are created as `{{db}}.<table>`. The version table stays `alembic_version_{{db}}` in `public`.

Ruff line length is 100. Mypy checks `app`. Pytest collects `tests/`. Schema changes after the first revision go through Alembic.

## Web

Next.js App Router, React 19, TypeScript. npm installs it. The dev server binds `127.0.0.1:{{web_port}}`. Configuration stays at `apps/web/`. Application code stays in `src/`. The UI font is IBM Plex Sans, and the monospace font is IBM Plex Mono.

```
apps/web/.prettierignore
apps/web/src/app/layout.tsx
apps/web/src/app/page.tsx
apps/web/src/app/globals.css
apps/web/src/app/api/          route handlers, including GET /api/health
apps/web/src/lib/
```

`apps/web/.prettierignore` keeps `fe-format` out of Next's build output. ESLint ignores are `globalIgnores` in `eslint.config.mjs`. There is no `.eslintignore`.

`package.json` sets `engines.node` to 22.13 or newer, which Vitest and ESLint need. A browser call goes to a route handler under `src/app/api`. It does not call port `{{api_port}}`. Add a handler there when the web app needs the API. A route-private file follows the source-structure standard: `_components` and `_lib` under the route, shared UI in `src/components`, shared modules in `src/lib`.

A visible time states its kind in sentence case. Unless the time is the user's own action, the label also states the source, for example "As of 14:32 · Exchange" or "Synced 2m ago · This API". The page states one provenance. A row adds its own time only when its kind or its source differs from that page.

## Database

One Postgres 18 container, one role, one database, and one schema. The role, database, and schema are all `{{db}}`. The init script runs on an empty volume. `storage-reset` recreates the database on a volume that already has data.

The schema standard is `../../audit-database/references/database-contract.md`. Read it before adding a table, and answer the questions under Before a table in that change.

Objects are schema-qualified. The migration connection pins `search_path=public`. The version table is `alembic_version_{{db}}` in `public`. Bind `127.0.0.1:{{db_port}}` only.

Add Redis when the user asks for a queue, and a document store when they ask for documents. A fast-growing time series uses the monthly range partitions in the database standard. TimescaleDB is an exception recorded in that project's `AGENTS.md`. The image for that exception is `docker.io/timescale/timescaledb:2.31.0-pg18`.

## Delivery

Copy the workflow when the API, the web app, or secrets is included. A database alone has no `check` target and does not get the file.

The workflow checks out the repository, installs whichever of `apps/api` and `apps/web` is present, and runs `make check`. That is the only test step. CI holds no age private key.

Each process is a directory under `apps/` with one entrypoint. The host runs that entrypoint on `127.0.0.1`. Production includes the secrets surface and runs the same entrypoint with `APP_ENV=production`, the production store, and `sslmode=verify-full`.

Add `apps/<name>/Dockerfile` when the user asks to ship that process. One file. The base image is pinned, the user is not root, and the healthcheck calls `GET /api/health`. Inside the image the process listens on all interfaces. The host entrypoint keeps `127.0.0.1`. Copy `assets/dockerignore` to `apps/<name>/.dockerignore` in the same change. The build context is that app directory. Build it with the container command from `references/makefile.md`: `docker` when `docker version` succeeds, otherwise `podman`. Compose remains the local data services on `127.0.0.1`.

When the database surface is included, `be-migrate` runs once before the process starts. It is not the container command.

Helm, Terraform, Kubernetes, and a cloud secret manager are an exception in that project's `AGENTS.md`.

## Sign-in

Copy this surface only when the user asks for sign-in, accounts, or users. It needs the API, the web app, and the database. The rules are LDV7 and LDV8 in `../../audit-agent-setup/references/local-development.md`: Google for people, one local agent account on a developer's machine, and no passwords.

| From `assets/sign-in/` | To |
|------|----|
| `api/config.py`, `api/main.py` | `apps/api/src/app/`. `main.py` replaces the copied one |
| `api/domain/`, `api/infrastructure/`, `api/api/` | The same package under `apps/api/src/app/` |
| `api/alembic/0002_sign_in.py` | `apps/api/alembic/versions/` |
| `api/tests/test_sign_in.py` | `apps/api/tests/` |
| `web/lib/api.ts` | `apps/web/src/lib/api.ts` |
| `web/auth/route.ts` | `apps/web/src/app/api/auth/[...path]/route.ts` |
| `web/login/page.tsx` | `apps/web/src/app/login/page.tsx` |

In `be-dev`, put `LOCAL_AGENT=1` before `uv run uvicorn`. That is the only place that sets it. End the same line with `$(if $(wildcard apps/api/.env),--env-file .env)`, so a developer who wants to try Google locally puts its two settings in `apps/api/.env`. Nothing needs that file. In an existing repository, `main.py` keeps what it has and gains the router, and the revision takes the next number and names the current head.

The browser talks to the web app only. The web app passes `/api/auth/*` to the API at `API_ORIGIN`, so the cookies belong to one address. A route that needs a person reads the session with `session_token` and `PostgresAccountsRepository.session_user`, and answers 401 when it is `None`. A route that changes data also checks `Origin`, as `sign_out` does.

A deployment sets `APP_ENV=production`, `WEB_ORIGIN` to the web app's `https://` address, `GOOGLE_CLIENT_ID`, and `GOOGLE_CLIENT_SECRET`, and registers `<WEB_ORIGIN>/api/auth/google/callback` with Google. Without them the API does not start. The API sees only the web app's address, so the proxy in front of the web app limits the rate of `/api/auth/` for each client. When the secrets surface is present, add `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` to `OWN` in `infra/secrets/secret_store.py`, and `WEB_ORIGIN` to `.env.example`. When it is absent, write `apps/api/.env.example` with `WEB_ORIGIN`, `GOOGLE_CLIENT_ID`, and `GOOGLE_CLIENT_SECRET`, each without a value.

An existing project in another language or framework gets the same routes, rules, and refusals in its own code. The tests in `api/tests/test_sign_in.py` are the list of what must hold.

## Secrets

Copy this surface only when the user asks for secrets or SOPS. A new project that names no surface does not get it. Asking for production deployment does not copy this surface. Production runs the entrypoint in Delivery, and the production store is copied only with this surface.

The standard is `../../audit-security/references/secrets-contract.md`.

SOPS + age holds real credentials. The loopback starter password stays in Compose and is not a store entry. Local and production are different files: `secrets/local.enc.yaml` and `secrets/production.enc.yaml`. `.sops.yaml` gives them different recipients. Do not generate a private key. Do not commit a decrypted store.

Append the lines in `assets/secrets/gitignore.lines` to `.gitignore` when they are absent. Add the Secrets targets from `references/makefile.md`, and add `secrets-scan` to `check`.

When the API and the database are both present, replace `apps/api/src/app/infrastructure/db.py` with `assets/secrets/db.py` and copy `assets/secrets/test_database_url.py` to `apps/api/tests/test_database_url.py`. Keep `DATABASE_URL` in the schema. When the database surface is absent, remove `DATABASE_URL` from `OWN` in `infra/secrets/secret_store.py`.

## AGENTS.md

`assets/AGENTS.md` is the starter. It states facts about this project. It does not list jig's skills or link to them: an agent that has them already sees their names, and a clone that lacks them would hold dead links. Set `{{surfaces}}` to the surfaces that were created. `{{run_notes}}` is one or two sentences, the same in `README.md`: where each chosen surface answers, always as `127.0.0.1`, and, with the sign-in surface, that `/login` offers "Sign in as local agent" and that a script signs in with `curl -c jar -X POST -H 'Origin: http://127.0.0.1:{{web_port}}' http://127.0.0.1:{{web_port}}/api/auth/agent`. Add these rules when the surface exists:

- API or web: name the layers and the one direction they may import.
- A surface that declares libraries, including the API and the web app: a library you add is the newest stable release that resolves with the floors already declared in that manifest and passes `make check`.
- API: Domain code imports no framework and does no IO. HTTP lives in `app/api`. Postgres lives in `app/infrastructure`. Ruff line length is 100, and `uv run mypy` stays clean for `app`. The API listens on `127.0.0.1:{{api_port}}`. A timestamp field's name states the moment: event, source publication, time this API served the payload, or a user action.
- Web: The web app listens on `127.0.0.1:{{web_port}}`. Browser calls go through this app's route handlers. A visible time states its kind and, unless it is the user's own action, its source.
- Sign-in: People sign in with Google and nothing else. The local agent account, `agent@{{slug}}.test`, exists only while `LOCAL_AGENT=1`, which only `make be-dev` sets. Do not add a password, or another way to turn the account on. The proxy in production limits the rate of `/api/auth/`.
- Database: The database name, role, and schema are `{{db}}` on `127.0.0.1:{{db_port}}`. A host other than loopback is refused. Objects are schema-qualified. The migration connection pins `search_path=public`. The version table is `alembic_version_{{db}}` in `public`. An applied revision is not edited.
- API, web, or secrets: `.github/workflows/check.yml` runs `make check` and holds no age key. The host runs each `apps/<name>` entrypoint on `127.0.0.1`. Production includes the secrets surface and runs that same entrypoint with `APP_ENV=production`, the production store, and `sslmode=verify-full`. A Dockerfile at `apps/<name>/Dockerfile` is added only when the user asks to ship that process: pinned base, non-root user, healthcheck calling `GET /api/health`, process listening on all interfaces, `assets/dockerignore` copied to `apps/<name>/.dockerignore`, build context that app directory, built with the Compose container command. When the database is present, `be-migrate` runs once before the process starts and is not the container command. Helm, Terraform, Kubernetes, and a cloud secret manager are an exception.
- Secrets: `APP_ENV` is unset or `production`. Unset keeps the loopback starter password, which is not in the store. `production` refuses that password, a missing `DATABASE_URL`, and a database URL without `sslmode=verify-full`. Agents do not read the age key, decrypt the store, or print secret values.
