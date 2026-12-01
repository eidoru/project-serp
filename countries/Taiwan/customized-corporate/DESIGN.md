# Taiwan design system (taiwan.knowlesti.com) · Customized Corporate Training

Written 2026-12-01 at Stage 1 from this site's 4 Customized mock-ups (`templates/`, from
`~/Downloads/Taiwan/customized-corporate/`). **Special run** (user, 2026-12-01: "Special run, test draft"): the live page
82690 (built outside this project, `.twc`, Inter + Source Serif 4, cream/sky bands) keeps its words, facts and photos;
this file is the improved look it moves to, built on a new draft test page. The current look only. Tweaks 1 (user,
2026-12-01: "make sure that the draft looks and feels like the live page … just the vibe"): deep-teal headings, a short teal
rule over each label, white and pale-mint bands, rust-red buttons, the CTA as the live page's; no handwritten lines.

## Feel
Fresh, airy and calm, with the live page's feel: white and pale-mint bands, heavy tight sans-serif headings in deep teal,
a short teal rule and a teal spaced-capitals label over every heading, one rust-red call to action, and soft pastel cards (pink, mint, cream, lavender)
with bright solid icons (teal, orange, red, purple, green). Taiwan reads through the photos (Taipei 101, local
professionals). The mock-ups' watercolour landscapes (ink-wash mountains, Taipei 101,
bridges, red flowering branches) are drawn scenery: dropped (U22, open question 5) and replaced by soft mist-teal washes.

## Fonts (Google Fonts, loaded by the page)
| Use | Font | Notes |
|---|---|---|
| H1, H2, card titles | **Inter** 800 (H1/H2), 700 (cards) | the mock-ups' heavy grotesque; tracking −0.03em on H1/H2, line height 1.05; already loaded by the live page |
| Body, labels, buttons | **Inter** 400/500/600 | body in slate (`ink`), 16–17px |

## Motifs
1. **Section header:** a short teal rule (34 × 3px, the live page's motif, Tweaks 1), the teal UPPERCASE label (Inter 700,
   12.5px, letter-spacing .2em, `t`), then the heavy deep-teal H2 and a 1–2 line slate intro.
2. **Pastel cards:** quote and option cards tinted pink · mint · cream · lavender, rounded 14px, no border; the quote
   cards have a speech-bubble tail and a big coloured opening quote mark (`“`) in the card's colour.
3. **Solid round icons:** white glyph on a filled circle (teal in the facts strip; teal / orange / red on the promise
   rows; teal / orange / purple / green numbered steps). Line icons in the card colour on the option cards.
4. **Facts strip:** a slim full-width white band right under the hero (36 px below the buttons); its 5 equal columns inside
   the content width, a small teal circle icon beside each line, thin dividers (Tweaks 1–3).
5. **Step rail:** numbered circles on a thin rail above the journey's white step cards (Tweaks 1, U26).
6. Dropped (Tweaks 1: also the handwritten lines): the watercolour scenery and the sun discs (U22), the stars/course/date lines of the review cards (content
   rules), the header logo bar and the mock-up footer (the global footer replaces it).

## Build values (read by `build-page.py`)
`bg`, `mist`, `n`, `t`, `d` from `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-01); the
accents and tints from crops of the T1 button, facts icons, quote cards and promise rows and the T2 step circles
(pick-colours on each crop). `c` = the button red `#ED433B` darkened for white text (4.5:1); `r` keeps the bright red
for icons. Tweaks 1: `n` → the live page's deep teal `#12403C`, `c` → rust red `#B9472B` (5.2:1), `bg` white, `mint` `#F0F7F5`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#12403C", "ink": "#4A5673", "mut": "#64758C", "t": "#047E81", "d": "#05656E", "c": "#B9472B", "r": "#ED433A", "o": "#F09707", "p": "#8255CD", "gr": "#488137", "sr": "#F8562B", "bg": "#FFFFFF", "mist": "#DEECEC", "mint": "#F0F7F5", "pink": "#FDEDEA", "cream": "#FDF6E7", "lav": "#F4F0FD"}` | the page wrapper's colour variables |
| `ROT` | `["t", "sr", "p", "gr"]` | the journey's numbered steps (T2 §03) |
| `CARDS` | `["r", "p", "o", "t", "r", "t"]` | the fit cards' icon colours, as T2 §02; quote cards `pink · mint · cream · lav`, promise rows `mint · cream · pink` with icons `t · o · r`, option cards `mint · cream · lav` with `t · o · p` |

