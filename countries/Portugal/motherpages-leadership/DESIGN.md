# Portugal design system (portugal.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-08) from the 7 Portugal mock-ups (`templates/`, slices in `templates/sections/`). The
current look only.

## Look
_Section looks: the mock-ups' layouts; every "card band" is drawn in the Look's finish (Tweaks 1)._
- **Base (user, 2026-12-08, Tweaks 1):** *"I don't like the overall finish of the web page. Can you follow Nigeria's finish
  for the leadership page? Keep the structure but the finish in Portugal colors."* The **mock-ups decide every section's
  layout** (parts, card counts and arrangement, where the photos sit; the table below). The **finish is Nigeria's**
  (`countries/Nigeria/motherpages-leadership/`, its live page), in the palette below (Nigeria's deep green → navy, its
  amber → coral, its pale greens → pale azulejo blue and warm sand). Replaces the Intake's mixed finish (serif heads,
  cream page, azulejo corners, solid tags, cream bands), which the user disliked.
- **Type (Tweaks 2, user: *"Find better typography"*):** Bricolage Grotesque 800 for H1/H2 (−.03em; H2 46px at 1440, H1 up to
  70px), 700 for card titles and figures; Inter for every text (leads 18px). Alternatives if this one is not liked:
  Manrope + Inter, Sora + Inter (one `FONTS` change).
- **Section heads:** an uppercase eyebrow (13px, 800, .14em, coral-brown `#B0461F`) after a 3 × 16px gold bar; the H2 in
  navy with its second half in coral (`two()`); the hero and CTA eyebrows gold.
- **Sections (U37):** plain sections on white take turns with full-width tinted sections (no floating panels), pale
  azulejo blue `#E6EFF9 → #F1F6FC` (§3, §7, §11, §15, §19) and warm sand `#F6ECDC → #FBF6EE` (§5, §9, §13, §17)
  (Tweaks 3: they had all been painted white by a later CSS layer; the panel rules now come last, `.klw-sec.pt-panel--*`).
- **Hero and CTA:** Nigeria's 105° navy gradient (`#001A33 → #002444 → #0B3D6B`), the photo fading in on the right,
  "in Portugal" in gold `#F2B94B`; the hero facts as four equal glass chips across the content width (Tweaks 2; 2 × 2
  under 1000px); coral solid button + glass outline button, 10px corners. The CTA is left-aligned, its photo on the
  right only (Tweaks 2).
- **Cards:** white, 16px corners, a thin pale blue border `#DFE8F1`, the soft resting / hover shadows (C5); tag pills
  pale-tinted with coloured capitals (12px, 800).
- **Icons (Tweaks 2, user: *"The icon sets used are flat … find a better icon set for all the icons"*):** every content
  icon is a two-tone **SVG Style D** icon (`shared/icons/`, `kti_cardart.py`): navy glyph `#0B2D4F`, second tone in the
  card's accent, cut-outs = the tile's flat tint (12% accent), 14px tile corners; on navy grounds white + gold `#F2B94B`.
  Ticks are two-tone (tinted disc + tick). Line icons only for arrows, chevrons, search and the small meta glyphs.
  The map `P name → Style D icon` is `SD` in `build-page.py`.
- **Card bands (Tweaks 3 + follow-up, U38):** navy strips (105° gradient) on the **content width** (not the page width),
  16px rounded corners; a Style D icon in white + gold with no badge; white title, pale text, a white button with navy text on the
  right. No glow or circle on the edges, no photo. 
- **Kept from the mock-ups:** the colour-coded accents (blue · teal · olive · gold · coral), the pale level chips, the
  navy table heads, the navy open accordion bar, the journey's coloured line, the delivery arrows.
