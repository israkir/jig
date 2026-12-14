---
name: new-project
description: Scaffolds a minimal working API, web app, database, or any combination of them, with the shared layout, the colored Makefile, and a workflow that runs make check, plus SOPS with age when secrets are requested, then links the project so every agent can read the jig skills. Use when the user asks to start a project or to add one of those surfaces.
license: GPL-2.0
compatibility: Cursor, Claude Code, ChatGPT Codex, and Antigravity via .agents/skills.
metadata:
  version: "1.19.2"
  category: dev
  tags: project,scaffold,makefile,fastapi,nextjs,postgres,sops,ci
---

# New project

Scaffold only the surfaces the user asked for. The files to copy are in this skill. Read `references/layout.md` and `references/makefile.md` before writing anything. When a surface declares libraries, read `references/libraries.md` before Verify. Do not paste those references into the project's README.

## Surfaces

Use what the user named.

| They asked for | Copy |
|----------------|------|
| A new project, with no surface named | API, web, and database |
| API, backend, or FastAPI | API |
| Frontend, web, or Next.js | Web |
| Database or Postgres | Database |
| Secrets or SOPS | Secrets |

A named subset is the whole job. Do not add a surface they left out. A new project that names no surface gets API, web, and database, and does not get Secrets.

## Names

Take the project name from the user. Derive the three tokens in `references/layout.md`: `{{slug}}`, `{{db}}`, and `{{title}}`. Stop and ask once when the name would not make a legal database identifier.

## New repository

The repository has none of these surfaces yet.

1. Copy the files for each chosen surface from `assets/`. The map is in `references/layout.md`. When the API or the web surface is included, follow the source-structure standard that `references/layout.md` cites. When the database surface is included, follow the database standard that `references/layout.md` cites. Do not paste either standard into the project.
2. Replace `{{slug}}`, `{{db}}`, and `{{title}}` in every copied file.
3. Copy `assets/Makefile` to `Makefile`. Remove every target the project does not have, using the trim list in `references/makefile.md`.
4. Write `AGENTS.md` from `assets/AGENTS.md` and `CLAUDE.md` from `assets/CLAUDE.md`. Replace `{{surfaces}}` with the chosen surfaces. Keep the Commands, Verify, Conventions, Skills, and Exceptions sections.
5. Write `jig.project.yaml` from `assets/jig.project.yaml`. Replace `{{slug}}`. The profile schema is `profiles/schema.md` in the jig repository. Set `api`, `web`, or `database` to `none` when that surface was not included. Leave `language`, `build`, and `ci` as in the asset.
6. Copy `assets/gitignore` to `.gitignore` and `assets/README.md` to `README.md`.
7. When the API, the web app, or secrets is included, copy `assets/github/workflows/check.yml` to `.github/workflows/check.yml`.
8. `chmod +x postgres/initdb/00-init-database.sh` when the database surface is included.
9. When the secrets surface is included, copy it from the map in `references/layout.md`. Append `assets/secrets/gitignore.lines` to `.gitignore`. Add the Secrets targets from `references/makefile.md`. Do not generate a private key.
10. Raise the library floors in every copied manifest, as `references/libraries.md` describes.

## Existing repository

Inventory first. Add a missing surface from the same assets. Keep a working target, app, or compose file. Add the missing help lines and recipes from `references/makefile.md`. Append any line of `assets/gitignore` that `.gitignore` lacks. When the web app is present and `apps/web/.prettierignore` is missing, copy `assets/web/.prettierignore` there. When the API, the web app, or secrets is present and `.github/workflows/check.yml` is missing, copy `assets/github/workflows/check.yml` there. Record the surfaces in `AGENTS.md`, and add the Skills section from `assets/AGENTS.md` when it is missing. Write `jig.project.yaml` from `assets/jig.project.yaml` when it is missing. When it exists, set `api`, `web`, or `database` from `none` to the asset value if this change adds that surface. When the new surface adds dependencies, raise those floors as `references/libraries.md` describes. Leave a floor the repository already had.

## Link the project

Resolve this skill's directory to its real path. The jig repository is the one that contains `.agents/skills`. Run `<jig>/bin/jig link <project>`. That writes symlinks so Cursor, Claude Code, Codex, and Antigravity in this project read the same skills. An `audit-` skill is how the project is checked later.

## Verify

From the repository root, run `make help` and confirm only the chosen surfaces are listed. `make check` is the single verify command; run it last.

- API: `cd apps/api && uv sync && uv run pytest`
- Web: `cd apps/web && npm install && npm run typecheck && npm test`
- Database, when the API is present: `make storage-up && make be-migrate`
- API, web, or secrets: `.github/workflows/check.yml` is present and its Check step is `make check`.
- Secrets: `make check` runs `python3 infra/secrets/check_store.py`. Do not run `secrets-view`.

Report the commands you ran and any failure. Do not describe a command you did not run as done.
