# Seychelles design system (seychelles.knowlesti.com) · Lunch Mother Page

Written at Intake (2026-12-04). The current look only. **No mock-ups** for this product. The **structure** is the
leadership mother page's, and on this domain the user named the reference (2026-12-04): *"There's an existing Seychelles
motherpages-leadership page on the live web. Use it as a reference and guide"*
(https://seychelles.knowlesti.com/leadership-training-courses-in-seychelles/, page 10624; its 7 mock-ups in
`countries/Seychelles/motherpages-leadership/templates/` for anything the live page leaves unclear). That page was built
outside this project (classes `sl-` / `sc2-`, no `build-page.py`), so the build reads the **leadership starter**
(`products/motherpages-leadership/tools/starter-build.py`) through `shared/tools/kti_mother.py` (`ml-` → `mlt-`): the
same section family, in the same order as the Seychelles page (`section-map.md`). The **colours** are this page's own
theme (below); the **card layouts** are this page's own layer (`products/motherpages-lunch/tools/starter-build.py` →
`OWN`).

## Since Tweaks 5 (2026-12-16): the latest lunch spec on draft 15384
The draft leaves that structure (user: *"Restructure the sections to our latest spec for Lunch Talk Mother Pages"*): the
lunch checklist's parts (`rules/lunch-mother-checklist.md`) in the signed-off **layout A**, made by `from-czech.py` from
Czech Republic live 86 (the same 232 talks). Live 277 keeps the look below until "push to live"; after the push, the
sections *Look* and *Build values* describe nothing on the site and `build-page.py` is history (never re-paste it).
- **Parts:** hero (flat plum `#2D1B3D`, mango pill, H1 with "in Seychelles" and the tagline in mango, intro, no search (the
  library has it; removed 2026-12-16), **Browse All Talks** solid hibiscus · **Help Me Choose a Talk** outline → `#mlt-enquire`, 3 fact
  chips, photo 12317 on the right at `62% 40%`) · the **17 area tiles** in their own page-width white band
  `#mlt-areas` (Tweaks 6 follow-up: a 3px hibiscus-and-mango rule on top, light tiles; no longer inside the hero) · the library (light search card, area pills
  with counts in one sideways-scrolling row with arrow discs, four-column cards of one fixed size, Qatar's **Pager B** (hibiscus-ringed arrow
  discs, plum numbers, the current page a hibiscus disc, 7 fixed slots); no promo card since Tweaks 6) · 3 help cards (the outer two → `#mlt-enquire`; the middle → the Customized page) · facts band
  "At a Glance" over photo 12318 (**Columbia's**, Tweaks 6: H2 "230+ Topics. Countless Learning Possibilities." + a line,
  6 facts, "How a lunch talk works" in 4 numbered glass steps) · **Get in Touch**
  (Qatar's section, 2026-12-16: badges, form 15051 in its own Elementor shortcode widget, side card `.mlt-gt__side` with a
  flat plum head, tiles email · website · "Where we run talks", three hibiscus steps each with a muted line, the step titles on one line ("Book your talk"), the trust line, the motto on `#F8E9EF`; section `#FCF7F2`)
  · the site footer. No FAQ, no map.
- **Colours** (the Czech slot names kept in `.mlt-page`): `--deep #1F1230` · `--navy #2D1B3D` · `--navy2 #3D2652` ·
  `--orange`/`--red #B12F67` · `--orange2`/`--red2 #A12A5D` · `--gold`/`--sky #FFB547` · `--gold2 #A15C00` · `--blue`/`--czblue
  #4A4FC7` · `--teal #2E7D4F` · `--cream`/`--band #FCF7F2` · `--aqua`/`--band2 #F8E9EF` · `--line #EBD7E0` · `--ink #2D1B3D` ·
  `--muted #6B6070`. **Flat:** no colour gradients (Tweaks 1 rule kept), only the photo fades.
