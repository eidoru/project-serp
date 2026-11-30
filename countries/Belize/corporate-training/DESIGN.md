# Belize design system (belize.knowlesti.com) · Corporate Training Courses

Written at Stage 1, 2026-11-26, from this site's own course mock-ups (`templates/template-1…8.png`). The current look only.

## Feel
Bright and Caribbean: soft white and pale-sea sections, near-black navy sans headings, a deep teal-navy band and coral
buttons, with teal, green and amber as accents. Colour-blocked icon tiles (solid and pale, alternating), white cards
with soft shadows. The mock-ups use turquoise sea, palms and a thatched pier as backdrops.
**Lively, not monotone** (user, Tweaks 1, 2026-11-26): solid icon tiles, bright colours first.
**Clean and consistent** (user, Tweaks 3, 2026-11-27): one white card everywhere (Tweaks 4: never shadow-only on a white or cream background, U29); colour lives in icon tiles, chips,
badges and buttons. No decorative line accents on cards or card bands (no top bars, colour edges, foot bands), no circular
arc decorations (no ring patterns), no fades into white; card bands one solid deep-teal treatment. No colour blocks behind
photos. **No decorations except the dot and grid patterns** (user, Tweaks 3 follow-up, same date): no eyebrow lines,
stripes, waves, rings, compass, connector rails or big quote marks.
**No glow effects anywhere on this page** (user, Tweaks 2, 2026-11-27): no soft radial glows, no coloured shadows, no halo
rings. Shadows are neutral navy only. **Each section distinct** (same date): flat palette backgrounds (cream, pale sea,
white, light peach, deep teal) each with dots, a grid or nothing (stripes, waves and rings dropped in Tweaks 3), plain
photos, framework and pricing all deep teal.

