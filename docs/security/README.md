# docs/security/

Security audits and checklists, one doc per concern, re-run at meaningful
milestones (before a beta, after an auth change). Artifact types that have
proven useful:

- `authorization-audit.md` — for every endpoint: who may call it, where the
  check lives, and proof it's tested. The table format makes gaps visible.
- `input-sanitization.md` — every user-supplied field and how it is validated
  before touching the database or being rendered.
- `dependency-audit.md` — findings from `npm audit` / `pip-audit` triage (both
  run non-blocking in CI on every PR) and the decisions taken on each advisory.
