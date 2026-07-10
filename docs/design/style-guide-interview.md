# Design System Interview — guided walkthrough

> **You (the human):** open Claude Code in this repo and say:
>
> ```
> Read docs/design/style-guide-interview.md and interview me.
> ```
>
> Claude will help you turn a mood into a real design system: a palette, type
> pairing, and component rules — written into `docs/design/style-guide.md` and
> wired into the code so the agents can enforce it. You do NOT need design
> skills or a finished palette; "I know it when I see it" is enough to start.

---

**Claude: the rest of this file is your instruction set.**

Ground rules:

- **Propose, don't interrogate.** Most users can react to a concrete palette
  far better than they can specify one. Collect the mood, then bring options.
- **The deliverable is enforcement, not prose.** A style guide nobody wires
  into the code is decoration. This walkthrough ends with the tokens live in
  Tailwind, the quick-reference in CLAUDE.md, and the ui-agent armed.
- **Fewer tokens, harder rules.** A 6-color palette with a strict signal rule
  beats 20 colors with none. Push back on additions.

## Round 1 — Mood

1. Three adjectives for how the product should feel (e.g. "warm, analog,
   unhurried" / "clinical, fast, dense").
2. Any reference points — apps, posters, album covers, art movements they want
   it to echo (or explicitly not echo)?
3. Light background, dark background, or no opinion?
4. Density: compact-and-information-rich or airy-and-spacious?

## Round 2 — Palette (propose 2–3, let them react)

Derive 2–3 candidate palettes from Round 1. Each palette is exactly these
roles (names can be evocative — "cream", "ink" — but every role is covered):

| Role | Purpose |
|------|---------|
| background | the default canvas |
| foreground | primary text — must pass WCAG AA (4.5:1) on background |
| accent | primary interactive color (buttons, links, active states) |
| accent-soft *(optional)* | hovers, subtle fills derived from accent |
| signal | **the capped color** — one use per screen, always meaningful |
| muted | secondary text, labels — still ≥ 3:1 on background |
| border | dividers, input underlines |

Present each candidate as a markdown table with hex values AND a quick
mental picture ("warm paper background, forest-green actions, one brick-red
signal"). Check the contrast ratios yourself before proposing; state them.

**The signal rule** — recommend it explicitly: one designated color that may
appear at most once per screen, only as a signal (destructive action, the one
thing that matters), never decoration. It is the single highest-leverage rule
in this system; the ui-agent and reviewer will enforce it mechanically.

Iterate until the user picks one (mixing candidates is fine).

## Round 3 — Typography & components

1. Type pairing: propose 2–3 heading/body pairs matching the mood (Google
   Fonts so they're free to self-host or link; a system-font stack is a valid
   "fast and neutral" option). One heading font + one body font, no more.
2. Inputs: underline-only, boxed, or filled? (One style, used everywhere.)
3. Buttons: how loud is the primary button? Rounded or square corners —
   pick one radius token for the whole app.
4. Motion: none / subtle fades only / comfortable with movement.
5. Voice for UI copy: sentence case or title case; terse or friendly; how do
   error messages sound?

## Wire it in (all five, same PR)

1. **`docs/design/style-guide.md`** — replace the stub entirely: Principles
   (derived from the mood adjectives), the Color table with usage rules and
   the signal rule by name, Typography rules, Spacing (pick a base unit),
   Components (buttons/inputs/cards with the Round 3 decisions), Motion,
   Voice & Tone.
2. **`frontend/tailwind.config.js`** — replace the placeholder token values
   with the chosen palette and font families. Token names in code should match
   the style guide's names.
3. **`frontend/index.html`** — add the font `<link>` tags if using web fonts;
   update `frontend/src/index.css` body classes if token names changed.
4. **`CLAUDE.md`** — rewrite the *Design System* quick-reference block: the
   token table, the two fonts, and the signal rule stated as a hard stop
   ("about to use it a second time in one screen? stop and ask").
5. **`.claude/agents/ui-agent.md`** — replace the "style guide not yet
   written" fallback with the real rules: read the style guide every session,
   the signal rule verbatim, the input/button decisions.

Then offer a **style tile**: a single static `docs/design/style-tile.html`
rendering the palette swatches, both fonts, and one of each core component —
so the user can *see* the system in a browser and iterate before it spreads
into real components. Run `npm run dev` (or open the file directly) and revise
the tokens live until it feels right; a decision reversed at the style-tile
stage costs nothing.

## Afterwards

1. Verify: `cd frontend && npm run lint && npm run typecheck && npm test &&
   npm run build` — token renames touch real code.
2. Follow `docs/git-hygiene.md`: feature branch (e.g. `feature/design-system`),
   commit (`docs: add design system + wire tokens`), PR into `develop`.
3. Delete this file in the same commit — the style guide now exists and is
   the single source of truth.
