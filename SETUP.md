# Project Setup (Claude-driven bootstrap)

> **You (the human):** open Claude Code in this repo and say:
>
> ```
> Read SETUP.md and run the setup.
> ```
>
> Claude will interview you, rewrite every placeholder, verify the result, and
> delete this file. Nothing else in this repo needs hand-editing.

---

**Claude: the rest of this file is your instruction set.** Work through the four
phases in order. Do not skip the verification phase, and do not delete this file
until its exit contract passes.

## How this template is parameterized

- **`{{TOKEN}}` placeholders** appear in prose files (CLAUDE.md, agents, docs).
  They never appear in executable code.
- **The literal string `myapp`** is the project slug in everything that must run
  before bootstrap: package names, database names, docker-compose, ci.yml,
  dev-up.sh, page titles. `grep -rni myapp` finds every rename site.
- **`<!-- BOOTSTRAP:name --> … <!-- /BOOTSTRAP -->` blocks** mark sections you
  rewrite wholesale rather than token-substitute. Remove the marker comments as
  you rewrite each block.

## Phase 1 — Interview

Ask the user (one batch, confirm the answers back before proceeding):

1. **Project name** (display, e.g. "PhotoLog") — and derive a **slug**
   (lowercase, no spaces, safe as a package/db/dir name, e.g. `photolog`).
   Confirm the derived slug.
2. **Description** — one paragraph for CLAUDE.md, one line for the README.
3. **Stack** — keep FastAPI + React (recommended; every gate is verified for
   it), or replace a side. *If replacing:* warn that this path is experimental —
   you will delete that skeleton and rewrite the matching gates
   (`.lintstagedrc.mjs` globs/commands, `.husky/pre-push`, the corresponding
   `ci.yml` job, `scripts/dev-up.sh` start functions), but the rewritten gates
   start unverified; the first commit/push/PR is their first real test. Do not
   promise tool parity for other languages — ask what linter/test runner to use.
4. **Issue tracker**:
   - **Linear** — keep `.mcp.json`; ask for the team name and issue prefix
     (e.g. `ABC`). Remind the user to set `LINEAR_API_KEY` in their environment.
   - **GitHub Issues** — delete `.mcp.json`; rewrite the CLAUDE.md
     `BOOTSTRAP:issue-tracker` block to use `gh issue list`.
   - **None** — delete `.mcp.json`; remove the "Load your sprint" step and the
     "Update the issue tracker" working rule; use `TASK` as the issue prefix in
     branch-name examples.
5. **Branch model** — `develop` + `main` (default, what the docs assume) or
   main-only. *If main-only:* remove `develop` from `ci.yml` branches, rewrite
   the branch-model tables in CLAUDE.md and docs/ci-cd.md, adjust
   docs/git-hygiene.md rules 2/3/7/8 to speak of `main` + feature branches, and
   remove `checkout_develop`/`pull_latest` develop logic from scripts/dev-up.sh.
6. **Design tokens** — does the user have a palette/fonts now?
   - **Yes** — collect: token name + hex + role for each color (recommend
     one **signal color** with a once-per-screen cap), heading font, body font.
   - **Not yet** — leave docs/design/style-guide.md as a stub; rewrite the
     `BOOTSTRAP:design-tokens` blocks in CLAUDE.md and ui-agent.md to say the
     style guide is not yet written and UI work must be flagged first.
     (Deferring is a fine choice — there's a guided walkthrough for later:
     `docs/design/style-guide-interview.md`, offered in Phase 5.)
7. **License holder** — name for the MIT LICENSE copyright line (or a different
   license; replace LICENSE accordingly).

## Phase 2 — Rewrite

Work through this inventory top to bottom. "slug-rename" = replace `myapp` with
the slug (match case-insensitively; `myapp API` → "<Name> API" where prose).

