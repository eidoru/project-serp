# Thailand design system (thailand.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-17, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Thailand Mother Pages Lunch/Template 1.png, Template 2.png`; slices in
`templates/sections/`): the checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the same
design as Belgium, Columbia, Greece, Czech Republic, Mauritius and Portugal in a Thai dress. No leadership page is read
(`kti_mother` is not used).

**The user's rules for this page** (job command, 2026-12-17; the same five as Belgium's), which decide the parts the
mock-ups draw differently:
1. **Category icons:** Qatar's 17 (labels, number and Style D glyphs: `countries/Qatar/motherpages-lunch/DESIGN.md` →
   Areas) in **a section of their own**, **beautified** (Columbia's polished squircle tiles).
2. **The library ("All Lunch & Learn Topics"):** Columbia's (Qatar's family catalogue: search, area pills, fixed talk
   cards, Pager B; `countries/Columbia/motherpages-lunch/DESIGN.md` → Changed in review).
3. **The facts strip** under "Explore Customised Corporate Training" → **Columbia's At a Glance** section.
4. **Get in Touch:** the form looks like Columbia's; the **side card** from one of Qatar, Columbia, Greece or Portugal
   (our pick: **Columbia's**, below).
5. **Card grids with an image banner → an SVG icon banner** (Style D). The mock-ups' cards already draw icons; the
   library's talk cards carry Style D icon banners (as Columbia's), and no card carries a photo.

## Feel (the mock-ups)
A calm, bright "topic directory" in **deep teal-navy and gold**: an off-white page (`#F9F9F7`) with **pale aqua bands**
(`#E4F0F0`: the area strip, the Get in Touch band), white cards with soft shadows and ~14px corners, **deep teal-navy**
buttons, H1, promo tile, submit and side-card foot (`#093B4F`), darker navy H2s (`#082438`); a **pale mint pill** with
dark text (`#DFF0E8`), an **amber** tagline (`#B86808`), pale gold count pills (`#F7E1A9`), a **gold** star, short rule
and button border (`#D09828` / `#E0B040`); bright icons in many colours (green, blue, coral, violet, orange, teal,
gold). Template 2 opens on a **deep teal band** (`#084858` → `#003848`) with thin **gold arcs** in its corners, the help
cards white on it, the button teal with a gold border. Thai touches: the **Bangkok towers through the hero window** and
the **Bangkok skyline with Wat Arun over the Chao Phraya** at the top of the side card (photos); a dotted gold curve along
the hero photo's left edge. No drawn landmarks (U22).

