# Malaysia design system (malaysia.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-17, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Malaysia Mother Pages Lunch/Template 1.png, Template 2.png`; slices in
`templates/sections/`): the checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the same
design as Portugal, Mauritius, Czech Republic, Greece, Columbia, Austria and Belgium in a Malaysian dress. No leadership
page is read (`kti_mother` is not used).

**The user's rules for this page** (job command, 2026-12-17, the same five as Belgium and Austria), which decide the parts
the mock-ups draw differently:
1. **Category icons:** Qatar's 17 (labels, number and Style D glyphs: `countries/Qatar/motherpages-lunch/DESIGN.md` →
   Areas) in **a section of their own**, **beautified** (Columbia's polished squircle tiles).
2. **The library ("All Lunch & Learn Topics"):** Columbia's (Qatar's family catalogue: search, area pills, fixed talk
   cards, Pager B; `countries/Columbia/motherpages-lunch/DESIGN.md` → Changed in review).
3. **The facts strip** under "Explore Customised Corporate Training" → **Columbia's At a Glance** section.
4. **Get in Touch:** the form looks like Columbia's; the **side card** from one of Qatar, Columbia, Greece or Portugal
   (our pick: **Columbia's photo card**, below; Belgium and Austria took Qatar's).
5. **Card grids with an image banner → an SVG icon banner** (Style D). The mock-ups' cards already draw icons; the
   library's talk cards carry Style D icon banners (as Columbia's), and no card in a grid carries a photo.

## Feel (the mock-ups)
Warm, bright "topic directory" with a Malaysian accent: a **warm off-white page** (`#FBFAF8`) with **sand** (`#F8EDDF`)
and **pale sky / pale mint** tints (card rows, icon tiles, count pills), white cards with soft shadows and ~12px corners;
**deep green-black serif headings** (`#0A2B25`), **navy** buttons, filter and submit (`#10324E`), a **pale mint pill**
with deep green text (`#C0E4D2`), a **gold** tagline (`#C07E24`) and gold rules (`#E2AE4A`), **deep green** panels (the
promo tile, the "We're Here to Help" head: `#07443B`), and bright icons in a five-colour rotation (blue, teal, coral,
amber, purple). Malaysian touches: the **Petronas Towers through the hero window** (the photo), a fine **gold arabesque
lattice** in the corners (hero top left, template 2 right, the side card head: a light SVG pattern, U22 allows motifs,
not drawn landmarks).

