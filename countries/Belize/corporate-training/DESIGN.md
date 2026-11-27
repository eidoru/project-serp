# Belize design system (belize.knowlesti.com) · Corporate Training Courses

Written at Stage 1, 2026-11-26, from this site's own course mock-ups (`templates/template-1…8.png`). The current look only.

## Feel
Bright and Caribbean: soft white and pale-sea sections, near-black navy sans headings, a deep teal-navy band and coral
buttons, with teal, green and amber as accents. Colour-blocked icon tiles (solid and pale, alternating), white cards
with soft shadows. The mock-ups use turquoise sea, palms and a thatched pier as backdrops.
**Lively, not monotone** (user, Tweaks 1, 2026-11-26): solid icon tiles, bright colours first.
**Clean and consistent** (user, Tweaks 3, 2026-11-27): one white card everywhere; colour lives in icon tiles, chips,
badges and buttons. No decorative line accents on cards or card bands (no top bars, colour edges, foot bands), no circular
arc decorations (no ring patterns), no fades into white; card bands one solid deep-teal treatment. No colour blocks behind
photos.
**No glow effects anywhere on this page** (user, Tweaks 2, 2026-11-27): no soft radial glows, no coloured shadows, no halo
rings. Shadows are neutral navy only. **Each section distinct** (same date): flat palette backgrounds (cream, pale sea,
white, light peach, deep teal) each with one crisp pattern (dots, grid, diagonal stripes or waves; rings dropped in Tweaks 3),
plain photos (offset frames dropped in Tweaks 3), framework all deep teal, pricing deep teal with its cards half on cream.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Figtree** 700/800 (geometric sans, tight tracking, near-black navy).
- Body and labels: **Inter** 400/500/600; eyebrows small, letter-spaced uppercase.
- Handwritten lines: **Caveat** 600 in deep teal with a short amber underline (as the Belize Customized page), U21 spacing:
  §5, 8, 11, 14, 18, 22 (none in the hero, Tweaks 1, or the CTA, Tweaks 2).

## Motifs
- Eyebrow: small letter-spaced uppercase label with a short amber → coral line after it (no section numbers, D1).
  Hero eyebrow (Tweaks 3): plain teal letter-spaced text, nothing else; no line before the hero subtitle.
- **Every card** (Tweaks 3): white, rounded 16–20 px, 1 px hairline `--cl`, neutral soft shadow `--sh`, no colour bar,
  rounded-square solid icon tiles (framework stops and number badges stay round). Outcomes and Learn use it too.
- **Feature card** (`ctc-fc`, §6 · 19 · 27): the same white card, solid rounded icon tile, title + one line (U25).
- **Card band** (`ctc-band`, `ctc-disc`; Tweaks 3): solid deep teal `d`, white heading and text, white icon tile, coral
  button + white-outline button. Note strips (`ctc-strip`): the white card.
- Icon tiles and circles rotating teal · coral · green · amber · deep teal (`CARDS`); solid with a white icon (pale
  circles only in the glance facts and the challenge lists).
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
(`ctc-cream` · `ctc-sea` · `ctc-white` · `ctc-peach` · `ctc-dark`) and one pattern (`bg-dots` · `bg-grid` · `bg-stripes` ·
`bg-waves`, corner `at-bl`, colour `pk-t|c|g|gr|d`); glance and audience have none (Tweaks 3).
No two neighbours share a look. Cards are white everywhere (Tweaks 3).

| # | Section | Look |
|---|---|---|
| 1 | Hero | white with a teal dot grid bottom-left; plain teal eyebrow, "in Belize" teal; text column ≥ 620 px (buttons on one row); photo right with a long eased fade (0 → 46%); gradient facts strip with solid colour icon tiles, 36 px under the buttons; no hand line |
| 2 | Glance | plain cream, no pattern; one white card (T1 §02): flat pale-sea "In short" answer strip, then 4 + 3 facts with pale icon circles and 1 px dividers |
| 3 | Why | white, amber stripes; text left, 2×2 point cards right |
| 4 | Challenges | pale sea, teal grid; three-column white table, coloured column heads, arrows |
| 5 | Outcomes | cream, amber stripes bottom-left; 3×2 white cards, one style |
| 6 | Apply | white, coral dots; heading beside the photo, then 8 feature cards 4×2 |
| 7 | Framework | all deep teal with white dots; 5 white cards, icon circles linked by an amber line |
| 8 | Curriculum | cream, teal grid; 5×2 numbered white cards with icon tiles; deep-teal agenda band |
| 9 | Scenarios | pale sea, green dots; photo left, 2×2 cards with city chips |
| 10 | Why choose | light peach, coral stripes; 2×3 icon cards left, photo right |
| 11 | Audience | plain white; two white boxes with pale rows, photo right, deep-teal band |
| 12 | Prerequisites | pale sea, navy grid; 3 white cards: solid icon tile + grey label, big value, divider, line; white note strip |
| 13 | Assessment | cream, coral dots; 4 numbered cards beside the photo |
| 14 | Local | pale sea, teal grid; photo + 4 icon cards |
| 15 | Customisation | white, teal stripes; white panel of 6 icon items with dividers; deep-teal band |
| 16 | Formats | pale sea, amber dots; 4 white cards beside the photo |
| 17 | Learn | light peach, coral stripes; 5 white cards in a row; deep-teal band |
| 18 | Agenda | pale sea, teal grid; two white timetables (no top edge), deep-teal / green day chips, sky table heads, tinted break rows |
| 19 | Resources | cream, green dots; 5 feature cards (3 + 2) beside the photo |
| 20 | Pricing | deep teal, price cards half on cream; 4 white cards, solid icon tiles; deep-teal discount band |
| 21 | Evidence | white, amber stripes; photo + 2×2 cards |
| 22 | Reviews | pale sea, coral dots; 3 cards: flat tinted top with quote badge + logo plate, quote, company; faint closing mark |
| 23 | FAQ | cream, navy grid; two columns of 5 white rows, coloured number chips |
| 24 | Top 6 | white, coral dots; 3×2 course cards + deep-teal band |
| 25 | Locations | pale sea, amber stripes (T7 §21): the country map on a white ringed disc with a compass, left; heading + district card (2 columns, coloured pin tiles, "live online" note) right |
| 26 | CTA | deep-teal panel, IMG-11 fading in from the right, coral button; no hand line; points strip 34 px under the buttons |
| 27 | Process | white, waves; 5 feature cards joined by coral arrows, a five-colour rail with markers ending in an arrowhead; no numbers (vertical with down arrows on narrow) |
| 28 | Enquire | cream, amber dots; white form card + two white side cards (no bars): "trusted partner" promises, "Helpful to include" list with the contact links; from 1000 px the side cards together are exactly the form card's height, below that side by side under the form |
| — | Footer | global KTI footer, teal accent |
