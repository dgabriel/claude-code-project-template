# docs/design/

The design system's home. Everything visual is decided here, once, and enforced
everywhere (CLAUDE.md quick-reference, the ui-agent, the reviewer agent, and
`frontend/tailwind.config.js` all point back to this directory).

- `style-guide.md` — the single source of truth for palette, typography,
  spacing, components, motion, and voice. **Read before any frontend work.**
- `style-guide-interview.md` — guided walkthrough that turns a mood into a
  real, enforced design system (say: "Read docs/design/style-guide-interview.md
  and interview me"). Deletes itself once the style guide exists.
- Consider adding a `style-tile.html` — a single static HTML page that renders
  the palette, fonts, and core components so the design system can be seen, not
  just read. It doubles as a visual regression reference.
