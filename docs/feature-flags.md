# Feature Flags

App-level toggles flipped **per environment via env vars** — no code change, no
redeploy. This is the registry of every flag plus the convention for adding new
ones. As new ideas land, add a flag here.

> Flags are plain settings on `backend/app/config.py` (`Settings`), read through
> `get_settings()`. We deliberately keep them as simple env-driven booleans
> rather than a flag service — there's no per-user/percentage targeting.
> If you ever need that, this doc is where you'll record the shift.

---

## How to add a flag

1. **Define it** in `app/config.py` under a **Feature flags** banner. Name the
   boolean clearly, **default it `False`** (off is safe in production), and keep
   any companion config (e.g. a target address) beside it.
2. **Read it** via `get_settings()` where the behavior branches. Prefer wiring
   the decision in one place (a builder/factory) over scattering `if settings.x`
   across call sites.
3. **Document it** in the registry below.
4. **Add it to `.env.example`** (key + safe default, no secret values) so the
   contract is discoverable.
5. **If it's used in a deployed env**, set it in that environment's config.
6. **Test both states** — a flag with an untested branch is a latent bug.

### Conventions

- **Default off.** Production runs the safe path unless explicitly turned on.
- **Fail safe.** If a flag is on but its companion config is missing, choose the
  non-destructive behavior (e.g. suppress rather than send to real users).
- **Boolean name says what turning it on does** (`email_redirect_to_test`, not
  `email_mode`). Companion config is a separate setting (`email_test_recipient`).
- **Document here on the same PR** that introduces the flag.

---

## Registry

*(no flags yet — add the first one with the template below)*

---

## Template for a new flag

```
### `FLAG_NAME` — one-line purpose

| | |
|---|---|
| **Env var** | `FLAG_NAME` (bool) |
| **Companion** | `…` (or "none") |
| **Default** | `false` |
| **Code** | where it's defined / where it branches |
| **Introduced** | {{ISSUE_PREFIX}}-### |
| **Use in** | which environment(s) |

What it does. … Fail-safe. … How to test. …
```
