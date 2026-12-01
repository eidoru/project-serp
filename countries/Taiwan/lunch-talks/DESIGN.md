# Taiwan design system (taiwan.knowlesti.com) · Lunch Talks

Written 2026-12-01 at Stage 1 from this site's 5 Lunch Talk mock-ups (`templates/`, from `~/Downloads/Taiwan/lunch-talks/`).
**Special run:** the live page 80126 (built 2026-11-30 outside this project: Inter + Source Serif 4, cream / white / sky
bands) keeps its words; this file is the look it moves to. The current look only.

## Feel
The same family as the Taiwan course mock-ups: a cream page, near-black navy headings, deep-teal anchors, one
red-orange call to action, bright multi-colour icons (teal, red, amber, purple, blue, green) on soft pastel cards.
Warm, people-first photos of Taiwanese professionals networking over coffee, Taipei 101 in the window. Airy spacing,
rounded 14–16px cards, thin hairline borders.

## Fonts (Google Fonts, loaded by the page)
| Use | Font | Notes |
|---|---|---|
| H1, H2, card titles | **Outfit** 700 (question 8: or Source Serif 4, the course page's) | the mock-ups' heavy geometric sans, tight tracking (−0.015em), line height 1.08; U31 font match at Stage 2 |
| Body, labels, buttons, FAQ | **Inter** 400/500/600/700 | already loaded by the live page |
| Handwritten lines | **Caveat** 500 | §4 formats (T2 notebook), §8 customisation (T3's heading line), §11 CTA on the teal side (T4); the T5 contact-panel line dropped: §11 → §13 breaks U21 (2026-12-01, Stage 2) |

## Motifs
1. **Spaced label:** small UPPERCASE label (Inter 600, 12px, letter-spacing .24em, teal `t`), then the H2 and a one-line
   intro. The hero's label is "Lunch Talk" (checklist); the mock-up's "CONFIDENCE · CONNECTION · CONVERSATION" becomes the
   3-phrase tagline in the same spaced style.
2. **Chips over the hero photo** (signature): 4 white rounded speech-bubble cards with a solid round icon (teal, red,
   purple, amber) and two words, floating over the photo corners; desktop only (hidden below a 900px column).
3. **Worry → reframe rows:** a tinted card with a sad-face icon and a quoted worry, a thin arrow, a white card with a
   coloured icon and the better habit (T1 §02).
4. **Pastel cards:** white cards with a hairline border, or tinted with their icon's colour at 10–12 %; solid glyph icons
   (inline SVG) in the card's colour, centred above the title on grids, in a solid round tile on rows.
5. **Timeline rows:** ringed coloured dots on a vertical hairline, a round icon tile, text (T2 §01).
6. **Pill chips** for "Commonly known as" (pale teal, small).
7. Dropped (U22, drawn scenery): watercolour mountains, Taipei 101 and skyline line drawings, the bridge, cherry
   blossoms and leaves, the illustrated avatars (→ icons) and the delivery illustrations (→ icons), the logo and
   "13 FINAL STEP" pill (D1, rule 6). The "PEOPLE / SKILLS / OPPORTUNITIES / TAIWAN" bar is kept once, in the footer strip.

## Build values (read by `build-page.py`)
`pick-colours.py templates/*.png --md` (2026-12-01): `#F9FAF6` 69 % · `#E2EAE7` 7 % · `#08172A` 2.4 % · `#FBF0E1` ·
`#053A44` · `#D84539`: the course mock-ups' palette, so the values are the course page's (`../corporate-training/DESIGN.md`),
one palette per site.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0B1622", "ink": "#4A5969", "mut": "#627180", "d": "#074244", "t": "#0C5757", "tl": "#2C9892", "c": "#C93B2A", "r": "#EB4C36", "b": "#2990F2", "gr": "#3F974C", "p": "#8345CC", "g": "#F0A21E", "sea": "#E3EFEE", "peach": "#FBEFE4", "cr": "#F9F9F7"}` | the page wrapper's colour variables |
| `ROT` | `["t", "r", "g", "p", "b", "gr"]` | icon / card colour rotation (T1 framework: red, green, blue, amber, purple, teal) |

`n` headings · `ink` body · `mut` small print · `d` deep teal (CTA band, number tiles) · `t` teal (labels, outline
buttons, map pins) · `c` red-orange primary buttons (darker on hover) · `sea` pale teal bands and chips · `peach` warm
tints · `cr` page background.

## Sections
Bands alternate cream (`cr`) and pale teal (`sea`); §11 is deep teal. One row per section (the section map has the words):

| # | Section | Look (mock-up) |
|---|---|---|
| 1 | Hero | cream; label + Outfit H1 left ("Taiwan" in teal), tagline, description, red + navy-outline buttons; photo right (rounded, ~50 %) with 4 floating chips; sea facts strip with 5 icon facts and dividers (T1 §01) |
| 2 | About | sea; H2 + definition left, 3 worry → reframe rows right, "Commonly known as" pills; 3 white cards × 4 points below (T1 §02) |
| 3 | Framework | cream; 10 white cards 5×2: number top-left, big coloured icon, title, line (T1 §03) |
| 4 | Session formats | sea; timeline rows: dot · duration · round icon · name + line, "Most popular" badge on 60; white strip of the 5 flow steps with icon tiles (T2 §01 extension bar); handwritten line (T2 notebook) |
| 5 | Who should attend | cream; 5 white cards in a row, big round tinted icon at the top (the avatars' place), title, line (T2 §02) |
| 6 | Workplace application | sea; photo left as tall as the cards, 6 icon cards 3×2 right (T2 §03); card band → §8 |
| 7 | Delivery options | cream; 3 tinted cards (teal, purple, amber) with a round icon, title, description, ticks and a "Best when" foot row (T3 §01); the in-progress photo in the header row right |
| 8 | Customisation | sea; 5 white cards, round tinted icon, centred (T3 §02); band → Customized page |
| 9 | Training across Taiwan | cream; the country's floating map left (`C/map/`), 5 region rows right with a coloured icon tile, places, info note (T3 §03) |
| 10 | Top 6 Lunch Talks | sea; 6 cards 3×2: tinted wave header with a big icon (no photos), icon disc, title, line, round arrow (T4 §01); band → hub |
| 11 | CTA | deep teal band, photo right fading into the teal, white Outfit H2, red + white-outline buttons, handwritten line (T4 §03) |
| 12 | FAQ | cream; two columns of 5 numbered white rows with chevrons, all closed (T4 §02) |
| 13 | Get in touch | sea; white form card left; right: 3 tinted promise cards (teal, amber, red, T5 §02) + "Get in touch directly" rows + handwritten line |
| — | Footer | the global KTI footer, in-page |
