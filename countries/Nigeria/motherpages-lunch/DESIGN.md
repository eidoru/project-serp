# Nigeria design system (nigeria.knowlesti.com) · Lunch Mother Page

Written at setup (2026-12-03). The current look only. **No mock-ups** for this product. **Since Tweaks 5 (2026-12-16) the
structure is the lunch checklist's (`rules/lunch-mother-checklist.md`) in the signed-off layout A** (below, *Look*); the
theme A palette stays. What follows about the leadership structure is how the page was built until then. User, 2026-12-03: *"you base your
page structure on the leadership page … for lunch talks, the overall "theme" of the web page is wholly different from
both pages. That means, it has a different color palette, different card layouts, but the overall structure of the
page is similar."* So: the **structure** is the Nigeria leadership mother page's, read at build time from
`countries/Nigeria/motherpages-leadership/build-page.py` by `shared/tools/kti_mother.py` (`ml-` → `mlt-`); the
**colours** are this page's own theme, applied to all of it by `recolour=theme` (the `THEME` table below); the **card
layouts** are this page's own layer, modelled on the Afghanistan lunch page's parts
(`products/motherpages-lunch/reference/afghanistan-lunch-reference.html`).

## Theme: **A · Midnight & tangerine, picked** (user, 2026-12-03, Intake command: "Theme: palette A")
Proposed at setup with B and C (kept below for the record). The Nigeria leadership and corporate pages are **deep green
`#034836` + amber `#E3A21A` on pale green `#F9FBFA`**: a theme must share none of those families. Contrast checked (WCAG,
2026-12-03; rechecked at Intake for A: white on primary 4.83 · accent on white 5.58 / on cream 5.31 · sunflower on deep
9.38 · body 11.29 · muted 5.42 on cream, 5.03 on tint · area accents on white: teal 5.21, berry 5.85, indigo 6.49, gold
4.73, tangerine 4.83). **Gold `#9A6A00` is exactly 4.5:1 on cream `#FFF8F2`:** use it as text only on white (or as a
mark, not text) — and tangerine on cream is 4.59, fine for text ≥ 14px.

