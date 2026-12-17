# Belgium design system (belgium.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-17, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Belgium Mother Pages Lunch/Template 1.png, Template 2.png`; slices in
`templates/sections/`): the checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the same
design as Portugal, Mauritius, Czech Republic, Greece and Columbia in a Belgian dress. No leadership page is read
(`kti_mother` is not used).

**The user's rules for this page** (job command, 2026-12-17), which decide the parts the mock-ups draw differently:
1. **Category icons:** Qatar's 17 (labels, number and Style D glyphs: `countries/Qatar/motherpages-lunch/DESIGN.md` →
   Areas) in **a section of their own**, **beautified** (Columbia's polished squircle tiles).
2. **The library ("All Lunch & Learn Topics"):** Columbia's (Qatar's family catalogue: search, area pills, fixed talk
   cards, Pager B; `countries/Columbia/motherpages-lunch/DESIGN.md` → Changed in review).
3. **The facts strip** under "Explore Customised Corporate Training" → **Columbia's At a Glance** section.
4. **Get in Touch:** the form looks like Columbia's; the **side card** from one of Qatar, Columbia, Greece or Portugal
   (our pick: **Qatar's**, below).
5. **Card grids with an image banner → an SVG icon banner** (Style D). The mock-ups' cards already draw icons; the
   library's talk cards carry Style D icon banners (as Columbia's), and no card carries a photo.

## Feel (the mock-ups)
Clean, bright "topic directory": a **near-white page** (`#F9FBFB`) with **pale sky bands** (`#E2F1FB` / `#E9F4FC`: the
area strip, alternate library cards, the facts strip, the help panel) and a warm off-white (`#F8F5F0`) at the top of
template 2; white cards with soft shadows and ~14px corners; **deep navy** headings (`#041E40`) and **navy** buttons,
promo tile and submit (`#0D375D`); a **gold pill** with navy text (`#D1952B`), a **gold** tagline (`#B87C1D`), gold count
pills (`#F4C565`) and a gold swoosh along the promo tile's foot; bright icons in many colours (blue, sky, gold, teal,
green, coral, indigo). Belgian touches: the **Grand-Place guild houses and town hall spire through the hero window**
(the photo) and the gold curve along the hero photo's left edge. No drawn landmarks (U22).

## Fonts
- Headings (H1, H2, card titles, help-card H3, facts figures, "Get in Touch", "We're Here to Help"): a **heavy geometric
  sans** (round bowls, tight spacing): **Plus Jakarta Sans 800** (loaded by the site, 2026-12-17).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (loaded by the site).