| File | What changes | How |
|------|--------------|-----|
| `CLAUDE.md` | name/description/stack/prefix tokens; `BOOTSTRAP:issue-tracker` block; `BOOTSTRAP:design-tokens` block (fill the quick-reference table + fonts from the style guide, or the "not yet written" fallback); delete the bootstrap warning comment at the top | tokens + blocks |
| `README.md` | replace the template README with a project README (template: name, one-line pitch, quick start via `scripts/dev-up.sh`, docs map pointer, stack list). Keep a one-line credit: "Started from [claude-code-project-template](https://github.com/dgabriel/claude-code-project-template)." | regenerate |
| `.claude/agents/developer.md` | name + prefix tokens; `BOOTSTRAP:stack` block (only if stack changed) | tokens + block |
| `.claude/agents/reviewer.md` | name token | tokens |
| `.claude/agents/tester.md` | name token; `BOOTSTRAP:stack` block (only if stack changed) | tokens + block |
| `.claude/agents/ui-agent.md` | name token; `BOOTSTRAP:design-tokens` block (real rules if tokens provided, "flag before UI work" if deferred) | tokens + block |
| `docs/design/style-guide.md` | title token; `BOOTSTRAP:design-tokens` table filled with real tokens (or leave stub + note) | tokens + block |
| `docs/technical/technical-design.md` | title token | tokens |
| `docs/ci-cd.md` | title token; branch-model table if main-only | tokens |
| `docs/git-hygiene.md` | `{{issue-prefix}}` in the branch example; rules 2/3/7/8 if main-only | tokens |
| `docs/feature-flags.md` | `{{ISSUE_PREFIX}}` in the flag template | tokens |
| `package.json` (root) | `"name"` | slug-rename |
| `backend/pyproject.toml` | `name`, `description` | slug-rename |
| `backend/app/config.py` | default `database_url` | slug-rename |
| `backend/app/main.py` | FastAPI `title` | slug-rename |
| `backend/tests/conftest.py` | `TEST_ASYNC_DATABASE_URL` + docstring | slug-rename |
| `frontend/package.json` | `"name"` | slug-rename |
| `frontend/index.html` | `<title>` | slug-rename |
| `frontend/src/App.tsx` + `App.test.tsx` | heading text (remove the "read SETUP.md" line); keep the test asserting the new heading | regenerate |
| `frontend/tailwind.config.js` | replace placeholder token names/values with the real palette (only if tokens provided); keep the "no raw hex in components" comment | regenerate |
| `docker-compose.yml` | container/user/db/volume names + initdb comment | slug-rename |
| `docker/initdb/01-create-databases.sql` | database name + comments | slug-rename |
| `.github/workflows/ci.yml` | DB creds/names in env, service, alembic step | slug-rename |
| `scripts/dev-up.sh` | the identity vars at the top (`APP_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) | slug-rename |
| `.env.example` | header + example DATABASE_URL | slug-rename |
| `.mcp.json` | keep (Linear) or delete (otherwise) | per interview |
| `LICENSE` | copyright holder/year | per interview |
| `examples/deploy-digitalocean/*` | slug-rename throughout (they are inert reference files, but leaving `myapp` in them fails the exit contract). Ask whether to keep `examples/` at all; delete it if the user doesn't want it | slug-rename / delete |

## Phase 3 — Verify

0. If `backend/.env` or `frontend/.env.local` exist (created by a pre-bootstrap
   `scripts/dev-up.sh` run — they're gitignored, so greps and the inventory
   miss them), delete them; the next dev-up run regenerates both with the new
   names. Likewise `docker compose down -v` if the Postgres volume was created
   pre-rename, so initdb re-creates the databases under the new slug.
1. Re-run installs so lockfiles pick up the renamed package names:
   `npm install` (root), `cd frontend && npm install`.
2. Backend gates (needs Docker running; `docker compose up -d db` first):
   ```
   cd backend && python3 -m venv .venv        # if not already present
   .venv/bin/pip install -e ".[dev]"
   PATH="$PWD/.venv/bin:$PATH" bash -c 'ruff check . && ruff format --check . && mypy app && pytest -q'
   ```
3. Frontend gates: `cd frontend && npm run lint && npm run typecheck && npm test && npm run build`.
4. **Exit contract** — all three must come back empty (excluding
   `node_modules`, `.venv`, `dist`, `.git`):
   ```
   grep -rnE '\{\{[A-Za-z_-]+\}\}' --exclude-dir={node_modules,.venv,dist,.git} .
   grep -rn 'BOOTSTRAP' --exclude-dir={node_modules,.venv,dist,.git} .
   grep -rni 'myapp' --exclude-dir={node_modules,.venv,dist,.git} .
   ```
   (The first pattern deliberately doesn't match GitHub Actions `${{ … }}`
   expressions — those contain spaces and belong there. If the slug itself
   contains "myapp", adjust the last grep accordingly.)

## Phase 4 — Cleanup

1. Delete `SETUP.md`.
2. Confirm `git remote -v` points at the user's repository. ("Use this
   template" on GitHub already does; if the user *cloned the template
   directly*, help them point `origin` at their own new repo instead.)
3. Make the initial commit — this exercises the hook chain end to end:
   ```
   PATH="$PWD/backend/.venv/bin:$PATH" git add -A
   PATH="$PWD/backend/.venv/bin:$PATH" git commit -m "chore: bootstrap <slug> from claude-code-project-template"
   ```
4. If using develop+main: `git checkout -b develop` and push both branches.
   Remind the user to configure branch protection — the checklist is in
   `docs/ci-cd.md` (protection settings do not travel with a template).
## Phase 5 — Foundation documents (offer, don't force)

The repo now runs, but three foundation docs are still stubs — and the agents
treat empty stubs as "stop and flag", so filling them in unlocks real feature
work. Each has a guided, interview-style walkthrough that survives this file's
deletion; offer to run them now, in this order (each builds on the last):

1. **PRD** — `Read docs/prd/prd-interview.md and interview me.`
   (~20 min: problem, users, core loop, MVP scope, non-goals, success signals.)
2. **Technical design** — `Read docs/technical/technical-design-interview.md
   and interview me.` (Claude derives a data model / auth / API proposal from
   the PRD and confirms the open decisions.)
3. **Design system** — `Read docs/design/style-guide-interview.md and
   interview me.` (Turns a mood into a palette + type pairing, wired into
   Tailwind, CLAUDE.md, and the ui-agent — no design skills needed.)

"Later" is a valid answer for any of them; each interview file explains how to
start it in a fresh session, and each deletes itself once its document exists.
If the user is done for now, suggest starting the first feature branch when
they return.
