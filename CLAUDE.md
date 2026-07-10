# {{PROJECT_NAME}} — Claude Code Context

<!-- If SETUP.md still exists in this repo, the project has not been bootstrapped
     yet. Stop and tell the user to run the setup first: "Read SETUP.md and run
     the setup." Everything in double curly braces is a placeholder. -->

## On Every Session Start

Run these steps before writing any code:

1. **Read the docs**
   ```
   read docs/design/style-guide.md
   read docs/technical/technical-design.md
   read docs/git-hygiene.md
   ```
   Do not proceed with any frontend work without having read the style guide.
   Do not proceed with any backend/architecture work without having read the technical design.
   Do not touch git (branch, commit, push, merge, rebase) without having read the
   git hygiene guide. These rules are non-negotiable — never improvise around a git mess.

2. **Load your sprint**
   <!-- BOOTSTRAP:issue-tracker -->
   Use the {{ISSUE_TRACKER}} integration to fetch your current issues:
   ```
   list issues from the {{PROJECT_NAME}} team, filtered to In Progress and Todo
   ```
   Summarize the active sprint in one sentence, then list the in-scope issues
   before asking what to work on.
   <!-- /BOOTSTRAP -->

3. **Confirm before acting**
   State what you're about to do and which issue it maps to.
   If it doesn't map to an open issue, flag it.

---

## Project

**{{PROJECT_NAME}}** — {{PROJECT_DESCRIPTION}}

Stack: {{STACK_SUMMARY}}

---

## Design System — Non-Negotiable

Full spec: `docs/design/style-guide.md`

<!-- BOOTSTRAP:design-tokens -->
Quick reference (never override these without reading the full guide first):

| Token | Value | Usage |
|-------|-------|-------|
| {{DESIGN_TOKENS_TABLE}} | | |

- Headings font: {{HEADING_FONT}}
- Body font: {{BODY_FONT}}

**Signal-color rule:** If your design system defines a signal/accent color with a
usage cap (e.g. "once per screen"), enforce it here by name. If you are about to
use it a second time in one screen, stop and ask.
<!-- /BOOTSTRAP -->

- Tailwind: use named tokens (defined in `frontend/tailwind.config.js`) — never
  raw hex in components

---

## Technical Architecture

Full spec: `docs/technical/technical-design.md`

Before scaffolding any new service, endpoint, or data model, read the relevant
section of the technical design. Do not introduce patterns not already established
unless you flag it first.

---

## Working Rules

- **Read before you write.** Always read a file before editing it. Never assume current state.
- **Smallest change that works.** Surgical edits only. No speculative refactors.
- **One issue at a time.** Reference the issue identifier in your first message (`{{ISSUE_PREFIX}}-##`).
- **State assumptions explicitly.** If something is ambiguous, say what you're assuming before acting.
- **No placeholder logic.** If you'd write a `// TODO`, ask instead.
- **Flag design drift.** If a request would violate the style guide, say so before proceeding.
- **Update the issue tracker when done.** When an issue is complete, note it so the status can be updated.

---

## CI/CD

Full spec: `docs/ci-cd.md`

**Branch model**

| Branch        | Purpose                       | How it deploys                          |
|---------------|-------------------------------|-----------------------------------------|
| `main`        | production-ready              | your deploy pipeline (see `examples/deploy-digitalocean/` for a worked reference) |
| `develop`     | integration / staging         | your deploy pipeline (same reference)   |
| `feature/*`   | one unit of work — open a PR  | PR → `develop` runs `ci.yml`            |

Flow: branch `feature/*` off `develop` → PR into `develop` (CI must pass) →
merge → PR `develop` → `main` for a deliberate production promotion.

**Local hook chain** (Husky v9, `core.hooksPath=.husky/_`)

- `pre-commit` → `lint-staged`: ESLint `--fix` + Prettier on staged `*.ts/tsx`;
  `ruff check --fix` + `ruff format` on staged `*.py`.
- `commit-msg` → `commitlint` enforces Conventional Commits (`.commitlintrc.json`).
- `pre-push` → frontend `typecheck` + backend `pytest`.

Re-install hooks after a fresh clone with `npm install` (runs `prepare` → `husky`).

**Known gotchas** (learned the hard way — full detail in `docs/git-hygiene.md`)

- Hooks call `ruff`/`pytest` by bare name; prefix git commands with the venv on
  PATH or they fail: `PATH="$PWD/backend/.venv/bin:$PATH" git push …`
- `mypy` runs in CI but **not** in pre-push — run `cd backend && mypy app`
  yourself before pushing backend changes or CI fails.
- Never run two test suites (or two pushes) concurrently — they share one
  Postgres test database and will deadlock.
- Never hand-resolve a squash-merge conflict; rebase the branch onto `develop`
  first, and diff branch vs `develop` before deleting any branch.
- Create the feature branch **before** writing any code; one branch at a time.

---

## Docs Map

```
docs/
  design/
    style-guide.md          ← Read before ANY frontend work
  technical/
    technical-design.md     ← Read before ANY backend/arch work
  prd/                      ← Product requirements
  discovery/                ← Research and early decisions
  qa/                       ← Test plans and manual test findings
  security/                 ← Security audits and checklists
  ci-cd.md                  ← Pipeline, branch model, onboarding secrets
  git-hygiene.md            ← Read before ANY git work. Non-negotiable git rules
  feature-flags.md          ← Env-driven feature flags: registry + how to add one
```

---

## Session Checklist

- [ ] Read `docs/design/style-guide.md`
- [ ] Read `docs/technical/technical-design.md`
- [ ] Read `docs/git-hygiene.md`
- [ ] Fetched active issues
- [ ] Confirmed which issue we're working on today
- [ ] Stated one-sentence sprint goal back to user
