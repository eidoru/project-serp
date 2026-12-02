# Nigeria design system (nigeria.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-02) from the 7 Nigeria mock-ups (`templates/`, slices in `templates/sections/`). The current
look only. The same family as the live Nigeria Customized page (8417: Inter + Source Serif 4, deep green, amber accents),
so the two pages sit together on the site.

## Look
- **Mood:** calm, premium, light: near-white sections (`#F9FBFA`) alternating with very pale green / blue tints, white
  cards with soft shadows and pastel-tinted card backgrounds that rotate through the accent family.
- **Fonts:** headings a heavy, tightly set **serif** (Source Serif 4 700, navy `#0F2235`); body, labels and buttons
  **Inter** (400–700). Eyebrows: 12px Inter 700, letter-spaced uppercase, deep green, with a short green line after them.
- **Accents (icons, chips, card tints), in rotation:** green · amber · indigo · coral · teal. Icons are solid glyphs in
  soft tinted circles (as the mock-ups), inline SVG.
- **Buttons:** solid deep green with a white arrow (primary) · white with a green outline (secondary) · white on the dark
  CTA band.
- **Level chips:** Foundation = green tint · Intermediate = amber tint (blue in the §6 legend: use amber everywhere,
  one colour per level) · Advanced = coral or indigo tint (pick one at the build; the mock-ups mix them).
- **Signature motifs:** (1) the **Lagos skyline with the Lekki–Ikoyi cable bridge**, faded into the top-right of section
  headers (§3, §5, §7, §11, §13, §16, §18, §19, §21): one wide photo reused as a soft background, never behind text;
  (2) the **handwritten tagline** ("Stronger People, Stronger Nigeria", "Practical Leadership for a Stronger Nigeria",
  "Developing Leaders for a Stronger Nigeria", "Real Learning. Real Impact.", "Ideas for a Stronger Nigeria") in a script
  font, dark green with a green brush underline; U21 spacing (gaps of 3–4 sections); (3) **card bands**: a white rounded
  band with a round dark-green icon, a serif heading, one line and a green button (§3, §6, §9, §13, §15, §20).
- **Dropped:** the big grey section numbers (D1), the small Nigeria map silhouettes and dotted Nigeria shapes, the
  portrait photos in testimonials.

## Sections (the mock-up's layout, one row each)
| § | Layout |
|---|---|
| 1 Hero | text left (eyebrow, H1 two lines, subtitle, intro, 2 buttons, 4 fact tiles, trust line), photo right bleeding to the edge with a soft white fade on its left; hand line top right |
| 2 What is | 2 columns: text left · 2×2 capability cards right; then a 6-cell facts strip in one white card with dividers; text link |
| 3 Problems | 3×2 tinted cards (icon, tag chip, bold problem, line, link); card band |
| 4 Featured | 3×2 white cards (icon, tag chip, title, line, a footer row: audience · level · View course) |
| 5 Catalogue | 6 accordion rows (icon, area, line, count badge, chevron); open row shows 4-up course cards |
| 6 Pathways | text + 3 pathway cards (left 2/3) · photo (right 1/3); band with a level legend |
| 7 Compare | table: a label column + 4 course columns with tinted heads and level chips |
| 8 Journey | 5 numbered icon steps on a line (left 2/3) · Outcomes panel with 6 ticks (right 1/3) |
| 9 Skills | 6 cards in a row (chip, icon, name, lines); band |
| 10 Applications | 3×2 function cards with bullets (left 60%) · photo (right); button + line |
| 11 In Nigeria | 4 cards in a row; 2 wide stat/fact cards |
| 12 Delivery | 5 step cards with arrows (left 2/3) · "What you can expect" list card (right 1/3) |
| 13 Formats | 6-row table with chips; band |
| 14 Standard vs customised | 2 list cards (left 2/3) · photo (right); 5 icon steps in one strip; button |
| 15 Facilitators | 3×2 small cards; band |
| 16 Testimonials | 3 quote cards (quote mark in the accent colour, logo + name at the foot) |
| 17 Practice | 3 example cards (icon, title, sector; challenge · audience · solution · application rows); photo in the header |
| 18 Insights | 5 tinted idea cards |
| 19 Related | 3×2 link cards |
| 20 FAQ | 4 group columns of accordions (10 questions: 3 · 3 · 2 · 2); band |
| — Enquiry | the Customized enquiry layout (deep-green panel + white form card) |
| 21 CTA | full-width deep-green band, skyline faded right, centred heading, 3 points, 2 buttons, 4 service points |

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-02): `#034836` (3.2 %) and `#065C40` are the
greens, `#070A2B` / `#1A223C` the text navies, `#F9FBFA` the page background (73.7 %), `#DCEBF0` the pale blue tint.
Accent hues (amber, indigo, coral, teal) are too small a share to be picked: taken from the Nigeria Customized page's
palette, which the mock-ups match.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#034836", "green": "#065C40", "green2": "#0B5640", "navy": "#0F2235", "ink": "#33424F", "mut": "#5F6D78", "bg": "#F9FBFA", "tint": "#EEF5F1", "blue": "#DCEBF0", "line": "#D3E0D9", "amber": "#E3A21A", "indigo": "#3D3FB8", "coral": "#E5534B", "teal": "#1C9D84"}` | the page wrapper's colour variables |
| `ROT` | `["green", "amber", "indigo", "coral", "teal"]` | icon / card colour rotation |
| `FONTS` | `{"head": "Source Serif 4", "body": "Inter", "hand": "Caveat"}` | Google Fonts (Inter is already on the site) |
