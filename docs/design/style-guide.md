# {{PROJECT_NAME}} — Style Guide

<!-- This is a structured stub. Fill it in (or have Claude fill it in during
     SETUP.md bootstrap) before doing any UI work. Until it has real tokens,
     the ui-agent is instructed to stop and flag rather than invent design.

     Guided walkthrough (no design skills needed): open Claude Code and say
     "Read docs/design/style-guide-interview.md and interview me."
     It turns a mood into a palette + type pairing and wires the tokens into
     Tailwind, CLAUDE.md, and the ui-agent. -->

> One line describing the visual inspiration / mood of the product.

---

## Principles

1. **Restraint over decoration.** Every element earns its place.
2. **Breathing room is structure.** Whitespace is not emptiness; it's the grid.
3. *(add 2–4 principles that capture the design's point of view)*

---

## Color

<!-- BOOTSTRAP:design-tokens -->
| Name   | Hex       | Role                                            |
|--------|-----------|-------------------------------------------------|
| {{TOKEN_NAME}} | `{{HEX}}` | Primary background                      |
| {{TOKEN_NAME}} | `{{HEX}}` | Primary text, headings                  |
| {{TOKEN_NAME}} | `{{HEX}}` | Primary accent                          |
| {{TOKEN_NAME}} | `{{HEX}}` | Signal color — one use per screen (optional but recommended) |
| {{TOKEN_NAME}} | `{{HEX}}` | Secondary text, labels, placeholders    |
| {{TOKEN_NAME}} | `{{HEX}}` | Dividers, borders                       |
<!-- /BOOTSTRAP -->

Every color must also exist as a named token in `frontend/tailwind.config.js` —
components use token names, never raw hex.

### Usage rules

- If you define a **signal color**, cap it: at most one use per screen, always
  as a signal (a warning, a destructive action, the one thing that matters),
  never as decoration. This single rule does more for visual coherence than
  any other.
- *(add rules for how surfaces, hovers, and states use the palette)*

---

## Typography

| Use      | Font              |
|----------|-------------------|
| Headings | {{HEADING_FONT}}  |
| Everything else | {{BODY_FONT}} |

### Rules

- No fonts outside this table under any circumstances.
- *(weights, letter-spacing, casing conventions)*

---

## Spacing

*(base unit, scale, page gutters, section rhythm)*

---

## Components

### Buttons

*(variants, states, when each is allowed)*

### Inputs

*(style — e.g. underline-only vs boxed — states, validation display)*

### Cards

*(structure, borders, hover behavior)*

---

## Motion

*(what animates, durations, what never animates)*

---

## Voice & Tone (UI copy)

*(casing, punctuation, personality; error-message conventions)*