## Fonts
- Headings (H1, H2, the tagline, help-card H3s, "Get in Touch", "We're Here to Help", the promo line): a **heavy
  low-contrast serif** (two-storey g, bracketed serifs). The face is measured by U31 at Stage 2 (ink width/height of the
  H1 line "100+ Lunch & Learn" and the H2 "All Lunch & Learn Topics (100+)" against Google serif cuts); candidates:
  Newsreader 800 (the Malaysia leadership page's), Source Serif 4 800, Merriweather 900.
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (the site loads Inter, 2026-12-17).

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups (`#FBFAF8` 70.7 %, `#F8EDDF` 3.7 %, `#10354E` 2.5 %, `#07443B`
2.0 %, `#E5F0F8` 1.6 %, `#C4E7DA` 0.6 %) and on crops of the pill, H1, tagline, buttons, the 17 strip icons, count pills,
card tints, promo tile, help icons, facts icons, the side card head and its rule, contact icons and submit
(`kti_images.read_png`, 2026-12-17). Columbia's role keys, as Austria (so the signed-off lunch builder takes them).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#07443B", "navy": "#10324E", "navy2": "#1A4466", "green": "#0E6B55", "green2": "#13866B", "hill": "#E2AE4A", "amber": "#E2AE4A", "amber2": "#8C5A12", "tag": "#C07E24", "cream": "#FBFAF8", "band": "#F8F1E6", "band2": "#EEF6F1", "mint": "#D5EFE3", "line": "#E3DED4", "ink": "#0A2B25", "muted": "#4B5A57", "white": "#FFFFFF", "bg": "#FBFAF8", "aqua": "#EEF6F1", "sky": "#E2AE4A", "blue": "#0E6B55", "orange": "#C07E24"}` | Columbia's roles in Malaysia's colours: `deep` the dark green bands (At a Glance, the side card foot, the promo line) · `navy` buttons, the chosen pill, Pager B's disc, submit · `green` focus rings, the search icon, small links, banner icons (the mint pill's deep green, lifted to 6.5:1 on white) · `hill` the gold curve / rules · `mint` banner and badge tint (the mock-up's count pills) · `band` the sand bands · `band2` the pale mint bands · `ink` headings · `tag` the tagline only · `sky` the accent on deep green = gold |
| `AREAS` | `[["leadership", "Leadership", "compass", "#2A7EDE"], ["communication", "Communication", "chat", "#22A88F"], ["feedback", "Feedback", "dialogue", "#F2806A"], ["networking", "Networking", "network", "#E8A033"], ["productivity", "Productivity", "hourglass", "#9F5CC9"], ["learning", "Learning", "book", "#2A7EDE"], ["mindset", "Mindset", "mindset", "#22A88F"], ["wellbeing", "Well-being", "heart", "#F2806A"], ["hr", "HR & Workplace", "people", "#9F5CC9"], ["project", "Project Management", "kanban", "#2A7EDE"], ["sales", "Sales", "chart", "#22A88F"], ["compliance", "Compliance", "shield-check", "#F2806A"], ["creativity", "Creativity", "bulb", "#E8A033"], ["technology", "Technology", "monitor", "#9F5CC9"], ["ai", "AI & Digital", "robot", "#2A7EDE"], ["customer", "Customer Service", "headset", "#22A88F"], ["finance", "Finance", "coins", "#E8A033"]]` | the **17 areas** (user rule 1: Qatar's labels, order, number and glyphs), each with the colour of its tile in the Malaysian mock-up strip (sampled: blue `#2A7EDE`, teal `#2AAE96`, coral `#F6846C`, amber `#EAA236`, purple `#A260CC`, evened to five); icon fills and pill dots only, never text |
| `PILL` | text forms of the area colours, made at Stage 2 (each ≥ 4.5:1 with white or on its tint) | chips / number chips |
| `FONTS` | `{"head": "Newsreader, Georgia, serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks: **Newsreader 800** (settled at Stage 2 with the approved defaults, question 11: the Malaysia leadership page's U31 face; this page's mock-ups not re-measured) |
| `SHADOW` | `"0 6px 22px rgba(10,43,37,.08)"` | cards (the build keeps the signed-off layout's own shadow tokens) |
| `RADIUS` | `"12px"` | cards |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-17: ink `#0A2B25` on the page 14.5:1, on the sand band
13.5:1, on the mint tint 12.5:1; navy `#10324E` on the page 12.7:1, on the mint band 12.0:1; white on navy 13.2:1; white on
deep green `#07443B` 11.1:1; gold `#E2AE4A` on deep green 5.5:1 (text allowed there); deep green on the mint pill
`#C0E4D2` 8.0:1; green `#0E6B55` on white 6.5:1, on the page 6.2:1; muted `#4B5A57` on the page 6.9:1, on sand 6.4:1, on
mint 6.6:1; ink on the gold rule colour 7.5:1. The tagline gold `#C07E24` is 3.2:1 on the page: **large bold text only**
(the tagline ≥ 24px bold, as drawn); small gold text is `amber2` `#8C5A12` (5.6:1 on the page, 5.2:1 on sand). Area
colours are icon fills only.

**Against the leadership draft 32867** (`motherpages-leadership/DESIGN.md`: deep green `#02382F` / `#002F2A`, gold
`#EEBF5A` buttons, mint `#F1F7F3` and cream bands, Newsreader serif, one-colour line icons): the two pages share the
Malaysian deep green, gold and a serif. The lunch page differs by its **navy** buttons and submit (leadership: gold), the
**warm off-white page** with a **light hero** (leadership: a deep green hero), the pale mint pill, the **many-coloured**
icon set, and the deep green only in the At a Glance band, the promo line and the side card. Section map question 6.

## One row per section (the mock-ups' order with the user's rules)
| Section | Look |
|---|---|
| Hero | the warm off-white page with a gold lattice in the top-left corner: left the pale mint pill "Lunch & Learn Topic Directory" (deep green text), H1 in the deep green-black heavy serif, "in Malaysia" on its own line, the gold tagline "Short. Relevant. Impactful.", a 2-line intro, buttons **Explore All Topics** (navy, filled) and **Request a Proposal** (outlined navy); **no search** (the library has one: product rule 3c, none drawn); right the photo IMG-01 to the right edge with a soft curved left edge, fading into the page (U27) |
| Category icons · `mlt-areas` | **a section of its own** (rule 1): a page-width white band under the hero, a 3px navy-and-gold rule on top, a line under it; Qatar's **17 tiles** in centred rows of 9 (9 · 6 · 4 · 3 with the width), each a 64px **squircle** with a soft gradient of its area colour, a thin ring and a coloured glow, the Style D icon, an ink 600 label centred under it, no count; chosen = solid area colour with a white icon (Columbia's polished tiles); each sets the library's area |
| Library · `mlt-topics` | **Columbia's** (rule 2) on the page colour: eyebrow, serif H2 "All Lunch & Learn Topics **(232)**" (the count in green `#0E6B55`), the gold short rule, one line; one white search field (green magnifier and focus ring) with "Showing n–m of N topics" under it; the area pills (All + 17, dot in the area colour, count in a mint badge, the chosen pill navy) in one row that scrolls sideways with arrows; fixed 216px talk cards (4 / 3 / 2 / 1 columns; 12 a page, 6 under 700px) with **Style D icon banners** (green / navy / amber icons on mint `#D5EFE3` or sand `#F8F1E6`), the name clamped to 2 lines, "View talk →"; **Pager B** (7 fixed slots, the current page a navy disc). The mock-up's promo tile ("100+ Topics. Countless Learning Possibilities.", deep green with a gold star) becomes the At a Glance head |
| Help cards · `mlt-help` | the sand band with a gold lattice at the right edge (template 2's top): 3 white cards (16px corners, soft shadow, a pale mint corner leaf as drawn), each a round icon tile left of a serif H3 (blue compass on pale sky, amber sliders on cream, coral / blue / teal people with gold sparks: the mock-up's), 2 lines under it; the centred navy button **Explore Customised Corporate Training →** |
| At a Glance · `mlt-facts` | **Columbia's** (rule 3): a deep green band with BG-02 (a Malaysian landmark) fading in from the right: gold pill "At a Glance", white serif H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery.", gold rule, the profile grid (6 facts, full-colour icons on tint squares: the mock-up strip's blue book, teal stopwatch, coral laptop, amber cap, purple target, teal building) and **"How a lunch talk works"** as four numbered glass steps |
| Get in Touch · `mlt-enquire` | the warm page with the gold lattice: left **Columbia's form card** (white, serif "Get in Touch" in ink with the gold rule, the mock-up's line, form 32883, full-width navy **Send Enquiry** button, privacy line without a link: the site has no published privacy page); right **Columbia's side card** (rule 4, below) in Malaysia's deep green and gold, as tall as the form |
| Footer | the site's own footer: on Malaysia only a copyright line (`DOMAIN.md` → Site footer); the build adds the in-page global KTI footer as the Malaysia leadership draft does (section map question 10) |

