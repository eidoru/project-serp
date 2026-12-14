# Greece design system (greece.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-14) from the 7 Greece mock-ups (`templates/`, slices in `templates/sections/`). The current
look only. Approved 2026-12-14 with the section map (Q1: plus Greek-inspired decorations).

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Nigeria's** (`countries/Nigeria/motherpages-leadership/`: card radius and shadow, buttons,
  spacing, table, accordion, FAQ and form mechanics) in the Greece palette below. This is where Portugal ended after two
  rounds (`countries/Portugal/motherpages-leadership/DESIGN.md` → Look), so Greece starts there
  (`LEADERSHIP-PAGE.md` → Stage 2: settle the look at Intake).
- **Type:** the mock-ups' headings are a bold **serif** (their most Greek, classical touch): **Source Serif 4** 700 for
  H1/H2 and card titles, **Inter** for every text. Alternative if not liked: Portugal's Bricolage Grotesque + Inter (one
  `FONTS` change).
- **Section heads:** a 3 × 16px coral bar, then the eyebrow in dark olive (13px, 700, sentence case as drawn, not
  uppercase), then the navy H2 and the intro.
- **Sections (U37, U38):** full-width, square-cornered; plain cream `#F9F5EE` sections take turns with warm sand
  `#F3EAE0 → #F9F5EE` and pale blue `#DFEAF1 → #F1F6FA` panels and the navy bands.
- **Hero:** light, as drawn (cream page, copy left, photo right fading into the cream); 4 fact tiles in a white strip
  across the content width under it. Navy solid button + navy outline button, 10px corners.
- **Cards:** white, 14–16px corners, a 3px coloured foot line in the card's accent (the mock-ups' signature card
  edge), soft resting / hover shadows (C5); tag pills pale-tinted with coloured capitals.
