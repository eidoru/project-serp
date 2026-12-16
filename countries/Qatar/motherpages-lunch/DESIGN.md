# Qatar design system (qatar.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-15, from the user's **Qatar lunch kit** (special run:
`~/Downloads/Qatar-Lunch-Kit/`): the desktop mock-ups `templates/template-1–3.png` (Part 1 hero → library · Part 2 help,
facts, Get in Touch · Part 3 footer bar; slices in `templates/sections/`), the phone mock-up `templates/mobile.png`
(780 px wide, the phone layout of every section), the kit's working HTML preview `templates/kit-preview.html` (embedded
images stripped: its CSS gives exact values), `templates/kit-readme.txt` and `templates/kit-topics.csv`. Avada site with a
**left side header (~360 px)**: the page lives in a ~1080 px column at 1440, so every layout uses container queries.

## Feel
Bright, airy and editorial: a near-white hero with a soft pink-to-mist wash, a navy Plus Jakarta Sans H1 with the number
and "Qatar" in **wine**, an amber tagline, a big search bar, a full-height photo flush with the section's right edge
(left corners rounded), the leadership page's arch (a wine band and a gold line along its big top-left curve) as the motif (2026-12-15). Below: an icon strip of areas in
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

## Areas (the page shows all 17: user, Tweaks 3, 2026-12-16)
*"Can you revise the category icons to include: Leadership, Communication, Feedback, Networking, Productivity, Learning,
Mindset, Well-being, HR & Workplace, Project Management, Sales, Compliance, Creativity, Technology, AI & Digital, Customer
Service, Finance"*: the kit's 17 categories, in the user's order and words, one per catalogue area (`talk-catalogue.md`), on
the strip, the library pills and cards, and the facts band's topic list (one area set for the page). Before: 8 merged areas
(Mauritius's `GROUPS`). The pill dots keep the old group's colour (`AREA` index); the card banners cycle the 8 `BAN` tones.
Icons: SVG Style D library glyphs (`shared/icons/`), in the strip wine with gold accents on the pale wine disc.

| # | Area (page = strip label) | Catalogue area | Talks | Icon | Dot (`AREA` #) |
|---|---|---|---|---|---|
| 1 | Leadership | Leadership & Management | 16 | compass | 1 |
| 2 | Communication | Communication & Presenting | 17 | chat | 2 |
| 3 | Feedback | Feedback & Difficult Conversations | 8 | dialogue | 2 |
| 4 | Networking | Networking & Relationships | 21 | network | 2 |
| 5 | Productivity | Productivity & Time Management | 18 | hourglass | 3 |
| 6 | Learning | Learning & Thinking Skills | 25 | book | 5 |
| 7 | Mindset | Mindset & Self-Awareness | 19 | mindset | 6 |
| 8 | Well-being | Well-being & Resilience | 19 | heart | 6 |
| 9 | HR & Workplace | HR & Workplace | 24 | people | 7 |
| 10 | Project Management | Project Management & Business Skills | 18 | kanban | 4 |
| 11 | Sales | Sales & Commercial Skills | 11 | chart | 8 |
| 12 | Compliance | Compliance | 9 | shield-check | 7 |
| 13 | Creativity | Creativity | 8 | bulb | 5 |
| 14 | Technology | Technology | 4 | monitor | 4 |
| 15 | AI & Digital | AI & Digital (the kit's 6: 3 from Technology, 3 from Sales) | 6 | robot | 4 |
| 16 | Customer Service | Customer Service | 6 | headset | 8 |
| 17 | Finance | Finance | 3 | coins | 4 |

232 in all.

## Sections (the mock-ups' order; layout = section map question 1)
| # | Section · id | Look (desktop · phone from `mobile.png`) |
|---|---|---|
| 1 | Hero · `mlt-hero` | white at the top into warm off-white `#FBF8F6` at the foot (vertical, 2026-12-15) · pill (pale wine tint, book icon) · H1 navy 800 ~64 px, "in Qatar" wine · amber tagline · muted 2-line intro · **Explore All Topics ↓** (navy, filled) + second button (outlined navy), 30 px under the intro (Tweaks 2, 2026-12-15: the search bar removed) · a facts row under them (Option A, the pick): a 1px `#EADFE3` rule, then 4 facts in 2 × 2 with 20 px wine line icons, 15 px Inter navy, the figures Plus Jakarta 800 wine: **232** talks in 17 areas · **60–90** minute sessions · Onsite, virtual or blended · Qatar-wide delivery (one column on phones) · **photo full height, flush with the section's top, right and bottom** (44 % of the page, 40 % up to 1150 px; `object-fit: cover`, `object-position: 50% 28%` for the final photo, Stage 4 2026-12-15) under the leadership page's arch: a very large top-left curve with a 16 px wine band along it and a 2 px gold line outside, the other corners square (follow-up, 2026-12-15); the text column never reaches it (Tweaks 1, 2026-12-15: the amber circles, wine slab, Doha chip and dot grid removed) · page under 1000 px (laptops beside the side header): the photo under the text as a 300–420 px banner, flush right and bottom · phone: photo hidden |
| 2 | Area strip · `mlt-areas` | warm off-white `#FDF9F7` band, a 3 px wine-and-gold rule on top, 1px line under: 17 tiles in centred rows of 9 (the kit's 9 · 6 under 1000 px of page · 4 under 768 · 3 under 480; Tweaks 3, 2026-12-16; before, one row of 8) (pale wine disc 56 px, Style D icon 40 px in wine with gold accents, navy 600 label; no talk count under it since 2026-12-16, user: "hide the numbers below the category icons", the count only in the aria-label); hover lifts the disc with a faint wine ring; on = wine disc, white icon, wine label (follow-up, 2026-12-15: no area colours here) |
| 3 | Library · `mlt-topics` | mist `#F6F7FB` band · eyebrow "Browse the directory" · H2 "All Lunch & Learn Topics" with "(232)" in wine · **the family catalogue** (Option B, the pick of Tweaks 1, 2026-12-15): one white search input (1.5px `#E4DADF` line, wine magnifier and focus ring, soft shadow), "Showing n–m of N talks" under it on the right in small navy · white area pills (1px `#E7DEE2`, the area dot, the count in a pale rose badge; on = wine fill; hover pale rose) in **one row that scrolls sideways**, wine arrow discs at both ends and a fade where more lie beyond (Option A, user 2026-12-16) · fixed-size talk cards (4 / 3 / 2 / 1 columns) whose banners use the site palette, not the area colours: icon wine / navy / gold in turn on pale rose `#FBEFF3` or pale navy `#EDF1F8` in turn, label wine or navy · a pager (**Pager B**, the user's pick 2026-12-16): wine-ringed white arrow discs (44 px) either side of borderless navy numbers, the current page a wine disc, "…" for gaps; never "Page n of N"; one fixed width on every page: always 7 number slots of 40 px (26 px under 480 px of page): first, last, the current page and its neighbours, gaps as slots (user 2026-12-16) · a plain list of every talk behind it (`ol.mlt-src`, hidden by the script) · phone: pills scroll sideways, 1 column |
| 4 | Help · `mlt-help` | white · centred eyebrow with rules both sides, H2 "Let's find the right fit for your team" · 3 cards (icon tile blue / wine / green, H3, one line) · centred wine button with ↗ · phone: 1 column |
| 5 | Facts · `mlt-facts` | navy `#0B1F4D` strip: 7 facts (icon, label, value) beside "How a lunch talk works" (user 2026-12-16, "Follow Columbia's implementation"; was the 17 areas as glass rows): 4 numbered glass steps in 1 column (gold `--gold` number disc, white Plus Jakarta 16 px title, `#DCE6F5` 14 px line: pick a topic · tell us about your team · we tailor the talk · your team meets, 60 to 90 minutes, onsite, virtual or blended, anywhere in Qatar) · under 960 px of page the steps in 2 columns, under 560 in 1; the facts in 1 column on phones |
| — | Get in Touch · `mlt-enquire` | mist band · eyebrow "Plan your lunch talk", H2 "Get in Touch", 3 badges (amber bolt, green shield, blue sliders) · the form left (navy **Send Enquiry** button) · the side card right, as tall as the form (Option B of the redesign, picked 2026-12-15): a **wine head** (white chat tile, H3 "We're Here to Help", the text, a translucent pill "We reply within 1 business day") · the contact details as three white tiles (pale wine icon tile, small caps "Call us / Email us / Visit our website", the link) · "What happens next" as three numbered wine circles on a dashed line across, each label **on one line** ("Tell us your goals · We suggest topics · Book your session"; user 2026-12-16 "1 line only": nowrap, 14 px stepping down to 12 px with the page above 960 px, 16 px gaps) · the trust line (1,000+ satisfied clients · 230+ lunch talks, wine award icon, no stars) · the motto "Empowering Potential. Elevating Performance." on a pale rose strip at the foot · phone: stacked, the steps one under the other |
| — | Footer | Avada: the in-page global KTI footer (`shared/rules/footer.md`; the mock-up's slim link bar is the same idea), as the Qatar leadership page; the home page's footer details (`DOMAIN.md`, 2026-12-15) |

## Selectors (for `kti.report` filters)
Library (Tweaks 1, 2026-12-15) `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}` (one size and place across areas). Area strip `.mlt-cat` (sets the library's area; the facts rows `.mlt-gtile` were removed 2026-12-16).
