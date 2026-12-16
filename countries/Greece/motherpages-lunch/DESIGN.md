# Greece design system (greece.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-14, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Greece Mother Pages Lunch Talks/1.png, 2.png`; slices in
`templates/sections/`): the checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the
same design as Portugal, Mauritius and Czech Republic in a Greek dress. No leadership page is read (`kti_mother` is not
used). **Layout:** by default the signed-off lunch layout of Mauritius / Portugal (as Czech Republic, section map
question 1). **Look:** the mock-ups' own palette and type (product default 2), plus a light Greek layer (question 2).

## Feel (the mock-ups)
Bright, clean "topic directory": a near-white page (`#FAFBFA`), **pale sky bands** (`#E3F2FC`) behind the area strip,
the facts strip and the help panel, white cards with soft shadows and ~14px corners, **Aegean navy** (`#00305A`)
headings, buttons, promo tile and footer, a **pale blue pill** with navy text, a **vivid orange** tagline and list
numbers, and the mock-ups' accent set on the icons: **orange, teal, olive, coral, gold** (a Greek-flag navy and white
with Mediterranean warm tones). Greek touches in the mock-ups: the **Acropolis through the hero window** (the photo) and
an **Acropolis-and-cypress silhouette** in the navy promo tile (U22: no drawn landmarks → the tile, where the layout keeps
one, takes the skyline photo IMG-02 under a navy fade, never SVG scenery).

