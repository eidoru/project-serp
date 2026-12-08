# Portugal design system (portugal.knowlesti.com) · Lunch Mother Page

The current look only. Source: this page's **own mock-ups** (`templates/template-1.png`, `template-2.png`, user
2026-12-08; slices in `templates/sections/`), the first lunch mother page built from lunch mock-ups. No leadership page
is read (`kti_mother` is not used).

## Feel
Light, airy "topic directory": pale blue-white page, white cards with soft shadows and 14–16px radii, deep navy
headings and buttons, one warm orange accent (search button, list numbers), a gold tagline, cream count pills.
**Portuguese motif:** blue-and-white **azulejo tile** corners (top of the hero, the help band's top-right, the "We're Here
to Help" panel's top-right) and a **Lisbon skyline** (castle, red roofs) at the foot of the panel and the promo tile.
Colourful flat icons per area (each area its own colour).

## Fonts
- Headings (H1, H2, card titles, help-card H3, "Get in Touch"): a **heavy slab serif** (bracketed serifs, tall x-height).
  Candidates to match at Stage 2 (`shared/rules/layout-rules.md` U31): **Roboto Slab 800** (already loaded by the site's
  Elementor) · Zilla Slab 700 · Source Serif 4 700 (loaded by the home page). Default: Roboto Slab.
- Body, buttons, chips, lists: **Inter** (loaded by Astra), 400 / 500 / 600 / 700.

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups and on crops of the buttons, pills and badges (2026-12-08).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#0A1E3C", "navy": "#053769", "navy2": "#0F4B73", "blue": "#1736A8", "orange": "#E0601E", "orange2": "#F5914B", "gold": "#B86A00", "cream": "#FFF5CD", "sky": "#B9E1F5", "bg": "#F6FAFC", "band": "#EBF5FF", "band2": "#E0F1F7", "line": "#D7E3EC", "ink": "#1C2434", "muted": "#4B5466", "white": "#FFFFFF"}` | the page wrapper's colour variables |
| `AREA` | `{"leadership": "#E8A21A", "communication": "#14A3A0", "feedback": "#E8571E", "networking": "#1D4ED8", "productivity": "#E8571E", "learning": "#1D4ED8", "mindset": "#22A15A", "wellbeing": "#D63A7A", "hr": "#14A3A0", "project": "#E8571E", "sales": "#22A15A", "compliance": "#1D4ED8", "creativity": "#E8A21A", "technology": "#1D7FD8", "customer": "#14A3A0", "finance": "#22A15A"}` | each area's icon colour (from the area strip; icon fills only, never text) |

Where the measured value was too light for text it was darkened to ≥ 4.5:1 on white (`shared/rules/design-rules.md`):
the tagline gold `#D77D05` (≈3:1) → `#B86A00`; the link blue `#0523AF` kept as `#1736A8`; the orange `#EB5F23` is used
for fills and large numerals only (white text on `#E0601E` ≈ 3.6:1 → button text bold ≥ 18px, or the search button
icon-only as in the mock-up).

## One row per section
| Section | Look |
|---|---|
| Hero | two columns: left the pill (sky `#B9E1F5`, navy text), H1 in deep navy slab serif (3 lines at 1440), gold tagline, intro, a white search field with an orange square button (magnifier), two buttons (filled navy, outlined navy); right the photo with a large rounded bottom-left curve; an azulejo tile corner above the photo |
| Area strip | a light band (`band2`); white tiles in two rows, icon over the name, 12px radius, soft shadow |
| Library | eyebrow in link blue caps, H2 slab serif with the count, one muted line; right: a search field and a "Filter" outlined button with a chevron; 3 columns of white cards: icon + 2-line title + cream count pill top right, orange numbered circles (1–6) before each talk, a thin rule, "View all n topics →" in link blue; the promo tile navy-to-blue with a star, white slab heading and the Lisbon skyline at its foot |
| Help cards | a pale band with an azulejo corner; 3 white cards: large flat icon (gold people, teal cog, orange calendar) left of a 2-line slab H3, 2 lines below; a centred navy pill button with an arrow |
| Facts strip | a pale rounded band; 7 columns divided by thin vertical rules; each a white circle with a coloured icon, a big slab figure or bold phrase, a label |
| Get in Touch | left: "Get in Touch" big slab, 3 badges in a row (bolt gold, shield blue, sliders green) divided by rules, the form (fields with leading icons, 8px radius, full-width navy Send button with arrow); right: a pale-blue rounded panel, azulejo corner, "We're Here to Help" slab, 3 lines, phone / email / web rows with coloured icons, a rule, a bar-chart graphic and the KTI globe mark with the italic tagline, the Lisbon skyline photo filling the panel's foot |

## Motifs (SVG / CSS, no images)
- Azulejo corner: a 4×4 grid of blue/white tile squares (quatrefoil and star pattern, `#1D4ED8` / `#7FB3E6` on white),
  masked to fade towards the page, ~200px.
- Bar chart: 4 rising bars (sky, teal, green, gold) with a navy arrow.
- Area icons: SVG Style D (`shared/icons/`), filled in the area's colour.

## Build notes (Stage 2, 2026-12-08)
- Fonts: Roboto Slab 700/800 (headings) + Inter, loaded by the page's own Google Fonts link (the site does not load
  Roboto Slab on this page).