- **The 17 areas (Tweaks 6, user 2026-12-16: *"Follow Qatar's categories and adjust accordingly"*):** Qatar's labels and
  icons (`countries/Qatar/motherpages-lunch/DESIGN.md` → Areas), the talks assigned by name from the 17-area catalogue
  (`countries/Columbia/motherpages-lunch/talk-catalogue.md`, Qatar's grouping of the same 232 talks): Leadership 16 ·
  Communication 17 · Feedback 8 · Networking 21 · Productivity 18 · Learning 25 · Mindset 19 · Well-being 19 · HR & Workplace 24 ·
  Project Management 18 · Sales 11 · Compliance 9 · Creativity 8 · Technology 4 · AI & Digital 6 · Customer Service 6 · Finance 3.
  Tones in turn (no two neighbours alike in rows of 9): hibiscus `#B12F67` · indigo `#4A4FC7` · cinnamon `#8A4B2A` · granite
  `#5A6470` · amber `#965400` · ocean `#1D68A0` · orchid `#7A3E8E` · palm `#2A7348` (each ≥ 4.5:1 as text on the library tint).
  **Hero tiles** (`ul.mlt-ac17`): centred rows of 9 · 6 (≤ 1100px of page) · 4 (≤ 767) · 3 (≤ 480), no count; the tiles white
  cards (1px `#EBD7E0` line, soft shadow, a colour foot line, plum label) with a solid area-colour icon tile, the Style D
  glyph in white.
  The card labels and pills use the short label. Before (Tweaks 5): Czech Republic's 8 merged areas.
- **Type:** Plus Jakarta Sans 700/800 heads, Inter text.
- **Report filters:** `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.

## Theme: **A · Plum, hibiscus & mango, picked** (user, 2026-12-04: "Approve, theme A"; B and C kept for the record)
The other Seychelles mother pages: **leadership 10624 = navy `#0F2B4F` + teal `#0F8B8D` + coral `#E8553F` on aqua
tints** (`#CFEAEB`, `#E4F4F4`); the corporate hub is being rebuilt in the leadership page's look (parallel session,
2026-12-04), so it shares those colours. A theme must share none of those families (no navy, no teal/aqua, no coral).
Contrast checked (WCAG, 2026-12-04):
- **A:** white on primary 6.05 · accent on white 6.99 / on sand 6.56 · mango on plum 8.95 · body 11.16 · muted 5.58 on
  sand, 5.07 on tint · area accents on white: hibiscus 6.05, amber 5.19, palm 5.05, indigo 6.49, granite 6.01 (on sand:
  5.68, 4.87, 4.74, 6.10, 5.65).
- **B:** white on primary 5.24 · mango-gold on deep 8.75 · muted on tint 4.65 · ochre `#9A6A00` on sand **4.42** (text on
  white only, or darken to `#8C6100`).
- **C:** white on primary 5.97 · vanilla on deep 9.12 · muted on tint 4.89 · olive on sand 4.60.

Swatch line (A): ■ `#2D1B3D` plum · ■ `#B12F67` hibiscus · ■ `#FFB547` mango · ■ `#FCF7F2` warm sand ·
■ `#A15C00` amber · ■ `#2E7D4F` palm · ■ `#4A4FC7` indigo · ■ `#5A6470` granite.

| | **A · Plum, hibiscus & mango (default)** | B · Takamaka forest & lime-gold | C · Granite & cinnamon |
|---|---|---|---|
| Deep (hero, bands, panel) | `#2D1B3D` / `#1F1230` | `#17352B` / `#0F2720` | `#2A2420` / `#1C1714` |
| Primary (buttons; white text on it) | `#B12F67` (6.1:1) | `#2F7A4B` (5.2:1) | `#A6461F` (6.0:1) |
| Accent text (H2 second half) | `#A12A5D` (7.0:1 on white) | `#276B41` (6.4:1) | `#96401C` (6.9:1) |
| Highlight (on deep: H1 country, pill) | `#FFB547` (9.0:1 on `#2D1B3D`) | `#E9D25A` (8.8:1) | `#F2C14E` (9.1:1) |
| Backgrounds (page · tint · line) | `#FCF7F2` · `#F8E9EF` · `#EBD7E0` | `#F6F8F1` · `#E8F0E2` · `#D3E2CB` | `#FBF7F1` · `#F5EBDD` · `#E8DAC6` |
| Text (headings · body · muted) | `#2D1B3D` · `#3D3442` (11.2:1) · `#6B6070` (5.6:1) | `#17352B` · `#34423B` · `#5F6D66` | `#2A2420` · `#3F3833` · `#6E645C` |
| Area accents | hibiscus `#B12F67` · palm `#2E7D4F` · amber `#A15C00` · indigo `#4A4FC7` · granite `#5A6470` | palm `#2F7A4B` · ochre `#9A6A00` · plum `#7A3E8E` · ocean `#1F6FA8` · terracotta `#B4532A` | cinnamon `#A6461F` · olive `#5E7A1F` · plum `#7A3E8E` · indigo `#4A4FC7` · ocean `#1F6FA8` |
| Why | warm tropical-flower colours at lunchtime, far from the leadership page's navy, teal and coral; a clear second look on the same site | Vallée de Mai greens: calm and local, but green sits nearer the leadership teal | Seychelles granite and cinnamon: earthy; the cinnamon is in the coral's red-orange family, so the least distinct |