## Fonts
- Headings (H1, H2, card titles, help-card H3, facts figures, "Get in Touch", "We're Here to Help"): a **heavy geometric
  sans** (round bowls, tight spacing), as Mauritius: **Plus Jakarta Sans 800** (loaded by the site's home page).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (loaded by Astra).
- (The domain's leadership page 9423 uses Source Serif 4 heads: the lunch mock-ups are sans, so the lunch page is too.)

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups (`#FAFBFA` 60 %, `#E3F2FC` 18 %, `#042D5A` 6 %, `#05123E`) and on
crops of the buttons, pills, icons, numbers and badges (2026-12-14). The same keys as Mauritius / Czech Republic (so the
signed-off lunch builder takes them), plus `olive` and `coral`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#05123E", "navy": "#00305A", "navy2": "#0B4377", "blue": "#0B5C94", "orange": "#F66C00", "orange2": "#B84F00", "gold": "#F6BA4E", "cream": "#FFF4E6", "sky": "#B4D8F6", "teal": "#007890", "aqua": "#E3F2FC", "olive": "#546C0A", "coral": "#C63A20", "bg": "#FAFBFA", "band": "#F2F7FB", "band2": "#E3F2FC", "line": "#D8E2EC", "ink": "#05123E", "muted": "#46536A", "white": "#FFFFFF"}` | the page wrapper's colour variables |
| `AREA` | `{"leadership": "#00305A", "communication": "#F66C00", "productivity": "#CC9006", "project": "#EA4E30", "learning": "#00849C", "wellbeing": "#66840C", "hr": "#3F7FB5", "sales": "#06A2AE"}` | the 8 shown areas' icon colours (the mock-ups' strip: navy, orange, gold, coral, teal, olive, and the chart's blue and the facts' turquoise); icon fills only, never text |
| `PILL` | `["#00305A", "#B84F00", "#007890", "#546C0A", "#C63A20", "#8F6400"]` | chips / number chips with white 12px bold text (all ≥ 4.6:1); the mock-up's count pills are pale sky `#B4D8F6` / `#D8EAF6` with navy text |
| `FONTS` | `{"head": "Plus Jakarta Sans, Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `SHADOW` | `"0 6px 22px rgba(0,48,90,.08)"` | cards (the mock-ups'; the build keeps the signed-off layout's own shadow tokens) |
| `RADIUS` | `"14px"` | cards (the mock-ups'; the build keeps the signed-off layout's 16px) |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-14: the mock-up's orange `#F66C00` is 3.0:1 on white, so it
is used **only** for the large bold tagline (≥ 24px) and icons; small orange text (list numbers) is `orange2` `#B84F00`
(5.1:1). Teal text `#007890` 5.1:1 (the icons' `#00849C` is 4.4:1: icons only). Olive text `#546C0A` 6.0:1, coral text
`#C63A20` 5.2:1, gold `#CC9006` 2.8:1 (icons only; text `#8F6400` 5.3:1). Navy on white 13.4:1, on the sky band 11.7:1,
on the pale pill `#B4D8F6` 9.0:1; white on navy 13.4:1; gold `#F6BA4E` on navy 7.7:1; muted `#46536A` on white 7.8:1, on
the sky band 6.8:1; deep `#05123E` on the page 17.4:1.

## One row per section (the default layout: question 1, A)
| Section | Look |
|---|---|
| Hero (+ area cards) | the near-white page (white → page gradient, as Mauritius): left the pale blue pill "Lunch & Learn Topic Directory" (navy text), H1 in deep navy heavy sans, "in Greece" on its own line, the orange tagline "Short. Relevant. Impactful.", a 2-line intro, a white search field (magnifier left) with a square navy search button and its suggestion list, buttons **Explore All Topics →** (navy) and **Request a Proposal** (outlined navy); right the photo IMG-01 to the right edge, fading into the page on its left (the mock-up's soft left edge). The 8 **area cards** (white, tinted icon square in the area colour, name, "n topics", arrow, a 3px area-colour foot) overlap the hero's foot on a pale sky panel, as the mock-up's icon strip |
| Library | sky band `#E3F2FC`: H2 "All Lunch & Learn Topics" heavy navy, one line, the search within topics; the areas down the left (8 buttons with counts, the active one navy), the talks as numbered rows (number in a 32px chip of the area colour, 60px rows, 8 a page, 3 / 2 / 1 columns), arrows + dots, the no-match line with a reset |
| Help cards | the page colour: 3 white cards (1px `line` border, 14px corners), each a large icon in the mock-up's colour (teal magnifier, orange sliders, olive people) beside a bold H3 and 2 lines; the middle card wider (Mauritius B2); the centred navy button **Explore Customised Corporate Training →** |
| Facts | navy band with the skyline photo BG-02 fading in from the right (the Mauritius "E" layout): pale blue pill, white heavy H2, orange rule, the profile grid (each icon in a solid colour circle as the mock-up: teal book, orange clock, olive laptop, gold cap, coral target, teal building, olive pin) and the 8 areas as frosted rows |
| Get in Touch | sky band: left the white form card ("Get in Touch" heavy navy, the 3 badges as drawn only if kept (Mauritius dropped them), form 9435, full-width navy submit, privacy line without a link); right the navy card (contact tiles: phone, email, website; next steps; four real talks as chips), level with the form |
| Footer | the site's own footer (Astra / Elementor `#colophon`, the global KTI footer), as the leadership page |

## Greek layer (question 2, default: yes, light; the domain's leadership page took one at the user's word, 2026-12-14)
Decoration only, behind or beside the content (U24: no height of its own), never drawn scenery (U22):
- **Greek key (meander)** as a thin pattern line (navy at low opacity, or white on navy): under the library H2 (the
  family's short rule) and along the top edge of the navy facts band and the navy contact card.
- **Olive sprigs** (small SVG, olive `#546C0A` at low opacity) either side of one centred line (the help button row).
- Icons: SVG Style D (`shared/icons/`), filled in the area's colour; a column (Ionic) glyph may stand for "Industry
  Experts" or the facts' "Locations" icon.
- No Acropolis or skyline drawing anywhere: the Acropolis is in the photos (IMG-01, BG-02).

## As built (Stage 2, 2026-12-14)
The signed-off Mauritius layout's own tokens (16px box radius, its resting / hover shadows, 50px controls) with this
page's colours; the dark bands (facts, the contact card) use `--night` `#002040` (a deep Aegean navy). Report filter
selectors: `{buttons: '.mlt-dir__fb', items: '.mlt-dir__list>li'}`. Greek layer as built: a 20 × 14 meander tile (navy
.5 under the library H2; white .3 along the top of the facts band and the contact card), olive sprigs beside the middle
help card's icon.

## Section backgrounds (U37, U38: edge to edge, square)
Hero page colour (white → page gradient) · library sky · help page colour · facts navy (photo) · Get in Touch sky.
Cards inside keep 14px corners.

## Areas (until 2026-12-16; since Tweaks 3 the page shows all 17: *Changed in review*, last entry)
As Mauritius's `GROUPS` (user, Mauritius Tweaks 1, 2026-12-08: *"Please reduce. It's too many."*) and Czech Republic:
Leadership & Management (16) · Communication & Relationships (communication, feedback, networking: 46) · Productivity &
Time (18) · Business, Projects & Technology (project, technology, finance: 28) · Learning, Thinking & Creativity (33) ·
Mindset & Well-being (38) · Workplace, HR & Compliance (33) · Sales & Customer Service (20). 232 in all.

## Changed in review
- **Tweaks 1 (user, 2026-12-14: *"Follow the layout and design of Czech Republic's Lunch Talks Mother Pages but keep
  the design language uniquely Greek"*):** the layout is now Czech Republic's live hub 86 (`from-czech.py`); the rows
  above describe the Stage 2 build and are replaced by this. **Hero:** navy (`--deep #002040` → `--navy #00305A` →
  `--navy2 #0B4377`, a faint flag-blue glow), white Plus Jakarta Sans 800 H1 with "in Greece" and the tagline in light
  orange `#FF9A4D` (7.8:1), the gold `#F6BA4E` pill and meta icons, search with a navy button, **Explore All Topics**
  in terracotta `#A84400` (white 6.0:1; hover `#8A3700`) and **Request a Proposal** outlined white, the meta line (232
  topics · 30–120 minutes · onsite, virtual or blended), the photo the full hero height, the 8 area cards inside the hero
  as glass tiles with white glyphs on area-colour tiles. **Library:** Aegean sky panel (`#E3F2FC` → `#EEF6FC` →
  `#F6FAFE`), a navy meander line under the H2, the family catalogue (navy search band, area chips, 4 columns of 216px
  cards, numbered pages). **Help:** white, three cards, olive sprigs either side of the middle icon, terracotta button.
  **Facts:** navy band with the Acropolis (7006) fading in from the right, a light-orange rule. **Get in Touch:** marble
  panel (`#F4EEE3` → `#F8F4EC` → `#FCFAF6`), the form card and a light side card (flag-blue edge, a faint blue meander,
  terracotta eyebrow, icons and steps) ending in a navy foot with a white meander. **Area colours** (white text ≥ 5:1):
  leadership `#0D5EAF` · communication `#A84400` · productivity `#8F6400` · business `#C63A20` · learning `#007890` ·
  well-being `#546C0A` · HR `#00305A` · sales `#A3246A` (bougainvillea). Report filters: `{buttons: '.mlt-lvM__chips
  button', items: '.mlt-mc'}`.
- **Tweaks 1 follow-ups (user, 2026-12-14):** **Greek area icons** everywhere an area shows one (hero tiles, library
  area list, facts rows, library card heads): laurel wreath (leadership) · lyre (communication) · sundial (productivity) ·
  Aegean sailing boat (business) · Athena's owl (learning) · olive branch (well-being) · temple front (HR) · amphora
  (sales); 24-grid line glyphs, stroke 1.8 (1.6 in the 44px card heads), soft `.f` fills, solid leaves. The enquiry side
  card has **no top decoration** (no edge, no meander); its navy foot keeps the white meander.
- **Tweaks 1 follow-ups (user, 2026-12-14):** the hero area cards' icon squares are **flat** (one solid area colour, no
  gradient or shadow). Hero stand-in **7052** (a team session with the Acropolis through the window, `object-position:0%
  40%`) replaces 62: the hero photo must say Greece.
- **Tweaks 1 follow-up (user, 2026-12-14):** the library search is **light**: a white card (line border, soft shadow)
  with one pale field `#F6FAFE` spanning its full width, navy magnifier; **no "Showing n of N" count** (replaces the navy
  search band of Czech Republic's catalogue).
- **Tweaks 1 follow-up (user, 2026-12-14, on live 36):** **no meander line under the library H2** (the Greek key stays
  only along the foot of the enquiry side card's navy panel; the olive sprigs stay on the middle help card).
- **Tweaks 1 follow-up (user, 2026-12-14, on live 36):** the area icons are the shared **Greek icon set** (Style D set 5,
  `shared/tools/kti_greek.py`): helmet · dialogue · sundial · caduceus · oil lamp · olive tree · Parthenon · amphora (in
  the areas' order), flat three-tone, white on the hero tiles, the area colour elsewhere.
- **Tweaks 3 (user, 2026-12-16: *"Follow Qatar's implementation of its Lunch Talk Topics. Specifically the Category
  icons and its library. Afterwards, follow Columbia's implementation of its At a Glance section. Make sure the Category
  icons are in its own section and beautify them … center aligned … remove mlt-hmC from the hero … the icons are still
  Greek-inspired."*; `qatar-library.py`):** **Hero:** no meta line, no search (§3c), the buttons under the intro.
  **Categories:** a section of their own under the navy hero (`#mlt-areas`, white, a 3px flag-blue-and-gold rule on
  top, a faint navy meander along its foot), Qatar's **17** categories as Columbia's polished tiles (64px squircle,
  soft area-colour gradient, ring, glow; chosen = solid colour, white icon), centred rows of 9 + 8 (6 / 4 / 3 on smaller
  pages), labels in two lines at most. **Greek icons** (set 5): Leadership corinthian-helmet · Communication dialogue ·
  Feedback ostrakon · Networking constellation · Productivity sundial · Learning oil-lamp · Mindset philosopher-bust ·
  Well-being olive-tree · HR & Workplace parthenon · Project Management meander-tile · Sales amphora · Compliance aspis ·
  Creativity lyre · Technology abacus · AI & Digital antikythera · Customer Service kylix · Finance drachma; tones in
  that order: flag blue `#0D5EAF`, terracotta `#A84400`, bougainvillea `#A3246A`, teal `#007890`, ochre `#8F6400`, navy
  `#00305A`, coral `#C63A20`, olive `#546C0A`, then again (no two neighbours alike). **Library:** Qatar's family
  catalogue (as Columbia): white search field (flag-blue magnifier and focus ring) with the count under it, the pills in
  one scrolling row with arrows (Aegean sky badges, the chosen pill navy), fixed 216px cards (the category's Greek icon on
  a pale tint of its tone, the label in its tone), **Pager B**, "(232)" in flag blue, a terracotta rule under the H2.
  **At a Glance:** Columbia's head ("230+ Topics. Countless Learning Possibilities." + "Short sessions. Practical ideas.
  Flexible delivery.") and "How a lunch talk works", four numbered glass steps (gold discs) in place of the area rows;
  the six facts unchanged. Report filters: `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.
- **Tweaks 3 follow-up (user, 2026-12-16):** the form's **Name and Email share one row** (≥ 420px of form); the enquiry
  side card's navy panel says "232 lunch & learn topics in 17 categories" and has no empty band (the shorter form).
