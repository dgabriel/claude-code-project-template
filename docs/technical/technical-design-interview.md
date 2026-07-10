# Technical Design Interview — guided walkthrough

> **You (the human):** open Claude Code in this repo and say:
>
> ```
> Read docs/technical/technical-design-interview.md and interview me.
> ```
>
> Claude will derive most of the design from your PRD and confirm the genuinely
> open decisions with you, then fill in `docs/technical/technical-design.md`.
> Best run *after* the PRD exists; budget 15–30 minutes.

---

**Claude: the rest of this file is your instruction set.**

Ground rules:

- **Read first, ask second.** Read `docs/prd/prd.md` (if it doesn't exist,
  offer to run the PRD interview first — designing architecture before product
  is backwards). Derive a proposal from it and present that for confirmation;
  don't ask the user to design their own database.
- **Smallest architecture that serves the PRD.** The skeleton's patterns —
  FastAPI routers, async SQLAlchemy on Postgres, Alembic migrations,
  pydantic-settings, env-driven feature flags — are the default. Deviating from
  them (queues, caches, extra services, websockets) requires a named PRD
  feature that demands it. When in doubt, leave it out and note it under
  *Deliberate simplifications*.
- **Decisions include rejected alternatives.** One line each: "X over Y
  because Z". Future sessions (and future agents) need the why, not just the
  what.
- **Never invent requirements.** Unknowns go in the doc as open questions.

## Round 1 — Data model (propose, then confirm)

From the PRD's core journey, draft the entities: name, key fields,
relationships, and the invariants that must hold (uniqueness, ownership,
state transitions). Present as a table + a short relationship sketch. Ask:

1. Does this match your mental model? What's missing or overbuilt?
2. Which data is user-generated vs derived? Anything that must be immutable
   or auditable?
3. Any deletion/privacy requirements (hard delete, soft delete, export)?

## Round 2 — Auth & access

1. How do users sign in? (Magic link, password, OAuth provider, none-yet —
   recommend the simplest that fits the PRD's users.)
2. Who can see/do what? Sketch the roles and the one sentence per role that
   defines its boundary.
3. Is anything public/unauthenticated?

## Round 3 — API & integrations

1. From the MVP scope, list the API resources and their operations. Confirm
   URL conventions (the skeleton default: one router per resource under
   `backend/app/routers/`, plural nouns, standard status codes).
2. External services (email, payments, third-party APIs)? For each: is it
   load-bearing or an optional enhancement? Optional integrations must degrade
   gracefully when unconfigured (document the fallback).
3. Anything that can't be request/response — background jobs, scheduled work,
   real-time updates? (Prefer polling and cron-style jobs before reaching for
   websockets or queues.)

## Round 4 — Operations

1. Where will this deploy? (See `examples/deploy-digitalocean/` for the worked
   reference; "undecided" is a fine answer — note it.)
2. Expected scale, honestly (10 users? 1,000?). Design for that, not for the
   dream — note the first thing that would break at 10× as a known limit.
3. What must never be lost (backup expectations), and what's the tolerance for
   downtime?

## Write the document

Fill in `docs/technical/technical-design.md` — keep its existing section
structure (Overview, Architecture, Data model, API conventions, Auth,
Configuration, Testing strategy) and add two sections at the end:

```
## Decisions            (X over Y because Z — one line each)
## Deliberate simplifications & open questions
```

Concrete rules for the content:

- Every entity in *Data model* notes its invariants; every model change ships
  with an Alembic migration (CI proves upgrade → downgrade → upgrade).
- *Configuration* lists every new env var this design implies — add each to
  `.env.example` in the same PR.
- *Testing strategy* names what must be covered before an MVP feature merges
  (the tester agent reads this).

Read the draft back section by section and revise until the user signs off.

## Afterwards

1. Follow `docs/git-hygiene.md`: feature branch (e.g. `feature/technical-design`),
   commit (`docs: add technical design`), PR into `develop`.
2. Delete this file in the same commit — the design doc now exists.
3. If the style guide is still a stub, suggest the last walkthrough:
   `Read docs/design/style-guide-interview.md and interview me.`
