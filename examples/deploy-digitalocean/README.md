# DigitalOcean deploy — worked reference

A complete, production-tested deploy setup extracted from a real project
(MysteryMixClub) that used this exact workflow layer. **Nothing in this
directory is live** — it exists so you don't have to design a pipeline from
scratch. Adapt it, or replace it with your own platform's equivalent.

The shape it implements:

- **Staging** on a self-managed Ubuntu Droplet (IaaS): Nginx serves the built
  SPA and reverse-proxies `/api/` to a systemd-managed uvicorn; local Postgres;
  deploys are a `git push` to `develop` → GitHub Actions SSHes in and runs
  `deploy-staging.sh`.
- **Production** on DO App Platform (PaaS): api service + static-site frontend
  + managed Postgres + a PRE_DEPLOY migration job, deployed from `main` behind
  a manual approval gate.

Running staging on cheap IaaS while production stays on PaaS was a deliberate
cost/fidelity trade — steal the idea or simplify to one platform.

## Files

| File | What it is | Where it goes when adopted |
|------|------------|----------------------------|
| `deploy-staging.yml` | push to `develop` → SSH deploy to the Droplet | `.github/workflows/` |
| `deploy-prod.yml` | push to `main` → App Platform deploy, approval-gated | `.github/workflows/` |
| `bootstrap-droplet.sh` | one-time idempotent Droplet provisioning (packages, service user, Postgres, checkout, firewall) | `scripts/` |
| `deploy-staging.sh` | the per-deploy script the workflow runs on the Droplet (sync, migrate, restart, publish SPA) | `scripts/` |
| `api.service` | systemd unit for the FastAPI backend | `/etc/systemd/system/myapp-api.service` on the Droplet |
| `nginx-staging.conf` | Nginx site: SPA + `/api/` proxy + basic-auth gate + open `/health` | `/etc/nginx/sites-available/` on the Droplet |
| `staging.env.example` | runtime env contract for the Droplet | populate as `/etc/myapp/staging.env` |
| `app.prod.yaml` | DO App Platform spec (api + frontend + managed PG + migrate job) | `.do/app.prod.yaml` |

## Adopting the staging (Droplet) path

1. Create an Ubuntu 24.04 Droplet; point DNS at it if you have a domain.
2. Copy `bootstrap-droplet.sh` to the box and run
   `STAGING_DB_PASSWORD='…' sudo -E bash bootstrap-droplet.sh`
   (set `REPO_URL` to your repo; it clones `develop` into `/home/myapp/app`).
3. Populate `/etc/myapp/staging.env` from `staging.env.example`.
4. Install `api.service` and `nginx-staging.conf` per their header comments.
5. Move `deploy-staging.yml` into `.github/workflows/` and `deploy-staging.sh`
   into `scripts/` (committed to the repo, executable).
6. Add GitHub Actions secrets: `STAGING_HOST`, `STAGING_SSH_USER` (`myapp`),
   `STAGING_SSH_KEY` (a private deploy key whose public half is in the Droplet
   user's `authorized_keys`).
7. Give the deploy user passwordless sudo for exactly
   `systemctl restart myapp-api`.
8. Push to `develop` — the workflow deploys.

## Adopting the production (App Platform) path

1. Move `deploy-prod.yml` into `.github/workflows/` and `app.prod.yaml` into
   `.do/`; add `.do/app.yaml` to `.gitignore` (the workflow stages the spec
   there at deploy time).
2. Replace `YOUR_GITHUB_USER/YOUR_REPO` in the spec; create the app once via
   `doctl apps create --spec .do/app.prod.yaml`.
3. Add the `DIGITALOCEAN_ACCESS_TOKEN` GitHub Actions secret (write scope).
4. GitHub → Settings → Environments → `production` → add required reviewers —
   this is the manual approval gate.
5. Fill the SECRET envs (`SECRET_KEY`, etc.) in the DO dashboard or via doctl.
6. Merge `develop → main` — the workflow waits for approval, then deploys, with
   migrations running as a PRE_DEPLOY job before the new code goes live.

## Adding a new secret (the routine)

1. Document the key (no value) in `.env.example` so the contract is visible.
2. Add it to GitHub Actions secrets if a workflow needs it.
3. If the app needs it at runtime: add it to `/etc/myapp/staging.env` on the
   Droplet **and** as an `envs:` entry (`type: SECRET`) in `app.prod.yaml`,
   filling the value in the DO dashboard / `doctl`.
4. Never commit real secret values.