Not proposed: the Afghanistan lunch page's violet (the guide: only if the user picks it), Nigeria's midnight + tangerine
(that domain's own lunch theme).

## Look (palette A)
**The Seychelles leadership page's look in this palette** (user, 2026-12-04, Tweaks 1: *"match Seychelles's design but
with a different color palette … the overall vibe. But keep our current structure … we have elements where we use
gradients whereas leadership doesn't"*). In `build-page.py` → `flat()` + `LOOK`:
- **No colour gradients:** every gradient background is one flat colour; only the fades that blend a photo in stay
  (selectors with `__bg`, `__ph`, `::after`, masks). The build asserts it.
- **Icons:** line icons (stroke 2, round caps), as the leadership page's, in 14px-radius tiles tinted with the icon's
  colour (13 %), the icon in that colour; never gradient circles or the filled card art.
- **Hero:** light: warm sand `#FCF7F2`; the photo starts just after the copy (54%) and fades in over its first quarter
  only, so it sits close to the words (user, 2026-12-04: "closer to the contents"; never under the text, which
  `headingOverPhoto` flags). **Top spacing as the other mother pages** (Tweaks 4, user 2026-12-04): the eyebrow 50px from
  the hero top on desktops, 66px on tablets, 24px on phones (`LOOK` → Tweaks 4). Plum H1 with "in Seychelles" in hibiscus,
  hibiscus eyebrow and sub line, a floating white facts bar (thin line, soft shadow, dividers, 30px icons in hibiscus · palm
  · amber · indigo). Buttons as the leadership hero: **"Browse All Talks →"** (solid hibiscus) and **"Help Me Choose a
  Talk"** (plum outline on white), 7px radius, weight 600.
- **Cards:** white, 1px `#EBD7E0` line, 14–16px radius, soft shadow; on hover they lift 3px with a shadow in the card's
  colour. No glass or blur. Table heads pale (`#F8E9EF`, plum text).
- **Dark parts in flat plum `#2D1B3D`:** the CTA band (its photo fades in from plum), the "Not sure"/"Planning a series"
  bands, the compare card heads.
- **Content width:** the starter's `.klw-wrap` 1240px with 24px sides (16px on phones). The leadership draft 15039 and the
  corporate draft 15057 took this page's 1240px (2026-12-04; live 10624 stays 1180px until its next push); Tweaks 2 tried 1180px here and the user undid it (2026-12-04: "Undo the content width
  change"), so this page stays at 1240px.
- **No enquiry section** (Tweaks 2): every enquiry button (hero "Help Me Choose a Talk", the bands, the CTA) and the FAQ's
  Contact link open `/contact/` **in a new tab** (Tweaks 3, user 2026-12-04: "just open a new tab"; `NEWTAB` / `kb.ext`).
- **Type: the leadership 10624 / corporate 15057 scale** (Tweaks 3, user 2026-12-04: "The typography size should be similar
  to leadership and corporate mother pages"; measured at 375 / 768 / 1440, `LOOK` → Tweaks 3): **Inter** for all text (the
  starter set Plus Jakarta Sans on the whole page), Plus Jakarta Sans 800 for H1/H2 and **700** for card titles; H1
  clamp(34px,4.6vw,54px)/1.08 (was 66px) · H2 clamp(28px,3.3cqw,42px)/1.12 (was 26–40, intro 46) · leads and hero text
  18px/1.6 · hero sub 19px Inter · eyebrows 12px 600 .24em · big panel titles 20px · featured 18px · tiles 16px · FAQ 15px
  700 / answers 14.5px.
- **Hero facts strip:** each fact a title and a line under it (Tweaks 3, user: "Add a description to the facts strip in the
  hero"), as the leadership hero's `.sl-fact`: 16px 700 Plus Jakarta Sans title, 13px Inter muted line (`.mlt-hf`).
- **"Available talks: N talks across K topic areas"** under the What-is strip (Tweaks 3 follow-up, user: "add the
  'Available courses: ...'"), as the leadership page's `.sl-avail`: centred, book icon, 17px 700 italic, hibiscus underline,
  → `#mlt-topics` (`.mlt-avail`).
- **Journey Outcomes card:** a flex column whose list fills the card (`align-content:space-between`), level with the steps
  beside it (Tweaks 3: "should fill in the whitespace").
- **From the leadership structure, recoloured:** section heads (eyebrow + H2 with a hibiscus second half, flat) · the
  area colours on cards and tags · FAQ in two columns.
- **Local section (`#mlt-local`) as the Seychelles leadership page's** "in the Seychelles context": 4 cards beside a photo
  and the places line ("Also available in …"), **no map** (default; `section-map.md` → open question 6). Built 2026-12-04 as
  `build-page.py`'s own classes: `.mlt-loc` (grid: `.mlt-ways` 2×2 `kaf-way` cards · `.mlt-lph` photo, cover, radius 20) and
  `.mlt-places` (white pill-box under both); one column from 1023px; the photo hidden on phones.
- **This page's own card layouts** (the starter's `OWN` layer): featured picture cards with the strip on top (since
  Tweaks 1 the leadership featured banner in plum: the area's white line icon 54px with a mango spark, flat hills in the
  area colour · hibiscus · deep hibiscus, a white pill with the area icon in a tinted dot), the topic directory (area chips with counts + search + paged talk tiles; since Tweaks 2 the chips are **All + the 6 largest
  areas**, `CHIPS` in the builder, one row stretched to the content width from 768px, the scrolling row on phones), tailored
  cards with a round tinted icon, the CTA band's row of four feature chips.

## Build values (read by `build-page.py`; palette A; written at Intake, applied at Stage 2)
The starter's own layer names its five area slots `tangerine`, `teal`, `berry`, `indigo`, `gold` (Nigeria's colours);
here those **slot names** carry this theme's colours: tangerine → hibiscus, teal → palm, berry → amber, indigo → indigo,
gold → granite.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#2D1B3D", "deep2": "#1F1230", "navy": "#2D1B3D", "ink": "#3D3442", "mut": "#6B6070", "bg": "#FCF7F2", "tint": "#F8E9EF", "line": "#EBD7E0", "primary": "#B12F67", "accent": "#A12A5D", "sun": "#FFB547", "tangerine": "#B12F67", "teal": "#2E7D4F", "berry": "#A15C00", "indigo": "#4A4FC7", "gold": "#5A6470"}` | colours of this page's own layer |
| `THEME` | `{"#034836": "#2D1B3D", "#065c40": "#2E7D4F", "#0b5640": "#1F1230", "#0f2235": "#2D1B3D", "#33424f": "#3D3442", "#5f6d78": "#6B6070", "#f9fbfa": "#FCF7F2", "#eef5f1": "#F8E9EF", "#dcebf0": "#F8E9EF", "#d3e0d9": "#EBD7E0", "#e3a21a": "#FFB547", "#b8740c": "#A12A5D", "#c27c0e": "#B12F67", "#f2b33d": "#FFB547", "#3d3fb8": "#4A4FC7", "#e5534b": "#A15C00", "#d2413a": "#A15C00", "#1c9d84": "#2E7D4F"}` | the leadership starter's named colours → this theme. **Stage 2:** the builder's `theme()` hue rules become: greens (h 140–185) → plum (h 271, same lightness, sat ≤ .40), pale greens (L > .85) → warm sand (h 30), dark ambers (h 25–50, L < .5) → hibiscus (h 334), light ambers → mango (h 36); the map colours line (`map_css`) goes with the map (none by default) |
| `ICONS` | `{"g": "#FFFFFF", "g2": "#FFB547", "d": "#2D1B3D"}` | the card art's colours: **not used since Tweaks 1** (line icons instead) |
| `ROT` | `["tangerine", "teal", "berry", "indigo", "gold"]` | area colour rotation (slots: hibiscus, palm, amber, indigo, granite) |
| `ZONE` | `["tangerine", "teal", "berry", "indigo", "gold", "tangerine"]` | map region colours (only if the user wants a map) |

The topic directory's selectors for `kti.report` (as Nigeria): `filters: [{buttons: '.mlt-chip', items: '.mlt-tiles > li'}]`.
