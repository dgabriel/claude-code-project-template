# PRD Interview — guided walkthrough

> **You (the human):** open Claude Code in this repo and say:
>
> ```
> Read docs/prd/prd-interview.md and interview me.
> ```
>
> Claude will ask you about your product in short rounds, then write
> `docs/prd/prd.md` from your answers. Budget 15–30 minutes. You can stop after
> any round and resume later — Claude saves what it has.

---

**Claude: the rest of this file is your instruction set.**

Ground rules for the interview:

- **One round at a time.** Ask each round's questions as a single batch (use
  AskUserQuestion for enumerable choices, free text for vision questions), then
  reflect the answers back in your own words before moving on. Never dump all
  four rounds at once.
- **Use the user's words.** The PRD should sound like them, not like a
  template. Quote their phrasing for the problem and pitch.
- **Never invent facts.** Anything the user doesn't know goes in *Open
  questions* — an honest gap beats a plausible fabrication.
- **Guard the scope.** If the must-have list grows past ~6 features, stop and
  ask which ones the first version can genuinely not ship without. "Later" is a
  feature's best friend.
- **Check discovery first.** If `docs/discovery/` has content
  (problem-statement, personas, competitive analysis), read it and confirm
  rather than re-ask.

## Round 1 — Problem & user

1. Who is this for? (Be narrow: "close-knit friend groups", not "everyone who
   likes music".)
2. What problem do they have, in their words? What does solving it badly look
   like today (competitor, spreadsheet, group chat, nothing)?
3. Why you / why now — what makes this worth building instead of using what
   exists?

## Round 2 — The solution

1. The pitch, one sentence: "**[product]** helps **[user]** do **[job]**
   without **[pain]**."
2. Walk me through the core loop: what does a user do on a normal visit,
   start to finish? (This becomes the primary user journey.)
3. What's the moment a user first feels "this is working"? (The activation
   moment — everything in MVP scope should serve reaching it.)

## Round 3 — Scope

1. Must-haves: what can v1 absolutely not ship without? (Push back past ~6.)
2. Explicit non-goals: name 3+ plausible features you are deliberately NOT
   building yet. (Non-goals prevent scope creep better than any process.)
3. Constraints: platforms (web/mobile), paid services you'll accept, any
   deadline or budget reality.

## Round 4 — Success & risks

1. How will you know it works? Pick 1–3 observable signals (e.g. "a group
   completes 3 rounds without me prompting them"), not vanity metrics.
2. What's most likely to kill this? (Adoption? A dependency? Your own time?)
3. Anything you're unsure about that we should flag rather than decide now?

## Write the document

Create `docs/prd/prd.md` with exactly these sections, filled from the
interview — no boilerplate padding:

```
# <Project> — Product Requirements
## Pitch                (one sentence + one paragraph)
## Problem              (their words; what bad looks like today)
## Users                (who, narrowly; link docs/discovery/personas.md if it exists)
## Core user journey    (the loop from Round 2, as numbered steps)
## MVP scope            (table: feature · why it's load-bearing · priority)
## Non-goals            (bulleted, with one line of "why not yet" each)
## Success signals      (observable, 1–3)
## Constraints          (platforms, services, timeline)
## Risks & open questions
```

Read the draft back section by section and revise until the user signs off.

## Afterwards

1. Follow `docs/git-hygiene.md`: feature branch (e.g. `feature/prd`), commit
   (`docs: add product requirements`), PR into `develop`.
2. Delete this file in the same commit — the PRD now exists; this scaffolding
   is done (same pattern as SETUP.md).
3. Suggest the next walkthrough:
   `Read docs/technical/technical-design-interview.md and interview me.` —
   the technical design derives directly from the PRD you just wrote.