- **Icons:** SVG Style D (`shared/icons/`, `kti_cardart.py`): navy glyph, second tone in the card's accent, on a pale
  tint of that accent (the mock-ups' soft circles).
- **Card bands (§3, §9, §13; U38, U39):** navy strips on the content width, 16px corners, a Style D icon in white +
  coral, white title, pale line, white button with navy text on the right. **No photo** (the mock-ups put the same
  Acropolis-and-bougainvillea photo in each: dropped, as Portugal's Tweaks 2).
- **CTA (§21):** navy band, the Athens photo (BG-02) under a navy overlay, centred copy as drawn, white solid + white
  outline buttons, the service points in a row.
- **Kept from the mock-ups:** the colour-coded accents (blue · olive · amber · teal · coral), the pale level chips, the
  navy table heads, the journey's numbered circles on a line, the delivery arrows, the olive-branch accents as small
  decorative SVG at section corners (optional, behind content, U24).
- **Greek decorations (user, 2026-12-14, Q1: *"Include Greek-inspired decorations and designs as well."*):** a
  light, repeated Greek layer on top of the finish, always behind or beside the content (U24: no height of its own, no
  narrowed text), never drawn scenery (U22):
  - **Greek key (meander)** as a thin pattern line: under the section-head bar or on the top edge of the tinted
    panels, the card bands' edges and the CTA's edge (CSS/SVG pattern, navy or coral at low opacity);
  - **olive branches** (the mock-ups' own accent) as small SVG sprigs at a few section corners and either side of the
    centred lines (§1 trust line slot, §15 line, §16 link, §20 row), olive `#52671C` at low opacity;
  - **classical touches in the icons and frames:** laurel wreaths round the hero fact tiles' or CTA points' icons where
    they fit, a column (Ionic) glyph among the Style D icons (e.g. §8 Organisation, §11), the Aegean blue / white of the
    palette;
  - the mock-ups' **line-drawn Acropolis vignettes** (section corners, §8's skyline strip) come back only as **image
    slots** (`BG-xx`, `data-standin="empty"`, a faint wash until Stage 4, prompted in `image-prompts.md`; U22), behind
    content at a corner, never as a strip of their own, and never in two sections in a row (U19).
  The Build picks the spots and keeps it sparing: every section may carry one touch, none carries all.
- **Dropped:** the skyline strips as strips (U24; the vignettes return as corner image slots, above), the stars, all
  statistics, the brochure band, the logo / top bar and the mock-up footer, section numbers.
- **Map:** the mock-ups show a small Greece map with 4 pins in §11 (open question 3).

## Section layouts (Tweaks 1, 2026-12-14: the user's layout redesign, composition only)
The page no longer follows the mock-ups' layouts: every section has its own pattern (the table in `review-notes.md` →
Tweaks 1, built by the `LY` layer of `build-page.py`). Order: hero · what · journey · problems · featured · catalogue ·
pathways · compare · skills · applications · local · practice · testimonials · delivery · formats · custom · facilitators ·
insights · related · CTA · FAQ · enquiry. Pacing 48px, dense sections 32px, statement sections 64px. The CTA's photo is
now a framed panel on the left (the hero bleeds right). The table below is where each section's parts came from.

## Section looks (from the mock-ups; the parts each section holds)
| § | Look |
|---|---|
| 1 hero | light: eyebrow, serif H1 in two lines, bold subtitle, intro, 2 buttons; photo right; 4 fact tiles in a white strip under it |
| 2 what is | copy left (3 paragraphs); right: 4 capability tiles in a row, then a 2 × 3 facts panel; a link with an arrow under it |
| 3 problems | 6 cards 3 × 2: tinted icon circle left, tag pill, bold 2-line problem, line, "Explore … →"; coloured foot line; card band |
| 4 featured | 6 cards 3 × 2: icon, tag pill, course name, line; audience · level under it; "View course →"; coloured foot line |
| 5 catalogue | the mock-up's **accordion**: one bar per area (icon, name, "<n> Courses" pill, chevron), the first open, one at a time; inside, a line and course cards 4-up (icon, name, line, "View course →"); a "44 leadership courses across 6 capability areas" note right of the H2 |
| 6 pathways | 3 cards (blue · olive · coral): icon, title, level pill, line, "Your 3-step course pathway" with 3 numbered rows (level chip + course); "View recommended pathway →"; the level legend in a white strip under them |
| 7 compare | a real table: 4 course columns with tinted heads (icon + name), row heads with icons, level chips in row 1; stacked cards on phones |
| 8 journey | 5 step cards joined by a line through numbered circles (blue · olive · orange · teal · navy); "Leaders become better able to" card right (6 ticks) |
| 9 skills | 6 cards 3 × 2 (icon left, stage tag, title, line); card band |
| 10 applications | 6 function cards 3 × 2 (tinted icon circle, title, 4 bullets in the accent); a centred button row |
| 11 Greek workplace | photo left, 4 cards 2 × 2 right; a white strip under: 2 fact tiles + the small map with its 4 cities (Q3) |
| 12 delivery | 5 step cards with arrows between; "What you can expect" panel: navy label block left, ticks in 2 columns right |
| 13 formats | a table (icon + format, duration, best for, delivery chips, key benefits); card band |
| 14 standard vs customised | 2 panels (blue-ticked · green-ticked lists); a white strip with the 5 ways (icon, word, line); a centred button |
| 15 facilitators | 6 small cards in one row (icon, title, coloured foot line); an italic centred line between olive-branch accents |
| 16 testimonials | 3 quote cards (coloured quote mark, quote, logo + name, coloured foot line); "Read all reviews →" |
| 17 practice | 3 cards, each headed by a photo with the "Example programme" pill and the title on it; 4 labelled rows with icons |
| 18 insights | 5 cards in one row (tinted icon, title, line, coloured foot line) |
| 19 related | 6 cards 3 × 2 (tinted icon circle left, title, line, "Explore … →") |
| 20 FAQ | the starter's two columns of five (job guide); the mock-up's 4 groups set the order; a centred "Still have a question?" row |
| 21 CTA | navy band over the Athens photo, centred: H2, line, 3 points, 2 buttons, 4 service points |
| — enquiry | the Customized enquiry layout: navy panel + white form card (form 9422) |
| footer | the site's own footer (Q8) |

## Palette (sampled 2026-12-14)
`pick-colours.py templates/*.png --md`: `#F9F5EE` page (74.2 %), `#093257` navy (3.9 %), `#DFEAF1` pale blue,
`#E9E0D2` sand line, `#204365` navy 2, `#071138` / `#070A23` text. Accents sampled from the pixels (card foot lines,
eyebrow bars, chips): blue `#004A80`, olive `#52671C`, amber `#CE7E00`, teal `#039298`, coral `#DB4F35` (eyebrow bar
`#D84C33`), band navy `#0D3757`, warm sand band `#F3EAE0`, Foundation chip `#D7EEFA`, Intermediate chip `#EDECCF`,
Advanced chip `#FBE0D4`, eyebrow text dark olive `#3A4C1F` (estimated from anti-aliased text).

## Build values (read by `build-page.py`)
Key names are the starter's (Nigeria's): `deep` = the dark brand colour, `green` = its mid tone, `amber` = the button /
highlight colour on this site (coral), `blue` = the pale tint.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#093257", "green": "#204365", "green2": "#0D3757", "navy": "#0D3757", "ink": "#2E3647", "mut": "#5D626B", "bg": "#F9F5EE", "tint": "#F3EAE0", "blue": "#DFEAF1", "line": "#E9E0D2", "amber": "#DB4F35", "sky": "#004A80", "teal": "#039298", "olive": "#52671C", "gold": "#CE7E00", "coral": "#DB4F35", "chipF": "#D7EEFA", "chipI": "#EDECCF", "chipA": "#FBE0D4", "eyebrow": "#3A4C1F"}` | the page wrapper's colour variables |
| `ROT` | `["sky", "olive", "gold", "teal", "coral"]` | icon / tag colour rotation (the mock-ups' order) |
| `FONTS` | `{"head": "Source Serif 4", "body": "Inter"}` | Google Fonts |