`n` headings · `ink` body · `mut` small print · `t` teal labels, icons, outline accents · `d` deep teal (enquiry panel,
CTA overlay) · `c` red buttons · `r o p gr sr` icon colours · `mint pink cream lav` card tints · `bg` page · `mist` the
section washes (top-right corner gradients in place of the watercolour).

## Sections
Backgrounds (Tweaks 1, as the live page): white and the pale `mint` band in turn, a soft `mist` corner wash on the hero
and the FAQ.
One row per section (the section map has the words):

| # | Section | Look (mock-up) |
|---|---|---|
| 1 | Hero | text left (H1 2 lines, intro, red + deep-teal-outline buttons), photo right fading into the page on its left edge (mask); side by side down to 768 px (Tweaks 7), the photo hidden and not downloaded on phones (Tweaks 6); the facts strip as a slim full-width band under it |
| 3 | Start with what you see at work | 4 pastel speech-bubble quote cards (4 in a row ≥1024px, 2×2 below), then 3 promise rows as tinted cards with solid round icons (T1 §02 left) |
| 4 | Enquiry | BG-01 (the Taipei riverside photo, 42 %, fading at the band's edges) behind; white form card left (heading + intro inside the card) + the deep-teal panel: the live consultant photo on top filling the spare height (U28), "Talk to our training consultants" and the 4 live items below (Tweaks 1, 2) |
| 5 | Three ways | 3 white cards with a coloured top edge, a solid icon circle and a large pale number (01–03), title and line aligned across the cards (Tweaks 1) |
| 6 | Fit | rounded photo left (~45%), 6 white cards 2×3 with coloured icons right (T2 §02) |
| 7 | Journey | 4 numbered circles (teal · orange · purple · green) on a thin rail above 4 white step cards (short colour rule, STEP 0n, name, line) (Tweaks 1) |
| 8 | Topics | 4 × 2 white cards, each with an abstract SVG header in its colour (circles, wave, dot grid) carrying the arrow, the icon tile overlapping its edge, title, line; one full-width band: "Other popular topics include: …" as one sentence of teal links + a "Browse all 1,500+ courses" button (Tweaks 1–3) |
| 9 | Locations | left: heading, two mint stat tiles (17 locations · 5 regions) and the 5 regions as white cards in two columns (coloured left edge and pin = the map's region colour, a count badge, the places); right: the floating map (440 px), centred on the left column; then the 4 planning options as white cards in a row; "How we deliver" as one slim mint row, icons beside the words (Tweaks 1–5) |
| 10 | Testimonials | 3 white cards, teal quote mark, the quote in Inter (not the theme's blockquote font), logo box + name (no stars, course or date); on phones the logo sits beside the name (Tweaks 6) |
| 11 | FAQ | white rounded rows with a `+`, 2 columns of 5 (T4 §01; the checklist's 10) |
| 12 | CTA | deep teal, the dusk photo fading in from the right (mask, no overlay over it), copy left (at most 52 % wide, ending where the photo fades in), the hero's buttons (red + white outline), the 4 benefits as ticks in 2 columns (1 below 960 px); side by side down to 768 px, the photo hidden on phones (Tweaks 1, 7) |
| — | Footer | the global KTI footer in teal (`shared/rules/footer.md`) |