- Library selectors: area tiles `.mlt-atile[data-area]` · cards `.mlt-acard` (`#mlt-a1…a16`) · talks `.mlt-list li`
  (`li.mlt-more` past the sixth) · search `#mlt-q` · filter `#mlt-filter` · hero search `#mlt-hq`. A search or a filter
  sets `.mlt-lib.is-filtered` (every matching talk shows, the promo tile hides); a search always goes back to all areas.
- Breakpoints (container): 1100 (4 area tiles a row, facts 4 + 3, help cards stacked) · 960 (library 2 columns, Get in
  Touch stacked) · 767 (phones: photos hidden, 1 column, area tiles 2 a row) · 420.

## Tweaks 1 (user, 2026-12-08): what replaced the rows above and below
- **Sections:** every section a **full-width band with square edges** (user: *"All sections must span the page width,
  and it must not have rounded corners"*): hero white · area strip `#F1F6FB` with rules top and bottom · library white ·
  customised topic `#E6F0FA` · facts `--deep` · Get in Touch sand `#FBF1DF` · the global footer white. No floating
  panels, no azulejo motif (removed from the hero; the other corners went with their sections). Cards keep 12–16px radii.
- **Hero:** plain white; the photo is the right half of the band, top to bottom, square (`.mlt-hero__img`, absolute,
  50%; 38% at ≤1100; hidden ≤767). Min height 560.
- **Areas:** 8 (`build-page.py` → GROUPS: name, short label, icon, tone), one row of 8 tiles with counts.
- **In review (options A–C):** library, customised-topic section, facts, the card beside the form (review-notes.md →
  Tweaks 1). The form is Forminator 9336; the footer is the global one in the page (`#colophon` hidden).

## Section backgrounds (second build, 2026-12-08; design rule U37) — superseded by Tweaks 1 above
Hero (white → page colour) · area strip (plain: white tiles on the page colour) · **library on a pale azulejo-blue
floating panel** (`#E4F0FC` → `#F4F9FE`, border `#D3E4F6`) · help cards (plain, the azulejo corner at the top right) ·
**facts on a deep navy panel** (`--deep` with blue and teal glows; white discs, white figures, labels `#DCE8F4`) · **Get
in Touch on a warm sand panel** (`#FDF1DC` → `#FFFBF4`, border `#EFDFC4`; the pale-blue help panel sits on it).
Panels: `.mlt-panel` inset 24px (8px on phones), 32px corners (22px), 48px inside (32px). This replaces the mock-ups'
pale area band, help band and facts band (rows above), which would have put two pale bands in a row.

## Finish (craft rules C1–C15, second build)
Spacing 4·8·12·16·24·32·48·64 · radii: panels 32, boxes 16 (`--r`), controls 8 (`--rc`), pills 999 · shadows: `--sh`
at rest, one tinted hover (`.mlt-lift`) · motion 200ms `cubic-bezier(.2,.7,.2,1)`, named properties · focus ring 2px
`--blue`, 2px offset · buttons 52px, `nowrap` · card titles 20px, the count pill under the title · meaning icons SVG
Style D, UI glyphs 2px line.
