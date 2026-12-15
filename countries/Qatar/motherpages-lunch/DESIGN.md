# Qatar design system (qatar.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-15, from the user's **Qatar lunch kit** (special run:
`~/Downloads/Qatar-Lunch-Kit/`): the desktop mock-ups `templates/template-1–3.png` (Part 1 hero → library · Part 2 help,
facts, Get in Touch · Part 3 footer bar; slices in `templates/sections/`), the phone mock-up `templates/mobile.png`
(780 px wide, the phone layout of every section), the kit's working HTML preview `templates/kit-preview.html` (embedded
images stripped: its CSS gives exact values), `templates/kit-readme.txt` and `templates/kit-topics.csv`. Avada site with a
**left side header (~360 px)**: the page lives in a ~1080 px column at 1440, so every layout uses container queries.

## Feel
Bright, airy and editorial: a near-white hero with a soft pink-to-mist wash, a navy Plus Jakarta Sans H1 with the number
and "Qatar" in **wine**, an amber tagline, a big search bar, a rounded photo card with a wine offset slab behind it,
thin amber concentric circles (top right) and a dot grid (bottom left) as the motif. Below: an icon strip of areas in
pastel discs, a mist library band of white area cards, a white help section, one **deep navy** facts strip, and a mist
Get in Touch band with a white side panel. Amber short rules before small tracked wine eyebrows. Qatar's own maroon (the
flag's) is the brand colour; the flag shows only as the small chip icon in the hero.

## Fonts
- Headings, H1, figures, card titles, buttons: **Plus Jakarta Sans** 700 / 800, tight letter-spacing (−.02 to −.035em).
  The theme loads it (`DOMAIN.md` → Theme fonts).
- Body, lists, labels, form: **Inter** 400 / 500 / 600 (the kit's), **loaded by the page** (a Google Fonts link at the
  top of the Code Block, with Plus Jakarta Sans 600–800; section map question 9; Stage 2, 2026-12-15).
- Eyebrows: Plus Jakarta Sans 800, 12–13 px, uppercase, letter-spacing .16em, wine, with a 28 px amber rule before (and
  after, when centred).

## Build values (read by `build-page.py`)
From the kit's CSS (`kit-preview.html` custom properties) and `pick-colours.py templates/*.png` (2026-12-15: `#FCFCFD`
84 %, navy `#0B1F4D` 5.7 %, wine `#8C1136` 2.5 %, mist `#DFEAEF`, blue `#1766C5`), which agree. Contrast checked
2026-12-15 (WCAG): white on wine 9.2:1, white on navy 15.9:1, amber on navy 7.5:1, muted on white 6.4:1 / on mist 5.9:1.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"navy": "#0B1F4D", "wine": "#8F0E35", "wine2": "#A41D47", "amber": "#F2A01A", "amberText": "#B06A00", "blue": "#1666C5", "teal": "#12786E", "ink": "#0B1F4D", "muted": "#51607A", "bg": "#FFFFFF", "soft": "#F6F7FB", "line": "#E2E6EF", "pinkWash": "#FBEFF3"}` | the page wrapper's colour variables. `amber` only for rules, icons and text on navy (2.1:1 on white); `amberText` for the tagline (large text, 4.0:1) |
| `AREA` | `[["#A41D47", "#FCE9EF", "#A41D47"], ["#1666C5", "#E8F2FF", "#1666C5"], ["#0A7991", "#DEF5FC", "#086A80"], ["#5148BD", "#ECECFF", "#5148BD"], ["#AF6204", "#FFF1D7", "#965302"], ["#CE4069", "#FFEAF1", "#B0305A"], ["#2E8050", "#DEF6EE", "#266D44"], ["#087E71", "#DEF6EE", "#076B60"]]` | the 8 area colours in *Areas* order: icon colour, tint, text colour on the tint (≥ 4.5:1) |
| `RADIUS` | `{"card": 18, "btn": 8, "pill": 999, "photo": 44}` | corners as the mock-ups |
| `SHADOW` | `0 10px 30px rgba(11,31,77,.06)` | the cards' soft navy shadow |

## Areas (the page shows 8; `talk-catalogue.md` keeps the 16)
Mauritius's `GROUPS` (user, Mauritius Tweaks 1, 2026-12-08: *"Please reduce. It's too many."*), as Czech Republic and
Greece. Colours from the kit's `.c1–.c8` / wine classes; the count-pill text darkened where the kit's value is under 4.5:1
on its tint.

| # | Area (page) | Catalogue areas | Talks | Icon | Colour · tint · text |
|---|---|---|---|---|---|
| 1 | Leadership & Management | Leadership & Management | 16 | compass | `#A41D47` · `#FCE9EF` · `#A41D47` (6.3:1) |
| 2 | Communication & Relationships | Communication & Presenting · Feedback & Difficult Conversations · Networking & Relationships | 46 | speech bubbles | `#1666C5` · `#E8F2FF` · `#1666C5` (5.0:1) |
| 3 | Productivity & Time | Productivity & Time Management | 18 | stopwatch | `#0A7991` · `#DEF5FC` · `#086A80` |
| 4 | Business, Projects & Technology | Project Management & Business Skills · Technology · Finance | 28 | clipboard / monitor | `#5148BD` · `#ECECFF` · `#5148BD` (6.0:1) |
| 5 | Learning, Thinking & Creativity | Learning & Thinking Skills · Creativity | 33 | open book / bulb | `#AF6204` · `#FFF1D7` · `#965302` |
| 6 | Mindset & Well-being | Mindset & Self-Awareness · Well-being & Resilience | 38 | brain / heart pulse | `#CE4069` · `#FFEAF1` · `#B0305A` |
| 7 | Workplace, HR & Compliance | HR & Workplace · Compliance | 33 | people / shield | `#2E8050` · `#DEF6EE` · `#266D44` |
| 8 | Sales & Customer Service | Sales & Commercial Skills · Customer Service | 20 | trend arrow / headset | `#087E71` · `#DEF6EE` · `#076B60` |

