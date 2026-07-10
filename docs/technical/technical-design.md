# {{PROJECT_NAME}} — Technical Design

<!-- This is a structured stub. Fill it in as the architecture takes shape.
     The agents (developer, reviewer, tester) read this before any backend or
     architecture work — an empty section is a signal to flag, not to invent.

     Guided walkthrough: open Claude Code and say
     "Read docs/technical/technical-design-interview.md and interview me."
     (best run after the PRD exists — see docs/prd/). -->

## Overview

*(one paragraph: what the system is, its major moving parts, and how they talk)*

## Architecture

- **Backend:** Python / FastAPI (`backend/`) — async SQLAlchemy on Postgres,
  Alembic migrations, pydantic-settings configuration.
- **Frontend:** React / TypeScript / Vite / Tailwind (`frontend/`) — talks to
  the API via `VITE_API_BASE_URL`.
- **Local infra:** Postgres via `docker-compose.yml`; app processes run on the
  host (`scripts/dev-up.sh`).

*(replace/extend as your architecture diverges from the skeleton)*

## Data model

*(entities, relationships, and the invariants that must hold. Every model change
ships with an Alembic migration — CI proves upgrade → downgrade → upgrade on
every PR.)*

## API conventions

- Routers live in `backend/app/routers/`, one module per resource.
- *(URL structure, versioning, pagination, error envelope, status-code rules)*

## Auth

*(how identity works: sessions/tokens, where checks live, what is public)*

## Configuration

All runtime config comes from environment variables via
`backend/app/config.py` (`Settings`, cached by `get_settings()`). Every new
setting is documented in `.env.example`. Feature flags follow
`docs/feature-flags.md`.

## Testing strategy

- Backend: pytest against a real Postgres test database (`*_test`), async
  fixtures in `tests/conftest.py`. One suite at a time — the test DB is shared.
- Frontend: Vitest + Testing Library, behavior over implementation details.
- *(what must be covered before a PR merges; see the tester agent)*
