# CI/CD — {{PROJECT_NAME}}

Configuration-as-code pipeline: Husky git hooks → GitHub Actions. Everything
here lives in the repo; nothing is clicked together by hand except secrets and
branch-protection rules (documented below).

Deployment is intentionally **not** wired up in this template — see
`examples/deploy-digitalocean/` for a complete worked reference (staging on a
self-managed Droplet, production on DO App Platform) you can adapt.

---

## Pipeline diagram

```
 Developer machine                GitHub
 ─────────────────                ──────

 git commit
   ├─ pre-commit  → lint-staged (eslint/prettier, ruff)
   └─ commit-msg  → commitlint (Conventional Commits)
        │
 git push
   └─ pre-push    → frontend typecheck + backend pytest
        │
        ▼
   ┌─────────────────────── feature/* ──────────────────────┐
   │  open PR → develop                                      │
   │     └─ ci.yml ──► frontend: lint · typecheck · test     │
   │                   backend:  ruff · mypy · alembic       │
   │                             round-trip · pytest+cov     │
   └─────────────────────────────────────────────────────────┘
        │ merge
        ▼
   push to develop ─► (your staging deploy — see examples/)
        │ PR develop → main, merge
        ▼
   push to main ───► (your production deploy — see examples/)
```

---

## Branch model

| Branch        | Purpose            | Trigger                          |
|---------------|--------------------|----------------------------------|
| `main`        | production-ready   | push → your prod deploy workflow |
| `develop`     | integration        | push → your staging deploy workflow |
| `feature/*`   | one unit of work   | PR → `develop` runs `ci.yml`     |

Lifecycle: `feature/*` off `develop` → PR into `develop` (CI green required) →
merge (→ staging deploy once wired) → smoke-test → PR `develop` → `main` →
production deploy.

> **Note for solo workflows:** `ci.yml` triggers on pull requests only. If you
> push straight to a branch with no PR, CI never runs — that's deliberate (it
> matches the branch discipline in `docs/git-hygiene.md`), but a
> `workflow_dispatch` trigger is included so you can run CI manually when needed.

---

## Workflows

| File                       | On                        | Does                                                       |
|----------------------------|---------------------------|------------------------------------------------------------|
| `.github/workflows/ci.yml` | PR → `main` or `develop`; manual | Frontend lint/typecheck/test; backend ruff/mypy/alembic-round-trip/pytest+cov; non-blocking dependency audits |

Deploy workflows are not shipped live; adapt them from
`examples/deploy-digitalocean/` (or write your own) and drop them into
`.github/workflows/`.

---

## Git hooks (Husky v9)

Installed via `npm install` at the repo root (the `prepare` script runs `husky`).
`git config core.hooksPath` points at `.husky/_`.

| Hook         | Runs                              | Blocks on                          |
|--------------|-----------------------------------|------------------------------------|
| `pre-commit` | `lint-staged`                     | ESLint/Prettier or ruff errors on staged files |
| `commit-msg` | `commitlint --edit`               | non-Conventional-Commit message    |
| `pre-push`   | `npm --prefix frontend run typecheck` + `pytest` | type errors or failing tests |

`lint-staged` config lives in `.lintstagedrc.mjs`:

```
frontend/**/*.{ts,tsx}  → eslint --fix, prettier --write
backend/**/*.py         → ruff check --fix, ruff format
```

> The hooks call `ruff` / `pytest` by bare name, so the backend virtualenv must
> be on PATH when you commit/push backend changes:
> `PATH="$PWD/backend/.venv/bin:$PATH" git push …`
>
> `mypy` is deliberately **not** in pre-push (speed) — it runs in CI. Run
> `cd backend && mypy app` yourself before pushing backend changes.

Conventional Commit types: `feat`, `fix`, `chore`, `ci`, `docs`, `refactor`,
`test`, `build`, `perf`, `style`, `revert`. Example: `feat(auth): add session expiry`.

---

## Branch protection checklist (configure manually in GitHub)

Branch protection does **not** travel with a template — set it up once your
repo exists. GitHub → Settings → Branches → add rules:

**`main`**
- [ ] Require a pull request before merging (≥1 approval)
- [ ] Require status checks to pass: `Frontend (lint · typecheck · test)`, `Backend (ruff · mypy · pytest)`
- [ ] Require branches to be up to date before merging
- [ ] Require conversation resolution before merging
- [ ] Do not allow bypassing the above settings
- [ ] Restrict who can push (no direct pushes; merges only)

**`develop`**
- [ ] Require a pull request before merging
- [ ] Require the same CI status checks to pass
- [ ] Require branches to be up to date before merging

**Environments** (GitHub → Settings → Environments — once deploys are wired):
- [ ] `production` — add **required reviewers** (the prod approval gate)
- [ ] `staging` — no reviewers needed (auto-deploy)

---

## Secret setup (onboarding)

### Adding a new secret (the routine)

1. Document the key (no value) in `.env.example` so the contract is discoverable.
2. If CI or a deploy workflow needs it: GitHub → Settings → Secrets and
   variables → Actions → add the repo/environment secret.
3. If the app needs it at runtime in a deployed environment, add it to that
   environment's config (see your deploy setup / `examples/deploy-digitalocean/`).
4. Never commit real secret values.

The shipped `ci.yml` needs **no secrets** — its DB credentials are throwaway
values for the ephemeral CI Postgres.

---

## Local quickstart

```bash
npm install                      # root: installs husky + commitlint, wires hooks
npm --prefix frontend install    # frontend deps
pip install -e "backend[dev]"    # backend deps (in a venv)
```

Or just run `scripts/dev-up.sh`, which does all of this plus Postgres and both
dev servers. Then normal `git commit` / `git push` exercise the hook chain
automatically.