232 in all. Icons: SVG Style D line glyphs (`shared/icons/`), stroke in the area colour on the tint disc, as the kit.

## Sections (the mock-ups' order; layout = section map question 1)
| # | Section · id | Look (desktop · phone from `mobile.png`) |
|---|---|---|
| 1 | Hero · `mlt-hero` | white → pink-wash gradient, amber concentric arcs top right, dot grid under the photo · pill (pale wine tint, book icon) · H1 navy 800 ~64 px, "in Qatar" wine · amber tagline · muted 2-line intro · search bar (white, 1px line, magnifier, wine **Search** button inside) · **Explore All Topics ↓** (navy, filled) + second button (outlined navy) · photo card right, 44 px top-right corner curve, wine slab offset behind it, white chip "Doha, Qatar" with a small flag at its lower left · phone: text first, the photo under the buttons |
| 2 | Area strip · `mlt-areas` | white band under a 1px line: one row of 8 tiles (pastel disc 54 px + icon + navy 600 label) · phone: 4 × 2 grid |
| 3 | Library · `mlt-topics` | mist `#F6F7FB` band · eyebrow "Browse the directory" · H2 "All Lunch & Learn Topics" with "(232)" in wine · search field + Filter button on the right · 3 columns of white cards (18 px corners, 1px line, soft shadow): icon tile, area name (2 lines max), count pill, 4 numbered talks (number in the area colour, names alternating navy / blue as links), a rule, "View all n topics →" in wine · the promo tile last: wine gradient, amber star, "230+ Topics. Countless Learning Possibilities.", "Ask for a recommendation →" · phone: 1 column |
| 4 | Help · `mlt-help` | white · centred eyebrow with rules both sides, H2 "Let's find the right fit for your team" · 3 cards (icon tile blue / wine / green, H3, one line) · centred wine button with ↗ · phone: 1 column |
| 5 | Facts · `mlt-facts` | navy `#0B1F4D` strip: 7 items divided by thin light rules, each a 52 px disc (translucent area colour) with a white icon, white 800 figure, light label · phone: 2 columns |
| — | Get in Touch · `mlt-enquire` | mist band · eyebrow "Plan your lunch talk", H2 "Get in Touch", 3 badges (amber bolt, green shield, blue sliders) · the form left (navy **Send Enquiry** button) · white side panel right (18 px corners): wine-tint icon tile + H3 "We're Here to Help", muted text, phone / mail / web rows with wine line icons, a rule, the bar chart (SVG, the area colours) beside the KTI Qatar logo, wine tagline "Empowering Potential. Elevating Performance." · phone: stacked |
| — | Footer | Avada: the in-page global KTI footer (`shared/rules/footer.md`; the mock-up's slim link bar is the same idea), as the Qatar leadership page |

## Selectors (for `kti.report` filters)
Set at the build (2026-12-15): Option B `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}` (one size and
place across areas); Option A `{buttons: '.mlt-choices button', items: '.mlt-grid > li:not([hidden])'}` changes size on
purpose (a filtered area opens its card). Area strip `.mlt-cat`, facts rows `.mlt-gtile` (both set the area of both options).
