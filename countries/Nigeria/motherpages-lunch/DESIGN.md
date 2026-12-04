# Nigeria design system (nigeria.knowlesti.com) · Lunch Mother Page

Written at setup (2026-12-03). The current look only. **No mock-ups** for this product. User, 2026-12-03: *"you base your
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

## Look (palette A)
- **Fonts:** Plus Jakarta Sans 800 headings, Inter text (the leadership page's: the structure's type stays).
- **From the leadership structure, recoloured:** midnight photo hero (photo right, copy beside it), white H1 with "in
  Nigeria" in sunflower (no breadcrumb above it: user, 2026-12-04), a sunflower pill eyebrow, glass fact chips · section heads (eyebrow + H2 with a tangerine second
  half) · the area colours on cards and tags · FAQ in two columns · no enquiry section (user, 2026-12-04: its links open the site's Contact page) ·
  the map block (the country's one map, zones in the area accents).
- **This page's own card layouts** (the builder's `OWN` layer; the leadership page's compact left-strip cards and its
  numbered list are **not** used):
  - **Picture cards with the strip on top** (`#mlt-featured`): a midnight strip with a soft skyline, a white + sunflower
    icon and the area pill, then name, line and "View talk" below; rows of three.
  - **Topic directory** (`#mlt-topics`): area chips with counts in one row (scrolling on phones) beside the search; a grid
    of talk tiles (area colour bar on the left, area label, name, "View talk"), 3 × 4 a page, a pager under it.
  - **Tailored cards:** round tinted icon, title and line (the Afghanistan lunch page's tailored cards), on white.
- **Order and sections (user, 2026-12-04, All mother pages · Tweaks 2):** the leadership mock-ups' 21 sections in their
  order (topics = 05, how a talk runs = 12, tailored = 14); compare (first row = the talk's area), journey, skills (tagged
  with the talk area), applications, facilitators, practice and insights in the leadership parts, in this theme. The
  benefit cards and the logo strip were removed (not in the mock-ups).
  - **CTA band:** midnight with a photo, a row of four small feature chips under the buttons.

## Build values (read by `build-page.py`; palette A)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#1B2440", "deep2": "#111833", "navy": "#1B2440", "ink": "#3A3542", "mut": "#6B6470", "bg": "#FFF8F2", "tint": "#FDEEE3", "line": "#F1DFD2", "primary": "#C8461B", "accent": "#B93E14", "sun": "#FFC043", "tangerine": "#C8461B", "teal": "#0B7A70", "berry": "#B4316B", "indigo": "#4A4FC7", "gold": "#9A6A00"}` | colours of this page's own layer |
| `THEME` | `{"#034836": "#1B2440", "#065c40": "#0B7A70", "#0b5640": "#111833", "#0f2235": "#1B2440", "#33424f": "#3A3542", "#5f6d78": "#6B6470", "#f9fbfa": "#FFF8F2", "#eef5f1": "#FDEEE3", "#dcebf0": "#FDEEE3", "#d3e0d9": "#F1DFD2", "#e3a21a": "#FFC043", "#b8740c": "#B93E14", "#c27c0e": "#C8461B", "#f2b33d": "#FFC043", "#3d3fb8": "#4A4FC7", "#e5534b": "#B4316B", "#d2413a": "#B4316B", "#1c9d84": "#0B7A70"}` | the leadership page's named colours → this theme; every other colour by hue: greens (h 140–185) → midnight (h 228, same lightness), dark ambers (h 25–50, L < .5) → tangerine (h 16), light ambers → sunflower (h 42), pale greens (L > .85) → warm cream (h 25) |
| `ICONS` | `{"g": "#FFFFFF", "g2": "#FFC043", "d": "#1B2440"}` | the card art: glyph, second tone, cut-outs (white + sunflower on midnight) |
| `ROT` | `["tangerine", "teal", "berry", "indigo", "gold"]` | area colour rotation |
| `ZONE` | `["tangerine", "teal", "berry", "indigo", "gold", "tangerine"]` | map region colours |

The topic directory's selectors for `kti.report` (Stage 2, 2026-12-03): `filters: [{buttons: '.mlt-chip', items:
'.mlt-tiles > li'}]`. Tiles are one fixed height (124px; **118px on phones**, was 104 until Tweaks 2: area label + 2 name lines + "View talk" need 115px, and at 104 the flex column squeezed the name so its 2nd line was cut), names clamp at 2 lines and never shrink (`flex-shrink:0`); a page is 12 tiles at
3 columns, 8 at 2 or 1 (the JS reads the grid's columns); a multi-page view keeps the full page's height so the pager
does not move. The pager is dots on every view (All's 20 pages too: 9 dots at a time, sliding, smaller end dots; 6px apart, the gap set with `!important` over the leadership layer's `.mlt-dots{gap:0!important}`; user, 2026-12-04, Tweaks 3). Its buttons are `.mlt-pgprev` / `.mlt-pgnext`: `ol.mlt-next` was the enquiry panel's "What happens
next" list (the panel is gone since 2026-12-04) from the leadership layer (a `.mlt-next` button rule squashed it on the first save, 2026-12-03).