Preview (2026-12-03, user asked for one): private artifact *Lunch Theme A*, https://claude.ai/artifact/PVUgGfaRY8ihs2UuSmY7FN
(hero, swatches, featured cards, topic directory, benefit cards, CTA band, side by side with the green pages' colours).

Swatch line (A): ■ `#1B2440` midnight · ■ `#C8461B` tangerine · ■ `#FFC043` sunflower · ■ `#FFF8F2` warm cream ·
■ `#0B7A70` teal · ■ `#B4316B` berry · ■ `#4A4FC7` indigo · ■ `#9A6A00` gold.

| | A · Midnight & tangerine (default) | B · Afghanistan's violet | C · Teal & coral |
|---|---|---|---|
| Deep (hero, bands, panel) | `#1B2440` / `#111833` | `#252A48` / `#161934` | `#0F3B44` / `#0A2A31` |
| Primary (buttons; white text on it) | `#C8461B` (4.8:1) | `#7A3FE4` (5.7:1) | `#BF4A36` (4.9:1) |
| Accent text (H2 second half) | `#B93E14` (5.6:1 on white) | `#642EC2` | `#B8402E` |
| Highlight (on deep: H1 country, pill) | `#FFC043` (9.4:1 on `#1B2440`) | `#F5A524` | `#FFD166` |
| Backgrounds (page · tint · line) | `#FFF8F2` · `#FDEEE3` · `#F1DFD2` | `#F6F3FE` · `#EDE6FD` · `#E0D5FA` | `#F4FAF9` · `#E3F1EF` · `#CFE3E0` |
| Text (headings · body · muted) | `#1B2440` · `#3A3542` (11.3:1) · `#6B6470` (5.7:1) | `#101226` · `#383A50` · `#61637C` | `#0F2A30` · `#33464A` · `#5E6F72` |
| Area accents | tangerine `#C8461B` · teal `#0B7A70` · berry `#B4316B` · indigo `#4A4FC7` · gold `#9A6A00` | as the Afghanistan page | coral `#BF4A36` · ocean `#1F6FA8` · plum `#7A3E8E` · mustard `#9A6A00` · slate `#4A5A6A` |
| Why | warm lunchtime colours, far from green + amber; a clear second look on the same site | the knowlesti.com lunch page's own look: the two lunch pages would match | calm and fresh; teal is near the leadership green's family, so less distinct than A |

## Look (since Tweaks 5, 2026-12-16: layout A in theme A)
User, 2026-12-16: *"The webpage still follows the outdated sectionings. Apply the new one."* The page is Czech Republic's
signed-off lunch page (live 86, b9fb3f31: the Mauritius layout after review) converted by `from-czech.py` (a record of
that paste, never re-run over tweaks); `build-page.py` is the old leadership-based builder, kept for the record only.
- **Sections:** hero (midnight, photo right edge, sunflower pill, H1 with "in Nigeria" in sunflower, tagline, intro,
  **Browse All Talks** · **Help Me Choose a Talk** → `#mlt-enquire`; no search and no facts row under the buttons:
  both removed in the Tweaks 5 follow-ups, user 2026-12-16), ending under its buttons · **the area tiles**
  (`section#mlt-areas.mlt-areasS`, a section of its own since the Tweaks 6 follow-up, user: *"its own section, not the
  hero, and center align them"*): a page-width white band, a 3px tangerine-and-sunflower rule on top, a line under it;
  17 white tiles (since 2026-12-16, user: "beautify the category icons": a **Style D** icon, two-tone in the area's
  tone, 34px on a 56px soft tile of the tone, Qatar's icon set; the navy label kept whole, no count, a 3px tone foot) in
  **centred** rows of 9 · 6 · 4 · 3 (a short last row in the middle) · **the library** (`#mlt-topics`, tangerine tint panel: a light search card with one
  area control in one rounded white bar (Tweaks 5 follow-up: the search left, a cream capsule
  with a grid icon, the area and its count that opens a white list with a colour bar per area, the chosen one midnight;
  the 9 pills hidden as the script's state; 28px under it), four-column talk cards of one fixed size with a tinted head; the pager
  = arrows around a fixed window of 9 sliding dots, no "Page n of N": Pager 2, 2026-12-16) · **help cards** (3; the middle one → the Customized page; the others → `#mlt-enquire`) · **facts band** (midnight
  over the skyline stand-in; Tweaks 6, as Columbia's: "At a Glance", H2 "230+ Topics. Countless Learning Possibilities.",
  the line "Short sessions. Practical ideas. Flexible delivery.", 6 facts, then **How a lunch talk works**: 4 numbered glass
  steps with sunflower circles, 2 columns, 1 at ≤ 560px; no area list) · **Get in Touch** (Tweaks 5 follow-up: Qatar's section
  in theme A: warm sand panel, form card with 3 badges and form 11887; side card `aside.mlt-es` with a midnight head,
  email + website tiles, "What happens next" down the card as 3 cream step cards (the tangerine number centred on
  each, the step's name and one line; Tweaks 6 follow-up, user: "Option A but center align the numbers"), trust line, motto
  on a tangerine tint; the blocks spread evenly to the form's height, `aside.mlt-es.mlt-esA`) · the site footer.
- **Fonts:** Plus Jakarta Sans 700/800 heads (`--hf`), Inter text.
- **Colours** (wrapper variables keep the Czech slot names): `--deep #111833` · `--navy #1B2440` · `--navy2 #26315A` ·
  `--red`/`--orange` tangerine `#C8461B` (primary; dark `#A63A15`) · `--gold`/`--sky` sunflower `#FFC043` (on midnight) ·
  `--gold2` gold `#9A6A00` · `--blue`/`--czblue` indigo `#4A4FC7` · `--cream #FFF8F2` · `--aqua`/`--band2 #FFF3EA` ·
  `--line #F1DFD2` · `--ink #1B2440` · `--muted #6B6470`; eyebrows accent `#B93E14`.
- **Areas** (Tweaks 6, 2026-12-16, user: *"Follow Qatar's categories"*): **Qatar's 17** (a1–a17, Qatar's order and
  words; each talk by name from Qatar's `talk-catalogue.md`; `t6-areas.py`): Leadership 16 · Communication 17 · Feedback 8 ·
  Networking 21 · Productivity 18 · Learning 25 · Mindset 19 · Well-being 18 · HR & Workplace 24 · Project Management 18 ·
  Sales 11 · Compliance 9 · Creativity 8 · Technology 4 · AI & Digital 6 · Customer Service 6 · Finance 3 (231). Tones:
  theme A's 8 area colours spread so no neighbours match: indigo `#4A4FC7` Leadership, Technology · tangerine `#B93E14`
  Communication, Customer Service · berry `#B4316B` Feedback, Sales · teal `#0B7A70` Networking, Well-being, AI & Digital ·
  gold `#8F6400` Productivity, Finance · plum `#7A3E8E` Learning, Creativity · ocean `#1F6FA8` Mindset, Project Management ·
  cocoa `#7A4E2D` HR & Workplace, Compliance (white text ≥ 4.7:1). Icons: the page's 24px line glyphs (`mlt-gl`), one per
  area (the hidden area list); the tiles use Qatar's Style D set (compass, chat, dialogue, network, hourglass, book,
  mindset, heart, people, kanban, chart, shield-check, bulb, monitor, robot, headset, coins). Before (Tweaks 5): the
  layout's 8 merged areas.
- **Photos:** IMG-01 hero = 11912 (`object-position:50% 35%`) · BG-02 facts band = stand-in 8500 (skyline).
- **Report filters:** `{buttons: '.mlt-lvM__chips button', items: '.mlt-mc'}`.
