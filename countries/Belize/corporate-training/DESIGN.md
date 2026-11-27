# Belize design system (belize.knowlesti.com) · Corporate Training Courses

Written at Stage 1, 2026-11-26, from this site's own course mock-ups (`templates/template-1…8.png`). The current look only.

## Feel
Bright and Caribbean: soft white and pale-sea sections, near-black navy sans headings, a deep teal-navy band and coral
buttons, with teal, green and amber as accents. Colour-blocked icon tiles (solid and pale, alternating), white cards
with soft shadows. The mock-ups use turquoise sea, palms and a thatched pier as backdrops.
**Lively, not monotone** (user, Tweaks 1, 2026-11-26): cards washed with their own colour from the top, solid icon tiles,
bright colours first.
**No glow effects anywhere on this page** (user, Tweaks 2, 2026-11-27): no soft radial glows, no coloured shadows, no halo
rings. Shadows are neutral navy only. **Each section distinct** (same date): flat palette backgrounds (cream, pale sea,
white, light peach, deep teal) each with one crisp pattern (dots, rings, grid, diagonal stripes or waves), photos framed
by a solid offset colour block, two deep-teal sections whose cards sit half on a cream panel.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Figtree** 700/800 (geometric sans, tight tracking, near-black navy).
- Body and labels: **Inter** 400/500/600; eyebrows small, letter-spaced uppercase.
- Handwritten lines: **Caveat** 600 in deep teal with a short amber underline (as the Belize Customized page), U21 spacing:
  §5, 8, 11, 14, 18, 22 (none in the hero, Tweaks 1, or the CTA, Tweaks 2).

## Motifs
- Eyebrow: small letter-spaced uppercase label with a short amber → coral line after it (no section numbers, D1).
  Hero eyebrow (Tweaks 2): solid teal cap tile + the label in teal + a three-segment teal · coral · amber bar; no pill, no dot.
- **Every card** (follow-up to Tweaks 1, user: "apply the design to the rest of the webpage"): rounded 16–20 px, a 4 px
  colour bar on top, rounded-square solid icon tiles (framework stops and number badges stay round), deeper soft shadows.
- **Feature card** (`ctc-fc`, §6 · 19 · 27): white, washed with its colour from the top, 4 px colour bar, solid rounded
  icon tile, title + one line. One style for the whole set; the colour is only the accent (U25).
- Icon tiles and circles rotating teal · coral · green · amber · deep teal (`CARDS`); solid with a white icon (pale tiles
  only inside the solid / pale checkered tile sets §5 · 17).
- Dropped: palm fronds and leaf corners (U22), the wooden signposts and the words on mugs and posters (photos only),
  the "People | Places | Progress" bottom bars.

## Build values (read by `build-page.py`)
`cr`, `sea`, `sky`, `peach`, `d` and `n` from `python3 -I shared/tools/pick-colours.py templates/*.png --md`
(2026-11-26); `t`, `gr`, `c`, `g` and `mint` are small shares, sampled from the T1 §03 skill tiles and the T6 §16 price
bar (averages of 25×25 px blocks, 2026-11-26).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#091C2A", "ink": "#434542", "d": "#0C4154", "t": "#017D8F", "gr": "#326D5A", "c": "#DC694B", "g": "#E0AA36", "mint": "#C4DCD7", "sea": "#DFEDEF", "sky": "#C9DDE7", "peach": "#FAEADE", "cr": "#F8F8F7"}` | the page wrapper's colour variables |
| `ROT` | `["d", "t", "gr", "c", "g"]` | map region colours (the shared map module) |
| `CARDS` | `["t", "c", "gr", "g", "d"]` | card and icon colour rotation: bright colours first (Tweaks 1, 2026-11-26) |

`n` headings · `ink` body text · `d` deep teal-navy (hero facts strip, CTA panel, Day 1 chip, solid tiles) · `t` teal ·
`gr` green (Day 2 chip) · `c` coral buttons and crosses · `g` amber lines and price bar · `mint` pale tile · `sea` pale
sections · `sky` table heads · `peach` warm tint · `cr` page background.

