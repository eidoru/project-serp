# Belize design system (belize.knowlesti.com) · Corporate Training Courses

Written at Stage 1, 2026-11-26, from this site's own course mock-ups (`templates/template-1…8.png`). The current look only.

## Feel
Bright and Caribbean: soft white and pale-sea sections, near-black navy sans headings, a deep teal-navy band and coral
buttons, with teal, green and amber as accents. Colour-blocked icon tiles (solid and pale, alternating), white cards
with soft shadows. The mock-ups use turquoise sea, palms and a thatched pier as backdrops.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Figtree** 700/800 (geometric sans, tight tracking, near-black navy).
- Body and labels: **Inter** 400/500/600; eyebrows small, letter-spaced uppercase.
- Handwritten lines: **Caveat** 600 in deep teal with a short amber underline (as the Belize Customized page), U21 spacing:
  §1, 5, 8, 11, 14, 18, 22, 26 (`section-map.md`).

## Motifs
- Eyebrow: small letter-spaced uppercase label with a short amber line after it (no section numbers, D1).
- Icon tiles and circles rotating deep teal · teal · green · coral · amber; solid tile with white icon, or pale tint with a
  coloured icon.
- Dropped: palm fronds and leaf corners (U22), the wooden signposts and the words on mugs and posters (photos only),
  the "People | Places | Progress" bottom bars.

## Build values (read by `build-page.py`)
`cr`, `sea`, `sky`, `peach`, `d` and `n` from `python3 -I shared/tools/pick-colours.py templates/*.png --md`
(2026-11-26); `t`, `gr`, `c`, `g` and `mint` are small shares, sampled from the T1 §03 skill tiles and the T6 §16 price
bar (averages of 25×25 px blocks, 2026-11-26).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#091C2A", "ink": "#434542", "d": "#0C4154", "t": "#017D8F", "gr": "#326D5A", "c": "#DC694B", "g": "#E0AA36", "mint": "#C4DCD7", "sea": "#DFEDEF", "sky": "#C9DDE7", "peach": "#FAEADE", "cr": "#F8F8F7"}` | the page wrapper's colour variables |
| `ROT` | `["d", "t", "gr", "c", "g"]` | icon / card colour rotation |

`n` headings · `ink` body text · `d` deep teal-navy (hero facts strip, CTA panel, Day 1 chip, solid tiles) · `t` teal ·
`gr` green (Day 2 chip) · `c` coral buttons and crosses · `g` amber lines and price bar · `mint` pale tile · `sea` pale
sections · `sky` table heads · `peach` warm tint · `cr` page background.

## Sections
| # | Section | Look |
|---|---|---|
| 1 | Hero | white panel left, photo right fading in; coral + outlined teal buttons; deep-teal 4-fact strip at the foot |
| 2 | Glance | pale-sea band; one white card of icon facts with thin dividers |
| 3 | Why | cream; text left, 2×2 tinted point cards right |
| 4 | Challenges | pale sea; three-column white table, coloured column heads, arrows |
| 5 | Outcomes | cream; 3×2 tiles, solid and pale alternating |
| 6 | Apply | cream; 4×2 tinted cards beside the photo |
| 7 | Framework | pale sea; 5 icon circles linked by a line |
| 8 | Curriculum | cream; 5×2 numbered white cards with icon circles; agenda band |
| 9 | Scenarios | pale sea; photo left, 2×2 tinted cards |
| 10 | Why choose | cream; 3×2 white icon cards, photo |
| 11 | Audience | pale sea; tinted cards, photo right, card band |
| 12 | Prerequisites | cream; 3 tinted cards with ticks |
| 13 | Assessment | pale sea; 4 numbered cards beside the photo |
| 14 | Local | cream; photo + white panel of 4 icon cards |
| 15 | Customisation | pale sea; white panel of 6 icon items with dividers; banner |
| 16 | Formats | cream; 4 white cards with icon circles |
| 17 | Learn | pale sea; 5 tiles in a row |
| 18 | Agenda | cream; two timetables, deep-teal / green day chips, sky table heads, tinted break rows |
| 19 | Resources | pale sea; 5 coloured icon tiles |
| 20 | Pricing | cream; 4 white cards with coloured foot bands; sky discount band |
| 21 | Evidence | pale sea; photo + 2×2 cards |
| 22 | Reviews | sea band; 3 white quote cards, logos |
| 23 | FAQ | cream; two columns of 5 white rows, coloured number chips |
| 24 | Top 6 | pale sea; 3×2 icon cards + "Browse all courses" |
| 25 | Locations | cream; the country map left, district list card right |
| 26 | CTA | deep-teal panel, IMG-11 fading in from the right, coral button |
| 27 | Process | pale sea; 5 numbered cards with arrows |
| 28 | Enquire | cream; white form card + pale-sea contact panel |
| — | Footer | global KTI footer, teal accent |
