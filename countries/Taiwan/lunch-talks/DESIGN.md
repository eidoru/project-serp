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
| Handwritten lines | **Caveat** 500 | §4 formats only (T2 notebook); removed from §11 (user, Tweaks 1) and §8 (user, Tweaks 2: "Remove the handwritten tagline in customisation") |

## Motifs
1. **Spaced label:** small UPPERCASE label (Inter 600, 12px, letter-spacing .24em, teal `t`), then the H2 and a one-line
   intro. The hero's label is "Lunch Talk" (checklist); the mock-up's "CONFIDENCE · CONNECTION · CONVERSATION" becomes the
   3-phrase tagline in the same spaced style.
2. **Hero photo full height** (user, Tweaks 1, 2026-12-01): the photo fills the hero's right 52 % (the copy keeps to the left 47 %, so no heading touches it) from top to bottom,
   faded (U27) and blurred (a backdrop blur, strongest at its left edge) into the cream; no chips around it. Below a 900px
   column it is an ordinary rounded photo under the buttons.
3. **Worries as a conversation:** each worry is a tinted speech bubble (sad-face icon, left), answered by its reframe in
   a deep-teal bubble (right), all in one white panel (T1 §02).
4. **Pastel cards:** white cards with a hairline border, or tinted with their icon's colour at 10–12 %; solid glyph icons
   (inline SVG) in the card's colour. Panels: several items in one white card divided by hairlines (§2, §6, §9, §13).
5. **Accent edges:** a coloured top border (tiles, §8), left border (rows, §5) or inset top line (columns, §2).
6. **"Commonly known as"** as a quiet list under §2's definition: a spaced teal label with a hairline, the names in 2
   columns with small teal dots (Tweaks 3; the chip bar of Tweaks 2 was not liked).
7. **Deep-teal solids** (`d`) for emphasis: the hero facts strip, the 60-minute card's head and ring, §9's planning
   panel, §13's contact card, the card bands.
8. **Related-card art:** the live page 80126's style and palette (user, Tweaks 1: "use the same svg color palette from the
   live web"): flat two-tone drawings in `#2b5cb8` · `#24203f` · `#174a85` · `#6a9fd8` on a `#eef4fb` disc, on a
   warm-white `#FBFAF6` head; arrows in `#2b5cb8`.
9. Dropped (U22, drawn scenery): watercolour mountains, Taipei 101 and skyline line drawings, the bridge, cherry
   blossoms and leaves, the illustrated avatars (→ icons) and the delivery illustrations (→ icons), the logo and
   "13 FINAL STEP" pill (D1, rule 6), the "PEOPLE / SKILLS / OPPORTUNITIES / TAIWAN" bar (user, Tweaks 1: removed).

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
Bands alternate cream (`cr`) and pale teal (`sea`); §11 is deep teal. One row per section (the section map has the words).
Rows marked † were redesigned at the user's request (Tweaks 1, 2026-12-01: "Redesign …"):

| # | Section | Look |
|---|---|---|
| 1 | Hero † | cream; label + Outfit H1 left ("Taiwan" in teal), tagline, description, red + navy-outline buttons; the photo spans the section's height at the right (motif 2); a deep-teal facts strip (5 facts, gold icons) right under the buttons, over the photo's foot |
| 2 | About † | sea; H2 + definition + the *Commonly known as* list left (motif 6), the 3 worries as a conversation right (motif 3); one white panel of 3 columns (Why it matters · Problems it addresses · Participants leave able to), each with a coloured inset top line |
| 3 | Framework | cream; 10 white cards 5×2: number top-left, big coloured icon, title, line (T1 §03) |
| 4 | Session formats † | sea; 5 duration cards (a big number on a tinted head, icon, name, line, note at the foot), every head the same height, every note box 2 lines (3 in 1000–1079px columns) so the hairlines align; the 60-minute card with a deep-teal head and ring and a red "Most popular" badge pinned top-right; a white panel with the learning flow as a numbered stepper on a line; handwritten line |
| 5 | Who should attend † | cream; H2 + intro left with a peach reassurance card (amber icon, its first sentence as the heading) whose bottom aligns with the last role row; 5 role rows right (round tinted icon, coloured left edge) |
| 6 | Workplace application † | sea; the photo left as tall as one white panel of the 6 situations in 2 columns (hairlines between); card band → §8 |
| 7 | Delivery options † | cream; header row with the in-progress photo; 3 cards with a solid coloured head (teal, purple, amber) holding the icon, name and subline; white body; tinted "Best when" foot |
| 8 | Customisation † | sea; H2 and intro left with the Session Length card under them (the 5 lengths as chips, bottom aligned with the tiles; Tweaks 3), no closing note, no handwritten line; the other 4 options as white tiles with a coloured top edge, 2×2, right; band → Customized page |
| 9 | Training across Taiwan † | cream; H2, counts and a white legend panel of the 5 regions (pin tiles in the map's region colours) left, the country's floating map right (`C/map/`, no caption, at most 440px wide so the legend column sets the height); a deep-teal "Planning for several teams or sites?" panel below, the onsite-availability note as its footnote |
| 10 | Top 6 Lunch Talks † | sea; 6 white cards 3×2 with the live page's art (motif 8), title, line, round arrow; band → hub |
| 11 | CTA † | deep teal band, photo right fading into the teal, white Outfit H2, red + white-outline buttons; a slim trust strip (about 80px) of 3 points along the bottom edge, as the live course page's (`.nx3`) and Customized page's (`.ben4`) CTAs; no handwritten line |
| 12 | FAQ | cream; two columns of 5 numbered white rows with chevrons, all closed (T4 §02) |
| 13 | Get in touch † | sea; the 3 promises in one white strip; white form card left; the aside exactly as tall as the form (U28): the live page's deep card (How we can help, email, website) with the Kaohsiung photo (IMG-05) filling its foot, fading in from the teal |
| — | Footer | the global KTI footer, in-page |