- **Dropped:** the azulejo corners (Tweaks 1), the serif, the logo / top bar (the theme's), the mock-up footer, the
  brochure band (§19), all statistics, the section numbers.
- **No map:** the mock-ups show none (§11 is a Lisbon photo + 4 cards + 2 tiles).
- **Finish (craft rules C1–C15, 2026-12-08):** card text 15px; one soft resting shadow and one hover shadow tinted by
  the icon colour; focus rings `#1870BC` (white on navy).

## Section looks (from the mock-ups)
| § | Look |
|---|---|
| 1 hero | dark navy panel, copy left, photo right (fades into the navy), its focus `58% 0%` so wide screens never crop the speaker's head (Tweaks 5); 4 fact chips in one row under the buttons |
| 2 what is | copy left; the four capability cards (Lead yourself · Lead a team · Develop others · Lead change, each with a line) as compact 2 × 2 cards (option A, Tweaks 3); the 6 facts as a 3 × 2 strip; a link with an icon under it |
| 3 problems | 6 cards 3 × 2: icon left, coloured tag pill, bold 2-line problem, line, "View … course →"; card band (icon, title, line, coral button) |
| 4 featured | 6 cards 3 × 2: icon, tag pill, course name, line; audience · level under a rule; "View course →" |
| 5 catalogue | the course directory (Tweaks 2, from Nigeria's): search + level filter (All · Foundation · Intermediate · Advanced) on top; the area list (All + 9, icon, count) left; numbered course cards in 2 columns, 10 a page: the number in a fixed 34px column, the area, the name (two lines at most), the level as a coloured dot + word on its own line, an arrow (Tweaks 4 follow-up, option A); the cards fill exactly the area list's height (5 equal rows, 6 ≤1100); "Showing … of … courses" and the numbered pager (bottom right) in a row under the list; stacked up to 820px |
| 6 pathways | 3 tinted columns (blue · olive · peach): icon, title, line, level pill, 3 numbered course rows with level chips; the level legend as a three-step scale, one step under each column (option A, Tweaks 4); each column's line two lines at 1440 |
| 7 compare | a real table: navy head row (icon + course name), row heads bold, level chips in row 1 |
| 8 journey | 5 step cards joined by a coloured line through numbered circles (blue → coral); Outcomes card right (icon beside the title and its line "What the training aims for", 6 ticks) |
| 9 skills | 6 tall cards (icon, title, line, level chip); a full-width card band, the button on the right (no photo, Tweaks 2) |
| 10 applications | function cards (option A, Tweaks 3): tinted header, four numbered uses, each use two lines (the rows equal at every width; 2 columns up to 1100px); a card band |
| 11 Portugal context | everything inside the content width (Tweaks 2); the photo with the places on it left, 4 cards + 2 fact tiles right (option B, Tweaks 3) |
| 12 delivery | a timeline of 5 numbered stops, "What you can expect" in a navy panel with 6 points, each two lines of text at 1440 (option A, Tweaks 3 + follow-up) |
| 13 formats | a table with a navy head row (icons in the heads), delivery chips; a card band with a coral button |
| 14 standard vs customised | 2 panels (pale blue · pale cream); the five ways (each with a line) as a stepper: five numbered circles on one coloured line, the coral button under (option B, Tweaks 4) |
| 15 facilitators | 6 cards 3 × 2 (icon left, title, line); a card band |
| 16 testimonials | 3 quote cards (coloured quote mark, quote, logo + name) |
| 17 practice | 3 cards, each headed by a Style D banner (city scene, navy + coral ground; ladder · cycle · trophy; the "Example programme" pill), the title and 4 labelled rows lined up across the cards (Tweaks 2: no photos) |
| 18 insights | 5 small cards (icon, title, line) |
| 19 related | 6 cards 3 × 2 (icon left, title, line, link) |
| 20 FAQ | the starter's two columns of five (job guide); the mock-up's 4 groups set the order; no card band (Tweaks 2) |
| 21 CTA | navy band, left-aligned (Tweaks 2): eyebrow, H2, line, coral + glass-outline buttons, the 4 service points as equal glass chips across the content width (Tweaks 3: the 3 points removed); the Lisbon photo fading in on the right |
| footer | the global KTI footer in the page (Tweaks 3 follow-up; the site's own footer is one © line, hidden on this page), coral accents |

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
| `FONTS` | `{"head": "Bricolage Grotesque", "body": "Inter"}` | Google Fonts (Tweaks 2, 2026-12-08) |