- The leadership draft 14676 uses Poppins 700 H2s with Plus Jakarta Sans and Inter (Columbia's finish): the lunch page
  keeps Plus Jakarta Sans 800 for its H2s, as drawn.

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups (`#F9FBFB` 62 %, `#E2F1FB` 17 %, `#0E315A` 4.2 %, `#07193D`
1.7 %, `#D59929` 0.5 %, `#258BD7` 0.4 %) and on crops of the pill, H1, tagline, buttons, strip icons, count pills, promo
tile, facts icons, help panel and submit (2026-12-17). The same keys as Columbia / Greece (so the signed-off lunch
builder takes them); the last five are the roles layout A's stylesheet reads.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#041E40", "navy": "#0D375D", "navy2": "#14406B", "gold": "#D1952B", "gold2": "#8A5A0E", "tag": "#B87C1D", "goldpill": "#F4C565", "sky": "#258BD7", "cream": "#F9FBFB", "band": "#E2F1FB", "band2": "#E9F4FC", "warm": "#F8F5F0", "line": "#D7E3EE", "ink": "#041E40", "muted": "#46566E", "white": "#FFFFFF", "bg": "#F9FBFB", "aqua": "#E9F4FC", "blue": "#1F6FB2", "orange": "#B87C1D"}` | the page wrapper's colour variables. Roles: `bg` page = near-white, `aqua` hover wash = pale sky, `sky` the light accent on navy (eyebrows, step numbers, icons on navy) — here **gold `#D1952B`** at build (the mock-ups' accent on navy is the gold swoosh and star), `blue` focus rings and small links = `#1F6FB2`, `orange` the tagline = the tagline gold |
| `AREAS` | `[["leadership", "Leadership", "compass", "#104C89"], ["communication", "Communication", "chat", "#2895F4"], ["feedback", "Feedback", "dialogue", "#E59908"], ["networking", "Networking", "network", "#12ADAC"], ["productivity", "Productivity", "hourglass", "#42AF4C"], ["learning", "Learning", "book", "#1358AD"], ["mindset", "Mindset", "mindset", "#EA7165"], ["wellbeing", "Well-being", "heart", "#71C367"], ["hr", "HR & Workplace", "people", "#208AC6"], ["project", "Project Management", "kanban", "#1F7EDE"], ["sales", "Sales", "chart", "#DD9512"], ["compliance", "Compliance", "shield-check", "#5AB959"], ["creativity", "Creativity", "bulb", "#F07365"], ["technology", "Technology", "monitor", "#29A4DB"], ["ai", "AI & Digital", "robot", "#5872E8"], ["customer", "Customer Service", "headset", "#08AFAB"], ["finance", "Finance", "coins", "#DEA211"]]` | the **17 areas** (user rule 1: Qatar's labels, order, number and glyphs), each with the colour of its tile in the Belgian mock-up strip (sampled); icon fills and pill dots only, never text |
| `PILL` | text forms of the area colours, made at Stage 2 (each ≥ 4.5:1 with white or on its tint) | chips / number chips |
| `FONTS` | `{"head": "Plus Jakarta Sans, Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `SHADOW` | `"0 6px 22px rgba(4,30,64,.08)"` | cards (the build keeps the signed-off layout's own shadow tokens) |
| `RADIUS` | `"14px"` | cards |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-17: deep `#041E40` on the page 16.0:1; navy `#0D375D` on the
page 11.7:1, on the sky band 10.6:1, on the warm off-white 11.2:1; white on navy 12.2:1; deep navy on the gold pill
`#D1952B` 6.4:1 (the pill's text is navy, as drawn); deep on the gold count pill `#F4C565` 10.3:1; muted `#46566E` on the
page 7.2:1, on the sky band 6.5:1. The tagline gold `#B87C1D` is 3.4:1 on the page: **large bold text only** (the
tagline ≥ 24px bold); small gold text is `gold2` `#8A5A0E` (5.7:1 on the page, 5.1:1 on the sky band). The pill gold
`#D1952B` on navy is 4.7:1 (text allowed there). Area colours are icon fills only.

**Against the leadership draft 14676** (`motherpages-leadership/DESIGN.md`: navy `#192A4A` / `#071439`, amber `#F5AD3A`,
pale blue `#E2EEFB`, pastel tints): the two pages share the family's navy-and-amber; the lunch page differs by its
**near-white and pale-sky bands**, the **gold** (`#D1952B`, deeper than the leadership amber) pill and count pills, the
many-coloured icon set, and Plus Jakarta Sans H2s. Section map question 6.

## One row per section (the mock-ups' order with the user's rules)
| Section | Look |
|---|---|
| Hero | the near-white page: left the gold pill "Lunch & Learn Topic Directory" (navy text), H1 in deep navy heavy sans, "in Belgium" on its own line, the gold tagline "Short. Relevant. Impactful.", a 2–3 line intro, buttons **Explore All Topics** (navy, filled) and **Request a Proposal** (outlined navy); **no search** (the library has one: product rule 3c, as drawn); right the photo IMG-01 to the right edge, a soft gold curve along its left edge (the mock-up's), fading into the page (U27) |
| Category icons · `mlt-areas` | **a section of its own** (rule 1): a page-width pale sky band (`#E9F4FC`) under the hero, a 3px navy-and-gold rule on top, a line under it; Qatar's **17 tiles** in centred rows of 9 (9 · 6 · 4 · 3 with the width), each a 64px **squircle** with a soft gradient of its area colour, a thin ring and a coloured glow, the Style D icon, a navy 600 label centred under it, no count; chosen = solid area colour with a white icon (Columbia's polished tiles); each sets the library's area |
| Library · `mlt-topics` | **Columbia's** (rule 2) on the page colour: eyebrow, H2 "All Lunch & Learn Topics **(232)**" (the count in gold `#8A5A0E`), the gold short rule, one line; one white search field (navy magnifier, blue focus ring) with "Showing n–m of N topics" under it; the area pills (All + 17, dot in the area colour, count in a pale sky badge, the chosen pill navy) in one row that scrolls sideways with arrows; fixed 216px talk cards (4 / 3 / 2 / 1 columns; 12 a page, 6 under 700px) with **Style D icon banners** (navy / sky / gold icons on pale sky `#E2F1FB` or warm `#F8F5F0`), the name clamped to 2 lines, "View talk →"; **Pager B** (7 fixed slots, the current page a navy disc) |
| Help cards · `mlt-help` | the warm off-white `#F8F5F0` (template 2's top): 3 white cards (16px corners, soft shadow), each a large icon on top (blue magnifier, calendar with a coral gear, green people with gold sparks: the mock-up's), a bold centred H3, 2 lines; the centred navy button **Explore Customised Corporate Training →** |
| At a Glance · `mlt-facts` | **Columbia's** (rule 3): a deep navy band with BG-02 (a Belgian landmark) fading in from the right: gold pill "At a Glance", white heavy H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery.", gold rule, the profile grid (6 facts, full-colour icons on tint squares: the mock-up strip's blue book, coral clock, teal laptop, gold cap, green building, teal people) and **"How a lunch talk works"** as four numbered glass steps |
| Get in Touch · `mlt-enquire` | the pale sky band: left **Columbia's form card** (white, "Get in Touch" heavy navy with the gold rule, form 14696, full-width navy **Send Enquiry** button, privacy line without a link: the site has no privacy page); right **Qatar's side card** (rule 4, below) in Belgium's navy and gold, as tall as the form |
| Footer | the site's own footer (`.kbe-foot`, the global KTI footer), as the leadership page |

### The side card: Qatar's (rule 4)
Picked from the four (2026-12-17): **Qatar's** (its Option B) matches what the Belgian mock-up's panel holds (heading,
line, phone / email / website rows, the motto at the foot), where Columbia's is a photo over a navy foot, Greece's a light card
with a flag-blue edge and a meander, and Portugal's the Mauritius navy card with talk chips ("card A"). In Belgium's colours: a **navy head** (white chat tile, H3 "We're Here to
Help", the mock-up's line, a translucent pill "We reply in less than 1 working day": the home page's words) · the contact
details as three white tiles (pale sky icon tile, small caps "Call us / Email us / Visit our website": +65 6714 6663,
contact@knowlesti.sg, belgium.knowlesti.com) · "What happens next" as three numbered gold circles on a dashed line, each
label on one line · **no trust line** (Qatar's "1,000+ satisfied clients" is Qatar's; Belgium publishes no such figure) ·
the motto "Empowering Potential. Elevating Performance." on a pale gold strip at the foot (the mock-up's).

## Section backgrounds (U37, U38: edge to edge, square)
Hero page colour · category icons pale sky · library page colour · help warm off-white · At a Glance navy (photo) · Get in
Touch pale sky. Cards inside keep 14–16px corners.

## Areas (the page shows all 17; `talk-catalogue.md`)
Qatar's 17 (rule 1), one per catalogue area, Columbia's checked rows: Leadership 16 · Communication 17 · Feedback 8 ·
Networking 21 · Productivity 18 · Learning 25 · Mindset 19 · Well-being 19 · HR & Workplace 24 · Project Management 18 ·
Sales 11 · Compliance 9 · Creativity 8 · Technology 4 · AI & Digital 6 · Customer Service 6 · Finance 3. 232 in all.

## As built (Stage 2, 2026-12-17, draft 14697)
- **Columbia's signed-off page converted** (`from-columbia.py`: live 595 as saved, sha a000f424067e5b82): Columbia's
  stylesheet and script with a colour map to the palette above (Columbia green → blue `#1F6FB2`, amber → gold `#D1952B`,
  sand bands → pale sky, tints recomputed) and **Belgium's layer** at the end of the style block (`/* ===== Belgium`).
- **Hero:** Columbia's (photo to the right edge, fading left and at the foot); the gold pill with deep navy text; a thin
  gold curve (`svg.mlt-hcurve`) on the photo's faded left edge, right of the intro (hidden on phones).
- **Category icons:** `section#mlt-areas` of its own, pale sky gradient, a 3px navy-and-gold rule on top; Qatar's 17
  glyphs (kti_cardart) in the AREAS colours as Columbia's squircle tiles; each sets the library's area.
- **Library:** Columbia's (Qatar's family catalogue) on the page colour; banners blue / navy / gold on pale sky `#E2F1FB`
  or warm `#F8F5F0`; the H2 count in `#8A5A0E`. Report filters: `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.
- **Help cards:** warm `#F8F5F0` band, three white cards (`ul.mlt-h3c`: a 84px Style D icon in a tint disc on top,
  blue magnifier · coral calendar · green people, gold sparks; centred H3, two lines, a navy "go" line; all three open
  Get in Touch), the centred navy button to the Customized page under them.
- **At a Glance:** Columbia's (navy band, BG-02 the Gravensteen, six facts, four glass steps), recoloured.
- **Get in Touch:** Columbia's form card (form 14696) + Qatar's side card (`aside.mlt-sd`: navy head with the gold-edged
  reply pill, three contact tiles, gold numbered steps, the motto on a pale gold strip; the body's gaps shared evenly).

