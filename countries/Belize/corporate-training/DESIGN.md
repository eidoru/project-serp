# Belize design system (belize.knowlesti.com) · Corporate Training Courses

Written at Stage 1, 2026-11-26, from this site's own course mock-ups (`templates/template-1…8.png`). The current look only.

## Feel
Bright and Caribbean: soft white and pale-sea sections, near-black navy sans headings, a deep teal-navy band and coral
buttons, with teal, green and amber as accents. Colour-blocked icon tiles (solid and pale, alternating), white cards
with soft shadows. The mock-ups use turquoise sea, palms and a thatched pier as backdrops.
**Lively, not monotone** (user, Tweaks 1, 2026-11-26): soft colour glows in every pale section (CSS radial gradients
behind the content), cards washed with their own colour from the top, solid icon tiles, bright colours first.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Figtree** 700/800 (geometric sans, tight tracking, near-black navy).
- Body and labels: **Inter** 400/500/600; eyebrows small, letter-spaced uppercase.
- Handwritten lines: **Caveat** 600 in deep teal with a short amber underline (as the Belize Customized page), U21 spacing:
  §1, 5, 8, 11, 14, 18, 22, 26 (`section-map.md`).

## Motifs
- Eyebrow: small letter-spaced uppercase label with a short amber → coral line after it (no section numbers, D1).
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
Built 2026-11-26: below the white hero the sections alternate **pale sea / cream** strictly (each with soft colour glows) (2 sea, 3 cream, … 25 cream,
26 deep-teal CTA, 27 sea, 28 cream). On sea: white cards with a soft shadow; on cream: tinted cards (each colour's pale tint).

| # | Section | Look |
|---|---|---|
| 1 | Hero | white with soft peach / sea / amber glows; eyebrow pill, "in Belize" teal; text column ≥ 620 px (buttons on one row); photo right with a long eased fade (0 → 46%); gradient facts strip with solid colour icon tiles, 36 px under the buttons; no hand line |
| 2 | Glance | pale sea; one card: teal gradient half (answer + 4 fact chips) and white half (3 facts, solid icon tiles) |
| 3 | Why | cream; text left, 2×2 tinted point cards right |
| 4 | Challenges | pale sea; three-column white table, coloured column heads, arrows |
| 5 | Outcomes | cream; 3×2 tiles, solid and pale alternating |
| 6 | Apply | pale sea; heading beside the photo, then 8 feature cards 4×2 |
| 7 | Framework | cream; 5 icon circles linked by a line |
| 8 | Curriculum | pale sea; 5×2 numbered white cards with icon circles; agenda band |
| 9 | Scenarios | cream; photo left, 2×2 tinted cards |
| 10 | Why choose | pale sea; 2×3 white icon cards left, photo right |
| 11 | Audience | cream; tinted cards, photo right, card band |
| 12 | Prerequisites | pale sea; 3 tinted cards (coral, amber, green) with a colour bar: icon tile + small label, big value, one line; strip with a colour edge |
| 13 | Assessment | cream; 4 numbered cards beside the photo |
| 14 | Local | pale sea; photo + white panel of 4 icon cards |
| 15 | Customisation | cream; white panel of 6 icon items with dividers; banner |
| 16 | Formats | pale sea; 4 white cards with icon circles |
| 17 | Learn | cream; 5 tiles in a row, solid and pale alternating; card band |
| 18 | Agenda | pale sea; two timetables, deep-teal / green day chips, sky table heads, tinted break rows |
| 19 | Resources | cream; 5 feature cards (3 + 2) beside the photo |
| 20 | Pricing | pale sea; 4 white cards with coloured foot bands; sky discount band |
| 21 | Evidence | cream; photo + 2×2 cards |
| 22 | Reviews | pale sea; 3 cards: tinted top with quote badge + logo plate, quote, company; faint closing mark |
| 23 | FAQ | cream; two columns of 5 white rows, coloured number chips |
| 24 | Top 6 | pale sea; 3×2 course cards (colour header, category tag, icon tile, tagline, "View courses") + band |
| 25 | Locations | cream; the country map left, district list card right |
| 26 | CTA | deep-teal panel, IMG-11 fading in from the right, coral button |
| 27 | Process | pale sea; numbered stops on a dashed amber rail, arrows between stops, feature cards below (vertical on narrow) |
| 28 | Enquire | cream; white form card + stacked panel: deep-teal promises, coral "Helpful to include" list, contact buttons |
| — | Footer | global KTI footer, teal accent |
