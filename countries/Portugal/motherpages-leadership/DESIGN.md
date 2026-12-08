# Portugal design system (portugal.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-08) from the 7 Portugal mock-ups (`templates/`, slices in `templates/sections/`). The
current look only.

## Look
- **Base (user, 2026-12-08, Intake, open question 1):** *"Use the mock-up's layouts but find a mix between the
  mock-up's finish and Nigeria's finish, in Portugal's colours of course."* The **mock-ups decide every section's
  layout** (parts, card counts and arrangement, where the photos sit, the light / dark rhythm). The **finish is a mix**,
  all in the palette below (Nigeria's deep green → navy, its amber → coral, its pale greens → warm cream):
  - **From the mock-ups** (what makes the page read as Portugal's): the heavy serif headings and the gold hero
    subtitle · the warm cream page and cream bands · the azulejo tile corners · the dark navy hero and CTA with
    Lisbon photos · bare coloured line icons (no tinted tile) in most cards · the colour-coded tag pills and the
    pale level chips (blue / olive / peach) · the tables' navy head rows · the pathway columns' pale tints · the
    practice cards' photo heads with the title over the photo · the journey's coloured line through numbered
    circles · the arrows between the delivery steps.
  - **From Nigeria's page** (`products/motherpages-leadership/tools/starter-build.py`, the signed-off finish): card
    radius, border and soft shadow, and their hover lift · button shape, height, weight and hover · eyebrow-free
    H2 spacing and the section rhythm (padding, max width, gaps) · table mechanics (row height, cell padding,
    zebra / rules, phones as stacked cards) · the accordion's mechanics · the FAQ's two columns of five · the
    enquiry block, the contact panel and the form's styling (dial code on the baseline) · the body text sizes.
  - **Blended:** cards are white with Nigeria's radius and shadow but the mock-ups' thin warm-grey border; buttons
    are Nigeria's shape in the mock-ups' coral (solid) and navy / white (outline) with the mock-up's arrow; section
    headings use the mock-ups' serif at Nigeria's sizes and spacing.
  Where the mock-up draws a shape the starter lacks, it is drawn in this mixed finish (job guide → *Each domain its
  own sections*).
- **The mock-ups' own feel:** warm and Portuguese. A warm cream page (`#FBF8F5`), white cards with a thin warm-grey
  border, **heavy serif headings** in deep navy, a **dark navy hero** with the photo right, coral solid buttons + navy
  (or white, on dark) outline buttons, cream card bands with a **blue azulejo tile** corner, the closing CTA in navy
  over Lisbon rooftops.
- **Signature motif: the azulejo corner.** A blue-and-white Portuguese tile pattern (`#1870BC` on white) in the
  hero's top corner and the bottom-right corner of every cream band (§3, §9, §13, §14, §15, §19, §20). Drawn as an
  inline SVG tile (a four-petal rosette in a square, repeated and clipped to a quarter circle), decorative only,
  behind nothing (U24).
- **Colour-coded accents:** tags, icons, level chips and journey numbers rotate **blue · teal · olive · gold · coral**
  (the journey's five numbers in that order). Level chips: Foundation pale blue, Intermediate pale olive, Advanced
  pale peach (the mock-ups' legend).
- **Fonts:** headings a heavy serif → **Source Serif 4 800** (already loaded by the site); text **Inter** (on the site).
  The hero subtitle in gold.
- **Icons:** line icons in the accent colours (SVG Style D, `shared/icons/`), no tinted tiles in most sections (the
  mock-ups draw bare coloured icons); §2's capability cards and §4's featured cards draw them larger.
- **Dropped:** the logo / top bar (the theme's), the mock-up footer, the brochure band (§19), all statistics, the
  section numbers (there are none).
- **No map:** the mock-ups show none (§11 is a Lisbon photo + 4 cards + 2 tiles).
- **Section rhythm (U37, 2026-12-08):** plain sections on the cream page take turns with floating panels inset 24px (8px on
  phones, 32 / 22px corners): pale azulejo blue `#E7F0F9 → #F5F8FB` (border `#D6E5F2`) for §3, §7, §11, §15, §19 and warm
  sand `#F3E9D8 → #F9F4EC` (border `#EADFCB`) for §5, §9, §13, §17; cream bands inside a sand panel turn white.
- **Finish (craft rules C1–C15, 2026-12-08):** 16px corners on cards, bands and tiles; one soft resting shadow
  (`0 1px 2px` + `0 8px 24px`, navy at 6–8%) and one hover shadow tinted by the icon colour; card text 15px; focus rings
  `#1870BC` (white on navy).

## Section looks (from the mock-ups)
| § | Look |
|---|---|
| 1 hero | dark navy panel, copy left, photo right (fades into the navy), azulejo top corner; 4 fact tiles in one row under the buttons, split by thin rules |
| 2 what is | copy left, 4 square capability cards right (big icon, 2-line title); the 6 facts as a 3 × 2 strip (icon, bold label, line); a link with an icon under it |
| 3 problems | 6 cards 3 × 2: icon left, coloured tag pill, bold 2-line problem, line, "View … course →"; cream band (icon, title, line, coral button, tile corner) |
| 4 featured | 6 cards 3 × 2: icon, tag pill, course name, line; audience · level under a rule; "View course →" |
| 5 catalogue | full-width accordion bars: the open bar navy (icon, name, "<n> courses" pill, chevron) with 4 course cards inside; closed bars white |
| 6 pathways | 3 tinted columns (blue · olive · peach): icon, title, line, level pill, 3 numbered course rows with level chips; a legend bar under them |
| 7 compare | a real table: navy head row (icon + course name), row heads bold, level chips in row 1 |
| 8 journey | 5 step cards joined by a coloured line through numbered circles (blue → coral); Outcomes card right (5–6 ticks) |
| 9 skills | 6 tall cards (icon, title, line, level chip); a cream band with a book icon, serif title, line and Lisbon rooftops + tile on the right |
| 10 applications | 6 cards 3 × 2 (icon, title, 4 ticks); a cream band with a centred coral button |
| 11 Portugal context | Lisbon photo left (bleeds to the edge), 4 cards right, 2 coloured fact tiles (blue · olive) under them |
| 12 delivery | 5 step cards with arrows between; "What you can expect" card right |
| 13 formats | a table with a navy head row (icons in the heads), delivery chips; a cream band with a coral button |
| 14 standard vs customised | 2 panels (pale blue · pale cream); a strip of 5 icon steps + the coral button |
| 15 facilitators | 6 cards 3 × 2 (icon left, title, line); a cream band |
| 16 testimonials | 3 quote cards (coloured quote mark, quote, logo + name) |
| 17 practice | 3 cards with a landscape photo head (title over it, white serif) and 4 labelled rows |
| 18 insights | 5 small cards (icon, title, line) |
| 19 related | 6 cards 3 × 2 (icon left, title, line, link) |
| 20 FAQ | the starter's two columns of five (job guide); the mock-up's 4 groups set the order; cream band "Still have a question?" |
| 21 CTA | navy band, centred serif H2, 3 points, coral + white-outline buttons, 4 service points; Lisbon rooftops left and right |

## Palette (sampled 2026-12-08)
`pick-colours.py templates/*.png --md`: `#FBF8F5` page (74.8 %), `#032949` navy (4.8 %), `#E0E2E4` line, `#040A2F`
text, `#103E67` navy 2, `#C7582E` coral, `#B4D4EC` pale blue, `#EFD4BA` peach. Accents sampled from the pixels (tags,
journey numbers, chips): coral button `#C4542C`, blue `#1870BC` (tag `#185898`), teal `#008880`, olive `#687C2C`
(tag `#58702C`), gold `#C08C1C`, Foundation chip `#B4D4EC`, Intermediate chip `#D4D8AC`, Advanced chip `#F0CCB8`,
cream band `#F8F4EC`, hero / CTA navy `#002444`, table head `#103C60`.

## Build values (read by `build-page.py`)
Key names are the starter's (Nigeria's): `deep` = the dark brand colour, `green` = its mid tone, `amber` = the button /
highlight colour on this site (coral), `blue` = the pale tint.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#032949", "green": "#103E67", "green2": "#0B3459", "navy": "#002444", "ink": "#37405B", "mut": "#535C73", "bg": "#FBF8F5", "tint": "#F8F4EC", "blue": "#E8F1F8", "line": "#E0E2E4", "amber": "#C4542C", "sky": "#1870BC", "teal": "#008880", "olive": "#687C2C", "gold": "#C08C1C", "coral": "#C4542C", "chipF": "#B4D4EC", "chipI": "#D4D8AC", "chipA": "#F0CCB8"}` | the page wrapper's colour variables |
| `ROT` | `["sky", "teal", "olive", "gold", "coral"]` | icon / tag colour rotation (the mock-ups' order) |
| `FONTS` | `{"head": "Source Serif 4", "body": "Inter"}` | both already loaded by the site |
