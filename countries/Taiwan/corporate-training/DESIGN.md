# Taiwan design system (taiwan.knowlesti.com) · Corporate Training Courses

Written 2026-12-01 at Stage 1 from this site's 8 course mock-ups (`templates/`, from `~/Downloads/Taiwan/corporate-training/`).
**Special run** (user, 2026-12-01): the live page 82163 (built 2026-11-30 outside this project: Inter only, mint/white
bands, small icon cards) keeps its words, facts, photos and map; this file is the improved look it moves to. The current
look only.

## Feel
Warm editorial calm: a cream page, heavy serif headings in near-black navy, deep-teal anchors, one red-orange call to
action, and bright multi-colour icons (red, blue, green, purple, amber) on soft pastel cards. People-first photos of
Taiwanese professionals, Taipei 101 as the recurring landmark, light handwritten notes. Airy, generous spacing.

## Fonts (Google Fonts, loaded by the page)
| Use | Font | Notes |
|---|---|---|
| H1, H2, card titles of the big cards, price figures | **Source Serif 4** 700 (opsz 60) | the mock-ups' heavy book serif; the theme already loads Source Serif 4. Tight tracking (−0.01em), line height 1.08 |
| Body, labels, buttons, tables, small card titles | **Inter** 400/500/600/700 | already loaded by the live page |
| Handwritten lines | **Caveat** 500 | thin, slanted script of the mock-ups (U31 font match at Stage 2 if it looks off) |

## Motifs
1. **Section header:** small UPPERCASE label (Inter 500, 12px, letter-spacing .24em, ink) + a 36px hairline after it,
   then the serif H2 and a one-line intro. Some sections put the H2 left and the intro right (T1 §03).
2. **Stacked side label** (signature): 3–4 spaced capitals words one per line at the header's top right ("SKILLS /
   PEOPLE / PROGRESS / TAIWAN") with a short amber dash under it. On about 6 sections, never with a handwritten line in the
   same section; hidden below 1024px.
3. **Handwritten line** (Caveat, ink, rotated −6°, amber dash under it): U21 spacing, 10 lines (section map).
4. **Pastel cards:** each card tinted with its own colour (`--tint` of the icon colour) or white with a soft shadow;
   bright filled icons (Font-Awesome-like solid glyphs as inline SVG) in the card's colour, no circle behind them, except
   the module and price cards (solid round icon tile).
5. **Chips over the hero photo:** white rounded cards with a coloured icon and a skill name, floating over the photo
   (desktop only).
6. **Chevron flow:** arrow cards and `›` separators between steps (framework, challenges, process).
7. Dropped: the Taipei 101 line drawings and corner triangles (drawn scenery, U22) and the bottom "PEOPLE / SKILLS /
   OPPORTUNITIES / TAIWAN" bars (repeated on every mock-up; kept once, in the footer strip).

## Build values (read by `build-page.py`)
`cr`, `sea`, `peach`, `n`, `ink`, `mut` from `python3 -I shared/tools/pick-colours.py templates/*.png --md`
(2026-12-01); the accents from crops of the T1 hero button and facts strip, the T2 §06 and T1 §03 icon rows, the T6 price
buttons and the T8 CTA panel (pick-colours on each crop). `c` darkened from #D64535 for white text (4.5:1).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0B1622", "ink": "#4A5969", "mut": "#627180", "d": "#074244", "t": "#0C5757", "tl": "#2C9892", "c": "#C93B2A", "r": "#EB4C36", "b": "#2990F2", "gr": "#3F974C", "p": "#8345CC", "g": "#F0A21E", "sea": "#E3EFEE", "peach": "#FBEFE4", "cr": "#F9F9F7"}` | the page wrapper's colour variables |
| `ROT` | `["t", "gr", "r", "p", "g", "b"]` | map pin colours by region (Northern teal · Central green · Southern red · Eastern purple · Islands amber), matching the region tints fixed in `map-config.json` → `page.style.dists` (Stage 2, 2026-12-01: was t · r · b…, which put red pins on the green central counties) |
| `CARDS` | `["r", "b", "gr", "p", "g", "tl"]` | card and icon colour rotation, as the mock-ups' icon rows |