### The side card: Columbia's photo card (rule 4)
Picked from the four (2026-12-17): **Columbia's** (its Tweaks 2 option C, signed off) is the closest to what the Malaysian
mock-up's panel holds: a **photo of colleagues around a laptop** with the towers behind, the phone and email rows and a
heading over a dark panel. Qatar's (navy head, contact tiles, what happens next) went to Belgium and Austria; Greece's is a
light card with a flag-blue edge and a meander; Portugal's the Mauritius navy card with talk chips. In Malaysia's colours:
the photo **IMG-03** takes the top of the card and the rest of the form's height, over a **deep green foot** (`#07443B`,
the gold lattice in its top-right corner, as the mock-up's head) with the gold eyebrow "We're Here to Help", the serif
line "Talks that fit into your team's day", one line (the mock-up's "Share your needs with us and we'll recommend
suitable topics…", shortened), the phone **+65 6714 6663** and **contact@knowlesti.sg** (white rows with round teal and
coral icons, as drawn). The mock-up's bar chart, the Knowles wordmark and the third row "www.knowlesti.sg" are left out
(Columbia's card has none; the site is malaysia.knowlesti.com, question 5).

## Built (Stage 2, 2026-12-17)
Draft 32884 from `from-columbia.py` (Columbia live 595 converted). Report filters: `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`. The hero keeps the source page's soft left fade on the photo (no curved line); the gold ogee lattice is an inline SVG (`.mlt-lat--hero` top left, `.mlt-lat--card` on the side card's foot); the areas band is white under a navy-and-gold rule; the global KTI footer (`#mlt-footer`, its own HTML widget) with `#colophon` hidden on this page.

## Section backgrounds (U37, U38: edge to edge, square)
Hero page colour · category icons white · library page colour · help sand · At a Glance deep green (photo) · Get in Touch
page colour. Cards inside keep 12–16px corners.

## Areas (the page shows all 17; `talk-catalogue.md`)
Qatar's 17 (rule 1), one per catalogue area, Columbia's checked rows (as Belgium): Leadership 16 · Communication 17 ·
Feedback 8 · Networking 21 · Productivity 18 · Learning 25 · Mindset 19 · Well-being 19 · HR & Workplace 24 · Project
Management 18 · Sales 11 · Compliance 9 · Creativity 8 · Technology 4 · AI & Digital 6 · Customer Service 6 · Finance 3.
232 in all.