## Fonts
- Headings (H1, H2, card titles, help-card H3, facts figures, "Get in Touch", "We're Here to Help"): a **heavy geometric
  sans** (round bowls, tight spacing), as Belgium's: **Plus Jakarta Sans 800** (loaded from Google Fonts by the page
  if the site lacks it: checked at Stage 2).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (the site's Astra font).
- The leadership draft 19397 uses **Source Serif 4** headings: the lunch page keeps the mock-ups' heavy sans, so the two
  read differently.

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups (`#F9F9F7` 62 %, `#093B4F` 10.5 %, `#E4F0F0` 7.3 %, `#082438`
0.9 %) and on crops of the pill, H1, tagline, buttons, strip icons, count pills, promo tile, star, help band, gold button
border, help and facts icons, Get in Touch rule, submit, side-card head and chart (2026-12-17). The same keys as Belgium /
Columbia (so the signed-off lunch builder takes them), plus `mint` (the pill) and `teal`/`teal2` (the help band).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#082438", "navy": "#093B4F", "navy2": "#0B4A5E", "gold": "#D09828", "gold2": "#8A5A0E", "tag": "#B86808", "goldpill": "#F7E1A9", "sky": "#E0B040", "mint": "#DFF0E8", "teal": "#084858", "teal2": "#003848", "cream": "#F9F9F7", "band": "#E4F0F0", "band2": "#EAF4F2", "warm": "#FBEDDF", "line": "#D2DAE0", "ink": "#082438", "muted": "#4B5563", "white": "#FFFFFF", "bg": "#F9F9F7", "aqua": "#EAF4F2", "blue": "#3558B0", "orange": "#A35C06"}` | the page wrapper's colour variables. Roles: `bg` page = off-white, `aqua` hover wash = pale aqua, `sky` the light accent on navy (eyebrows, step numbers, icons on navy) = **gold `#E0B040`**, `blue` focus rings and small links = the mock-up's "View all" blue, `orange` small amber text = `#A35C06` (the tagline amber `#B86808` is large bold text only) |
| `AREAS` | `[["leadership", "Leadership", "compass", "#0C9C54"], ["communication", "Communication", "chat", "#3C8AE4"], ["feedback", "Feedback", "dialogue", "#F66C66"], ["networking", "Networking", "network", "#662AB4"], ["productivity", "Productivity", "hourglass", "#EA661E"], ["learning", "Learning", "book", "#1890C0"], ["mindset", "Mindset", "mindset", "#723CBA"], ["wellbeing", "Well-being", "heart", "#F6726C"], ["hr", "HR & Workplace", "people", "#0C8A72"], ["project", "Project Management", "kanban", "#3C72DE"], ["sales", "Sales", "chart", "#128A72"], ["compliance", "Compliance", "shield-check", "#CC7806"], ["creativity", "Creativity", "bulb", "#F6AE1E"], ["technology", "Technology", "monitor", "#2460D2"], ["ai", "AI & Digital", "robot", "#6C30B4"], ["customer", "Customer Service", "headset", "#F66666"], ["finance", "Finance", "coins", "#12A854"]]` | the **17 areas** (user rule 1: Qatar's labels, order, number and glyphs), each with the colour of its icon in the Thai mock-up strip (sampled); icon fills and pill dots only, never text |
| `PILL` | text forms of the area colours, made at Stage 2 (each ≥ 4.5:1 with white or on its tint) | chips / number chips |
| `FONTS` | `{"head": "Plus Jakarta Sans, Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `SHADOW` | `"0 6px 22px rgba(8,36,56,.08)"` | cards (the build keeps the signed-off layout's own shadow tokens) |
| `RADIUS` | `"14px"` | cards |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-17: deep `#082438` on the page 15.1:1, on white 15.9:1, on
the mint pill 13.5:1, on the gold count pill 12.3:1; navy `#093B4F` on the page 11.4:1, on the aqua band 10.3:1; white on
navy 12.0:1, on the help teal `#084858` 10.1:1; muted `#4B5563` on the page 7.2:1, on the aqua band 6.5:1; blue
`#3558B0` on white 6.6:1. The tagline amber `#B86808` is 4.0:1 on the page: **large bold text only** (the tagline ≥ 24px
bold); small amber text is `#A35C06` (4.9:1) and small gold text `gold2` `#8A5A0E` (5.6:1 on the page, 5.1:1 on the
aqua band). Gold on navy: `#D09828` 4.7:1, `#E0B040` 6.0:1 (text allowed there). Area colours are icon fills only.

**Against the leadership draft 19397** (`motherpages-leadership/DESIGN.md`: deep teal `#044448`, gold `#B47C0D` solid
buttons, pale teal `#E1ECEA` and cream `#FAF2E4` cards, Source Serif 4 headings): both pages are teal and gold (the
mock-ups'), the lunch page a **bluer teal-navy** (`#093B4F`, white-text buttons in navy, not gold), **off-white and pale
aqua** bands, a **mint** pill, the many-coloured icon set and **heavy sans** headings. Section map question 6.

## One row per section (the mock-ups' order with the user's rules)
| Section | Look |
|---|---|
| Hero | the off-white page: left the mint pill "Lunch & Learn Topic Directory" (dark text), H1 in teal-navy heavy sans, "in Thailand" on its own line, the amber tagline "Short. Relevant. Impactful.", a 2–3 line intro, buttons **Explore All Topics** (navy, filled) and **Request a Proposal** (outlined navy); **no search** (the library has one: product rule 3c, as drawn); right the photo IMG-01 to the right edge, a dotted gold curve along its left edge (the mock-up's), fading into the page (U27) |
| Category icons · `mlt-areas` | **a section of its own** (rule 1): a page-width pale aqua band (`#E4F0F0`) under the hero, a 3px navy-and-gold rule on top, a line under it; Qatar's **17 tiles** in centred rows of 9 (9 · 6 · 4 · 3 with the width), each a 64px **squircle** with a soft gradient of its area colour, a thin ring and a coloured glow, the Style D icon, a navy 600 label centred under it, no count; chosen = solid area colour with a white icon (Columbia's polished tiles); each sets the library's area |
| Library · `mlt-topics` | **Columbia's** (rule 2) on the page colour: eyebrow, H2 "All Lunch & Learn Topics **(232)**" (the count in gold `#8A5A0E`), the gold short rule, one line; one white search field (navy magnifier, blue focus ring) with "Showing n–m of N topics" under it; the area pills (All + 17, dot in the area colour, count in a pale aqua badge, the chosen pill navy) in one row that scrolls sideways with arrows; fixed 216px talk cards (4 / 3 / 2 / 1 columns; 12 a page, 6 under 700px) with **Style D icon banners** (navy / teal / gold icons on pale aqua `#E4F0F0` or mint `#DFF0E8`), the name clamped to 2 lines, "View talk →"; **Pager B** (7 fixed slots, the current page a navy disc) |
| Help cards · `mlt-help` | the mock-up's **deep teal band** (`#084858` → `#003848`, thin gold arcs in two corners): 3 white cards (16px corners, soft shadow), each a large icon on top (coral target with an arrow, violet gear with a gold pencil, green calendar with a gold tick: the mock-up's), a bold centred H3, 2 lines; the centred navy button with a gold border **Explore Customised Corporate Training ›** |
| At a Glance · `mlt-facts` | **Columbia's** (rule 3): a deep navy band (`#082438`) with BG-02 (a Bangkok landmark) fading in from the right: mint pill "At a Glance", white heavy H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery.", gold rule, the profile grid (6 facts, full-colour icons in solid circles as the mock-up strip: green stack, gold clock, blue laptop, violet people, teal building, gold chat) and **"How a lunch talk works"** as four numbered glass steps |
| Get in Touch · `mlt-enquire` | the pale aqua band: left **Columbia's form card** (white, "Get in Touch" heavy navy with the gold rule, form 19405, full-width navy **Send Enquiry** button, privacy line without a link: the site has no privacy page); right **Columbia's side card** (rule 4, below), as tall as the form |
| Footer | the **in-page global footer** (the site's Astra footer is only a copyright line: `DOMAIN.md` → Notes; the site footer hidden on this page), as the leadership draft 19397 |

### The side card: Columbia's (rule 4)
Picked from the four (2026-12-17): **Columbia's** (its Tweaks 2 option C, as signed off) is what the Thai mock-up's panel
draws: a **photo on top** (the Bangkok skyline with Wat Arun over the Chao Phraya) over a dark foot with the heading, a
line and the contact rows, where Qatar's is a navy head with contact tiles and steps (Belgium's pick), Greece's a light card
with a flag-blue edge and a meander, and Portugal's the Mauritius navy card with talk chips. In Thailand's colours: the
photo IMG-03 takes the rest of the form's height, over a **teal-navy foot** (`#093B4F`) with a thin gold rule: H3 "We're
Here to Help", the mock-up's line "Tell us what your team needs and we'll help you select the right Lunch & Learn
topic.", the contact rows as round icons (green phone, coral mail, blue globe: the mock-up's): **+65 6714 6663** (the
hub's booking line), contact@knowlesti.sg, thailand.knowlesti.com; the motto "Empowering Potential. Elevating
Performance." in small gold-on-navy at its foot. The mock-up's **growth chart** and the KTI mark are left out (Columbia's
card has neither; the photo carries the panel), the three badges too (question 5).

## Section backgrounds (U37, U38: edge to edge, square)
Hero page colour · category icons pale aqua · library page colour · help deep teal · At a Glance deep navy (photo) · Get
in Touch pale aqua. Cards inside keep 14–16px corners.

## Areas (the page shows all 17; `talk-catalogue.md`)
Qatar's 17 (rule 1), one per catalogue area, Columbia's checked rows: Leadership 16 · Communication 17 · Feedback 8 ·
Networking 21 · Productivity 18 · Learning 25 · Mindset 19 · Well-being 19 · HR & Workplace 24 · Project Management 18 ·
Sales 11 · Compliance 9 · Creativity 8 · Technology 4 · AI & Digital 6 · Customer Service 6 · Finance 3. 232 in all.