## Fonts (Google Fonts, loaded by the page)
Tweaks 4 follow-up 2, 2026-11-27 (user: "find a different typography"): Figtree + Inter replaced. Picked from three pairs shown
side by side (Sora + DM Sans · **Bricolage Grotesque + DM Sans** · Lexend + Nunito Sans), apart from the Belize Lunch Talk
(Plus Jakarta Sans + Figtree) and Customized page (Merriweather + Source Sans 3). Bricolage first; **Sora** on the user's word
(follow-up 3). Both rejected; **follow-up 4** (user: "similar to the template"): matched to the mock-ups by U31 (crops of T1's H1
and T4's H2 + body beside 30 fonts at equal ink height; Onest closest in ratio, weight and glyphs, Instrument Sans for the
body's straight-tailed y and single-storey g).
- Headings: **Onest** 700 (h1 −.025em, h2 −.02em; 800 only for numbers and day titles), near-black navy.
- Body and labels: **Instrument Sans** 400/500/600/700; eyebrows small, letter-spaced uppercase.
- Handwritten lines: **Caveat** 600 in deep teal with the short amber underline (out in Tweaks 3, back by the user in Tweaks 4
  follow-up, 2026-11-27, on every handwritten line) (as the Belize Customized page), U21 spacing:
  §5, 8, 11, 14, 18, 22 (none in the hero, Tweaks 1, or the CTA, Tweaks 2).

## Motifs
- Eyebrow: small letter-spaced uppercase label, nothing after it (no section numbers, D1; line dropped in Tweaks 3).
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
| 1 | Hero | white with a teal dot grid bottom-left; plain teal eyebrow, "in Belize" teal; text column ≥ 620 px (buttons on one row); photo right with a smootherstep fade (transparent → solid at 56%, 14 stops, Tweaks 5, U27); gradient facts strip with solid colour icon tiles, 36 px under the buttons, every title and line on one line (Tweaks 5, U30): 4 across from a 1080 px column, 2×2 from 660, 1 column below; no hand line; no arrows in the buttons (U32, 2026-11-30) |
| 2 | Glance | plain pale sea (Tweaks 4); left: label "Course at a glance" + H2 "What is the … Training Course?" + intro and answer as two plain paragraphs; right: one white fact sheet (hairline teal border), three rows in one format (solid icon tile, coloured label, one plain line; no chips, Tweaks 4 follow-up) and dividers: Focus · Designed for · Outcomes |
| 3 | Why | white, amber dots; text left, 2×2 point cards right |
| 4 | Challenges | pale sea, teal grid; three-column white table, coloured column heads, arrows |
| 5 | Outcomes | cream, amber dots bottom-left; 3×2 white cards, one style |
| 6 | Apply | white, coral grid; heading beside the photo, then 8 feature cards 4×2 |
| 7 | Framework | all deep teal with white dots; 5 white cards with round solid icon tiles |
| 8 | Curriculum | cream, teal grid; 5×2 numbered white cards with icon tiles; deep-teal agenda band |
| 9 | Scenarios | pale sea, green dots; photo left, 2×2 cards with city chips |
| 10 | Why choose | light peach, coral grid; 2×3 icon cards left, photo right |
| 11 | Audience | plain white (Tweaks 4 follow-up, guide T4 §11): five "Ideal for" role cards in a row (tinted header, centred solid icon tile on a white ring, role name; 3 + 2 centred below 1000 px); then the photo left, as tall as a pale-sea goals panel right (plain heading without an icon, follow-up 2; white rows with solid icon tiles); deep-teal band |
| 12 | Prerequisites | pale sea, navy grid; 3 white cards: solid icon tile + grey label, big value, divider, line; white note strip |
| 13 | Assessment | cream, coral dots; 4 numbered cards beside the photo |
| 14 | Local | pale sea, teal grid; photo + 4 icon cards |
| 15 | Customisation | white, teal dots; a pale-sea tray (teal hairline) holding 6 white option cards with solid icon tiles (Tweaks 4, U29); deep-teal band |
| 16 | Formats | pale sea, amber grid; 4 white cards beside the photo |
| 17 | Learn | light peach, coral dots; 5 white cards in a row; deep-teal band |
| 18 | Agenda | pale sea, teal grid; two white timetables (no top edge), deep-teal / green day chips, sky table heads, tinted break rows |
| 19 | Resources | cream, green dots; 5 feature cards (3 + 2) beside the photo |
| 20 | Pricing | all deep teal; 4 white cards, solid icon tiles; discount band a lighter glass band on the teal |
| 21 | Evidence | white, amber grid; photo + 2×2 cards |
| 22 | Reviews | pale sea, coral dots; 3 cards: flat tinted top with quote badge + logo plate, quote, company |
| 23 | FAQ | cream, navy grid; two columns of 5 white rows, coloured number chips |
| 24 | Top 6 | white, coral dots; 3×2 course cards (Tweaks 4, as the Belize Lunch Talk's Top 6): tinted header in the card colour with a dot block, solid icon tile on a white ring overlapping it, title, line, "View courses" + tinted arrow circle (solid on hover); hairline border; no pill + deep-teal band |
| 25 | Locations | pale sea, amber grid (T7 §21): the country map, left, **floating** (no disc, compass or card; its own shadow and raised edge, each district its own pastel, a faint reef glow round the coast; All pages · Tweaks 1, 2026-11-30); heading + district card (2 columns, coloured pin tiles, "live online" note) right |
| 26 | CTA | deep-teal panel, IMG-11 fading in from the right, coral button (no arrow, U32); no hand line; under the buttons the CTA trust points: one quiet line under the buttons (U33), no strip: hairline, the titles with amber dots between, no icons (user picked option C of 3, All pages · Tweaks 1, 2026-11-30): Develop your people · Drive better results · A brighter Belize; 58px to the band's foot (the points strip at the foot is gone) |
| 27 | Process | white, teal grid; 5 feature cards joined by coral arrows; no numbers, no rail (vertical with down arrows on narrow) |
| 28 | Enquire | cream, amber dots; white form card + two white side cards: "trusted partner" promises, "Helpful to include" list (rows share the spare height) with the contact links; from 1000 px the side cards together are exactly the form card's height, below that side by side under the form |
| — | Footer | global KTI footer, teal accent; Quick Links include Customized Training (user, 2026-11-27; 404 until that draft is published) |