`n` headings · `ink` body · `mut` small print · `d` deep teal (CTA panel, day-1 header, dark bands) · `t` teal (labels'
accents, outline buttons, facts strip icons) · `tl` light teal · `c` red-orange primary buttons · `r b gr p g` icon colours
(tints at 10–12 % for their cards) · `sea` pale teal sections and table break rows · `peach` warm sections, lunch rows ·
`cr` page background.

## Sections
Backgrounds alternate cream (`cr`) and pale teal (`sea`), with `peach` for §20 and white cards everywhere; §26 is deep
teal. One row per section (the section map has the words):

| # | Section | Look (mock-up) |
|---|---|---|
| 1 | Hero | cream; serif H1 left, photo right (rounded, ~55% width) with 5 floating skill chips; red + teal-outline buttons; hand line; teal-tint facts strip with 4 icon facts and dividers (T1 §01) |
| 2 | Glance | cream; H2 left / intro + answer right (T1 §03); 3 white fact tiles with big coloured icons, centred (T1 §02) |
| 3 | Why | pale teal; 4 pastel cards in a row with icons (T6 §04 style) |
| 4 | Challenges | cream; 6 "From → To" pairs, 3 per row, tinted challenge card → arrow → tinted result card, capability as a small chip (T2 §05) |
| 5 | Outcomes | white band; 6 cards in one row (3×2 below 1200px), centred icons (T2 §06) + teal banner "A stronger organisation starts with your people." |
| 6 | Apply | cream; photo in the header row right; a 3-column table: situation (icon) · how the skills help · example outcome (T4 §01) |
| 7 | Framework | pale teal; 5 chevron arrow cards in pastel tints (T3 §01 lower row) |
| 8 | Curriculum | cream; 10 white module cards 5×2, round solid icon, number, title, line (T3 §03); card band "View detailed agenda" |
| 9 | Scenarios | white band; 2×2 pastel scenario cards left, photo right (T3 §04 layout) |
| 10 | Why choose | cream; photo + intro row, 6 pastel reason cards in one row (T6 §04) |
| 11 | Audience | pale teal; photo top right (T2 §01); two tinted panels: green tick "Ideal for" · coral "You may also consider…" with icon rows; band "Not sure…" |
| 12 | Prerequisites | cream; 3 pastel cards with icon + title inline (T4 §03) |
| 13 | Assessment | white band; photo left, 4 numbered cards (T8 §01 number bubbles) |
| 14 | Adapting for Taiwan | cream; 4 pastel cards 2×2 right, photo left |
| 15 | Customisation | pale teal; one big white column card (round icon header + list rows with icons, T5 §02 middle) in two columns of 3; banner to the Customized page |
| 16 | Formats | cream; T5 §02 three columns: delivery formats · facilitator matching · photo |
| 17 | How participants learn | white band; 5 pastel cards in a row (T3 §04) |
| 18 | Agenda | cream; two day cards side by side: header (calendar icon, "Day 1", day title, stacked label), table TIME / SESSION, break rows `sea`, lunch rows `peach` (T5 §01); class-size bar (T4 §02) |
| 19 | Resources | pale teal; 5 pastel cards + red notice bar "PowerPoint slides are not provided…" (T5 §04–05); photo in the header row |
| 20 | Pricing | peach; 4 white cards, round tinted icon, serif title, serif price, coloured button each (teal, blue, amber, purple); discount bar (T6 §01–02) |
| 21 | Evidence | cream; photo left, 4 proof cards 2×2 |
| 22 | Reviews | white band; 3 white cards: big teal quote marks, quote, hairline, logo in **one equal box for all three** (user, 2026-12-01) + company (T6 §03 without stars or "Verified") |
| 23 | FAQ | cream; two columns of 5 numbered rows with chevrons, closed (T7 §01) |
| 24 | Top 6 courses | pale teal; 6 cards 3×2: tinted colour header with a big icon, icon tile overlapping, title, line, round arrow (T7 §02) |
| 25 | Locations | cream; 5 region cards with coloured pins left, the country map right: floating, no card, one pastel per region (`C/map/`, user 2026-12-01) (T7 §03) |
| 26 | CTA | deep teal panel, IMG-11 on the right fading into the teal; serif H2 white; red + white-outline buttons; hand line; 3 points (T8 §02) |
| 27 | Process | white band; 5 numbered cards with › between (T8 §01) |
| 28 | Get in touch | cream; white form card left, pale-teal contact panel right with 4 icon rows (T8 §03) |
| — | Footer | global KTI footer, in-page |
