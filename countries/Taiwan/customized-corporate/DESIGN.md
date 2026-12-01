# Taiwan design system (taiwan.knowlesti.com) · Customized Corporate Training

Written 2026-12-01 at Stage 1 from this site's 4 Customized mock-ups (`templates/`, from
`~/Downloads/Taiwan/customized-corporate/`). **Special run** (user, 2026-12-01: "Special run, test draft"): the live page
82690 (built outside this project, `.twc`, Inter + Source Serif 4, cream/sky bands) keeps its words, facts and photos;
this file is the improved look it moves to, built on a new draft test page. The current look only.

## Feel
Fresh, airy and calm: an off-white page washed with pale mist teal, heavy tight sans-serif headings in deep navy, a teal
spaced-capitals label over every heading, one red call to action, and soft pastel cards (pink, mint, cream, lavender)
with bright solid icons (teal, orange, red, purple, green). Taiwan reads through the photos (Taipei 101, local
professionals) and a light handwritten note. The mock-ups' watercolour landscapes (ink-wash mountains, Taipei 101,
bridges, red flowering branches) are drawn scenery: dropped (U22, open question 5) and replaced by soft mist-teal washes.

## Fonts (Google Fonts, loaded by the page)
| Use | Font | Notes |
|---|---|---|
| H1, H2, card titles | **Inter** 800 (H1/H2), 700 (cards) | the mock-ups' heavy grotesque; tracking −0.03em on H1/H2, line height 1.05; already loaded by the live page |
| Body, labels, buttons | **Inter** 400/500/600 | body in slate (`ink`), 16–17px |
| Handwritten lines | **Caveat** 500 | the slanted script of the mock-ups' notes, rotated −6°, navy |

## Motifs
1. **Section header:** teal UPPERCASE label (Inter 600, 12–13px, letter-spacing .22em, `t`), no line in the mock-ups
   (keep it that way), then the heavy navy H2 and a 1–2 line slate intro.
2. **Pastel cards:** quote and option cards tinted pink · mint · cream · lavender, rounded 14px, no border; the quote
   cards have a speech-bubble tail and a big coloured opening quote mark (`“`) in the card's colour.
3. **Solid round icons:** white glyph on a filled circle (teal in the facts strip; teal / orange / red on the promise
   rows; teal / orange / purple / green numbered steps). Line icons in the card colour on the option cards.
4. **Handwritten line** (Caveat): "People, capabilities for a brighter Taiwan" (hero) and "Local insights, lasting
   impact" (topics, FAQ): U21 spacing, 4 lines (section map).
5. **Facts strip:** a white rounded card overlapping the hero's foot, 5 facts with teal circle icons and thin dividers.
6. **Arrows between steps:** thin teal arrow lines between the journey steps.
7. Dropped: the watercolour scenery and the sun discs (U22), the stars/course/date lines of the review cards (content
   rules), the header logo bar and the mock-up footer (the global footer replaces it).

## Build values (read by `build-page.py`)
`bg`, `mist`, `n`, `t`, `d` from `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-01); the
accents and tints from crops of the T1 button, facts icons, quote cards and promise rows and the T2 step circles
(pick-colours on each crop). `c` = the button red `#ED433B` darkened for white text (4.5:1); `r` keeps the bright red
for icons.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#05153D", "ink": "#4A5673", "mut": "#64758C", "t": "#047E81", "d": "#05656E", "c": "#C9302A", "r": "#ED433A", "o": "#F09707", "p": "#8255CD", "gr": "#488137", "sr": "#F8562B", "bg": "#FAFBF9", "mist": "#DEECEC", "mint": "#E7F7F5", "pink": "#FDEDEA", "cream": "#FDF6E7", "lav": "#F4F0FD"}` | the page wrapper's colour variables |
| `ROT` | `["t", "sr", "p", "gr"]` | the journey's numbered steps (T2 §03) |
| `CARDS` | `["r", "p", "o", "t", "r", "t"]` | the fit cards' icon colours, as T2 §02; quote cards `pink · mint · cream · lav`, promise rows `mint · cream · pink` with icons `t · o · r`, option cards `mint · cream · lav` with `t · o · p` |

`n` headings · `ink` body · `mut` small print · `t` teal labels, icons, outline accents · `d` deep teal (enquiry panel,
CTA overlay) · `c` red buttons · `r o p gr sr` icon colours · `mint pink cream lav` card tints · `bg` page · `mist` the
section washes (top-right corner gradients in place of the watercolour).

## Sections
Backgrounds: `bg` with soft `mist` corner washes; alternate plain `bg` and a pale `mint` band so sections stay apart.
One row per section (the section map has the words):

| # | Section | Look (mock-up) |
|---|---|---|
| 1 | Hero | text left (H1 2 lines, intro, red + navy-outline buttons), photo right fading into the page on its left edge (mask), hand line top right; facts strip card overlapping the foot (T1 §01) |
| 3 | Start with what you see at work | 4 pastel speech-bubble quote cards (4 in a row ≥1024px, 2×2 below), then 3 promise rows as tinted cards with solid round icons (T1 §02 left) |
| 4 | Enquiry | white form card left (heading + intro inside the card, as T1 §02 right) + the deep-teal solid panel (Nigeria layout, live panel copy) |
| 5 | Three ways | 3 tinted cards (mint · cream · lavender) with a round number badge and a line icon in the card colour (T2 §01) |
| 6 | Fit | rounded photo left (~45%), 6 white cards 2×3 with coloured icons right (T2 §02) |
| 7 | Journey | 4 steps in a row: solid numbered circle, "STEP 0n" label, name, line; thin teal arrows between (T2 §03) |
| 8 | Topics | 7 white tiles + "See all" in a 4×2 grid (SVG icon art in place of the photos) + a side panel "Other popular topics include" with teal plus icons and a mint "Browse all courses" card (T3 §01) |
| 9 | Locations | text, 4 planning options and the 2-column city list with teal pins left; the country's floating map right (T3 §02) |
| 10 | Testimonials | 3 white cards, teal quote mark, quote, logo + name (T3 §03, no stars, course or date) |
| 11 | FAQ | white rounded rows with a `+`, 2 columns of 5 (T4 §01; the checklist's 10) |
| 12 | CTA | the live dusk-skyline photo with a deep-teal overlay, white centred H2 + intro, red + white-outline buttons, 4 benefits (T4 §02) |
| — | Footer | the global KTI footer in teal (`shared/rules/footer.md`) |