## Sections
Since Tweaks 2 (2026-11-27) each section has its own background (`sec()` classes in `build-page.py`): a base colour
(`ctc-cream` · `ctc-sea` · `ctc-white` · `ctc-peach` · `ctc-dark`), one pattern (`bg-dots` · `bg-rings` · `bg-grid` ·
`bg-stripes` · `bg-waves`, corner `at-bl`, colour `pk-t|c|g|gr|d`) and on photo sections an offset frame (`off-g|t|c|gr|mint`).
No two neighbours share a look. On sea: white cards with a soft shadow; elsewhere tinted cards.

| # | Section | Look |
|---|---|---|
| 1 | Hero | white with a teal dot grid bottom-left; cap-tile eyebrow, "in Belize" teal; text column ≥ 620 px (buttons on one row); photo right with a long eased fade (0 → 46%); gradient facts strip with solid colour icon tiles, 36 px under the buttons; no hand line |
| 2 | Glance | cream top, sea band with waves from the card's middle; one white card (T1 §02): "In short" answer strip, then 4 + 3 facts with pale icon circles and 1 px dividers |
| 3 | Why | white, amber stripes; text left, 2×2 tinted point cards right |
| 4 | Challenges | pale sea, teal grid; three-column white table, coloured column heads, arrows |
| 5 | Outcomes | cream, amber rings bottom-left; 3×2 tiles, solid and pale alternating |
| 6 | Apply | white, coral dots; heading beside the photo (amber offset frame), then 8 feature cards 4×2 |
| 7 | Framework | deep teal with white dots, cards half on cream; 5 icon circles linked by a line |
| 8 | Curriculum | cream, teal rings; 5×2 numbered white cards with icon circles; agenda band |
| 9 | Scenarios | pale sea, green dots; photo left (teal frame), 2×2 tinted cards |
| 10 | Why choose | light peach, coral stripes; 2×3 icon cards left, photo right (green frame) |
| 11 | Audience | white, waves; tinted cards, photo right, card band |
| 12 | Prerequisites | pale sea, navy grid; 3 tinted cards (coral, amber, green) with a colour bar; strip with a colour edge |
| 13 | Assessment | cream, coral dots; 4 numbered cards beside the photo (coral frame) |
| 14 | Local | pale sea, teal rings; photo (mint frame) + 4 icon cards |
| 15 | Customisation | white, teal stripes; white panel of 6 icon items with dividers; banner |
| 16 | Formats | pale sea, amber dots; 4 white cards beside the photo (amber frame) |
| 17 | Learn | light peach, coral rings; 5 tiles in a row, solid and pale alternating; card band |
| 18 | Agenda | pale sea, teal grid; two timetables, deep-teal / green day chips, sky table heads, tinted break rows |
| 19 | Resources | cream, green dots; 5 feature cards (3 + 2) beside the photo (green frame) |
| 20 | Pricing | deep teal, price cards half on cream; 4 white cards with coloured foot bands; sky discount band |
| 21 | Evidence | white, amber stripes; photo (teal frame) + 2×2 cards |
| 22 | Reviews | pale sea, coral dots; 3 cards: tinted top with quote badge + logo plate, quote, company; faint closing mark |
| 23 | FAQ | cream, navy grid; two columns of 5 white rows, coloured number chips |
| 24 | Top 6 | white, coral rings; 3×2 course cards + band |
| 25 | Locations | pale sea, amber stripes (T7 §21): the country map on a white ringed disc with a compass, left; heading + district card (2 columns, coloured pin tiles, "live online" note) right |
| 26 | CTA | deep-teal panel, IMG-11 fading in from the right, coral button; no hand line; points strip 34 px under the buttons |
| 27 | Process | white, waves; 5 feature cards joined by coral arrows, a five-colour rail with markers ending in an arrowhead; no numbers (vertical with down arrows on narrow) |
| 28 | Enquire | cream, amber rings; white form card + two white side cards with colour bars: teal "trusted partner" promises, coral "Helpful to include" list with the contact links |
| — | Footer | global KTI footer, teal accent |
