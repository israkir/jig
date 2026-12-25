---
name: new-project
description: "Scaffolds a working API, web app, Postgres database, or encrypted secrets with one verify command and CI. Use when the user asks to start a project or add one of those parts to a repository."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: build
---

# New project

Scaffold only the surfaces the user asked for. The files to copy are in this skill. Read `references/layout.md` and `references/makefile.md` before writing anything. When a surface declares libraries, read `references/libraries.md` before Verify.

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

Choose `{{web_port}}`, `{{api_port}}`, and `{{db_port}}` as Ports in `references/layout.md` describes, so the project runs beside the others on this machine.

## New repository

The repository has none of these surfaces yet.

1. Copy the files for each chosen surface from `assets/`. The map is in `references/layout.md`. When the API or the web surface is included, follow the source-structure standard that `references/layout.md` cites. When the database surface is included, follow the database standard that `references/layout.md` cites.
2. Replace `{{slug}}`, `{{db}}`, `{{title}}`, and the three port tokens in every copied file.
3. Copy `assets/Makefile` to `Makefile`. Remove every target the project does not have, using the trim list in `references/makefile.md`.
4. Write `AGENTS.md` from `assets/AGENTS.md` and `CLAUDE.md` from `assets/CLAUDE.md`. Replace `{{surfaces}}` with the chosen surfaces. Put the section from `../audit-agent-setup/assets/working-agreement.md` in place of `{{working_agreement}}`, so every agent works the same way. Keep the Commands, Verify, How to work, Conventions, Rules, and Exceptions sections.
5. Copy `assets/gitignore` to `.gitignore` and `assets/README.md` to `README.md`.
6. When the API, the web app, or secrets is included, copy `assets/github/workflows/check.yml` to `.github/workflows/check.yml`.
7. `chmod +x postgres/initdb/00-init-database.sh` when the database surface is included.
8. When the secrets surface is included, copy it from the map in `references/layout.md`. Append `assets/secrets/gitignore.lines` to `.gitignore`. Add the Secrets targets from `references/makefile.md`. Do not generate a private key.
9. Raise the library floors in every copied manifest, as `references/libraries.md` describes.

## Existing repository

Inventory first. Add a missing surface from the same assets. Keep a working target, app, or compose file. Add the missing help lines and recipes from `references/makefile.md`. Append any line of `assets/gitignore` that `.gitignore` lacks. When the web app is present and `apps/web/.prettierignore` is missing, copy `assets/web/.prettierignore` there. When the API, the web app, or secrets is present and `.github/workflows/check.yml` is missing, copy `assets/github/workflows/check.yml` there. Record the surfaces in `AGENTS.md`. When the new surface adds dependencies, raise those floors as `references/libraries.md` describes. Leave a floor the repository already had.

## Verify

From the repository root, run `make help` and confirm only the chosen surfaces are listed. `make check` is the single verify command; run it last.

- API: `cd apps/api && uv sync && uv run pytest`
- Web: `cd apps/web && npm install && npm run typecheck && npm test`
- Database, when the API is present: `make storage-up && make be-migrate`
- API, web, or secrets: `.github/workflows/check.yml` is present and its Check step is `make check`.
- Secrets: `make check` runs `python3 infra/secrets/check_store.py`. Do not run `secrets-view`.

Then start what was created and load `GET /api/health` or the home page once. Stop what you started.

Report the ports you chose, the commands you ran, and any failure. A command you did not run is not done.
