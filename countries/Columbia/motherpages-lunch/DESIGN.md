# Columbia design system (columbia.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-16, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Columbia/Template 1.png, Template 2.png`; slices in `templates/sections/`): the
checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the same design as Portugal,
Mauritius, Czech Republic and Greece in a Colombian dress. No leadership page is read (`kti_mother` is not used).
**Layout:** by default the signed-off lunch layout A of Mauritius / Portugal, as Greece (section map question 1).
**Look:** the mock-ups' own palette and type (product default 2).

## Feel (the mock-ups)
Warm, bright "topic directory": a **cream-white page** (`#FCFAF9`) with a soft warm band (`#F2EFE5`), white cards with
soft shadows and ~16px corners, **deep navy** (`#061E3C` H1, `#0B2A48` buttons, promo tile and submit), a **forest-green
pill** with white text (`#0C6642`, also the square search button), an **amber** tagline and heading rules
(`#C07818` / `#E49000`), and the mock-ups' bright accent set on the icons: **green, orange, red, purple, blue, teal,
pink**, each on a pale tint tile. Colombian touches: the **flag and Medellín-style towers through the hero window** (the
photo) and **green hill swooshes** (the hero's foot, the promo tile and the help panel's foot: the Andes as a soft
curve). No drawn landmarks (U22): the hills stay an abstract curve.

## Fonts
- Headings (H1, H2, card titles, help-card H3, facts figures, "Get in Touch", "We're Here to Help"): a **heavy geometric
  sans** (round bowls, tight spacing): **Plus Jakarta Sans 800** (loaded by the site, 2026-12-16).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (loaded by the site).
- The domain's leadership draft 12713 uses the same two families (its own mock-ups): the lunch page differs by colour.

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups (`#FCFAF9` 71 %, `#F2EFE5` 3.8 %, `#082F4D` 3.0 %, `#E4EBFB`
2.1 %, `#060A26`) and on crops of the buttons, pill, tagline, rules, icons, list numbers, badges and the panel foot
(2026-12-16). The same keys as Greece / Czech Republic (so the signed-off lunch builder takes them).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#061E3C", "navy": "#0B2A48", "navy2": "#12304E", "green": "#0C6642", "green2": "#127254", "hill": "#4E9C72", "amber": "#E49000", "amber2": "#9A5F0A", "tag": "#C07818", "cream": "#FCFAF9", "band": "#F2EFE5", "band2": "#E4EBFB", "mint": "#E3F2EA", "line": "#E2DED4", "ink": "#061E3C", "muted": "#46536A", "white": "#FFFFFF", "bg": "#FCFAF9", "aqua": "#F2EFE5", "sky": "#E49000", "blue": "#0C6642", "orange": "#C07818"}` | the page wrapper's colour variables; the last five are the roles the signed-off layout A stylesheet reads (Stage 2, 2026-12-16): `bg` page = cream, `aqua` hover wash = warm band, `sky` the light accent on navy (eyebrows, step numbers, chip icons, hover) = amber, `blue` focus rings and small links = green, `orange` the tagline = the tagline amber |
| `AREA` | `{"leadership": "#007242", "communication": "#EA9600", "productivity": "#005AB4", "project": "#127E00", "learning": "#06907E", "wellbeing": "#F03C8A", "hr": "#7818C0", "sales": "#D23036"}` | the 8 shown areas' icon colours (the mock-ups' strip: leadership green, communication orange, productivity blue, project green, learning teal, well-being pink, compliance purple, sales red); icon fills only, never text |
| `AREAS` | `[["leadership", "Leadership", "people", "#007242"], ["communication", "Communication", "chat", "#EA9600"], ["feedback", "Feedback", "thumbs-up", "#D23036"], ["networking", "Networking", "network", "#7818C0"], ["productivity", "Productivity", "column-chart", "#005AB4"], ["learning", "Learning", "book", "#06907E"], ["mindset", "Mindset", "mindset", "#EA9600"], ["wellbeing", "Well-being", "heart", "#F03C8A"], ["hr", "HR & Workplace", "briefcase", "#005AB4"], ["project", "Project Management", "org-chart", "#127E00"], ["sales", "Sales", "target", "#D23036"], ["compliance", "Compliance", "shield-check", "#7818C0"], ["creativity", "Creativity", "bulb", "#E49000"], ["technology", "Technology", "monitor", "#005AB4"], ["ai", "AI & Digital", "robot", "#06907E"], ["customer", "Customer Service", "headset", "#F03C8A"], ["finance", "Finance", "coins", "#007242"]]` | the **17 areas** the page shows since 2026-12-16 (user: *"Library must be based on Qatar Lunch Talks Topics"*, then "17 areas, whole page"), in the mock-up strip's order: catalogue key, label (the strip's words; "Project Management" for its "Project Mgmt"), Style D icon (the mock-up's glyphs), icon colour (the strip's, from the palette; icon fills and pill dots only, never text) |
| `PILL` | `["#0C6642", "#9A5F0A", "#B4232A", "#7818C0", "#005AB4", "#047A6A", "#C2185B"]` | chips / number chips with white 12px bold text (all ≥ 4.5:1 with white: 7.0, 5.2, 6.5, 7.8, 6.7, 5.3, 5.9) |
| `FONTS` | `{"head": "Plus Jakarta Sans, Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `SHADOW` | `"0 6px 22px rgba(6,30,60,.08)"` | cards (the mock-ups'; the build keeps the signed-off layout's own shadow tokens) |
| `RADIUS` | `"16px"` | cards |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-16: navy `#0B2A48` on the cream page 14.0:1, on the warm band
12.7:1, white on navy 14.6:1; deep `#061E3C` on cream 16.0:1; white on the green pill 7.0:1; green text `#0C6642` 6.7:1 on
cream. The mock-up's tagline amber `#C07818` is 3.4:1 on cream: **large bold text only** (the tagline ≥ 24px bold);
small amber text is `amber2` `#9A5F0A` (5.0:1). The rule amber `#E49000` (2.4:1) is decoration only (rules, the promo
star, icons); on navy it is 5.8:1 (text allowed there). Icon colours that fail as text on white (teal `#06907E` 4.0,
pink `#F03C8A` 3.7, orange `#EA9600` 2.4) are icon fills only; their text forms are `#047A6A`, `#C2185B`, `#9A5F0A`.
Muted `#46536A` on cream 7.5:1, on the warm band 6.8:1.

**Against the leadership draft 12713** (`motherpages-leadership/DESIGN.md`: deep green `#0A4535` bands, yellow `#FCD253`,
mint): the lunch page leads with **navy** buttons, tiles and contact card on a **cream** page, with amber accents; green
appears only as the small pill, the search button and the hill swooshes (the mock-ups' own). Question 7 of the section
map.

## One row per section (the default layout: question 1, A)
| Section | Look |
|---|---|
| Hero (+ area cards) | the cream page: left the green pill "Lunch & Learn Topic Directory" (white text), H1 in deep navy heavy sans, "in Columbia" on its own line, the amber tagline "Short. Relevant. Impactful.", a 2–3 line intro, a white search field (magnifier left) with the square green search button and its suggestion list, buttons **Explore All Topics →** (navy) and **Request a Proposal** (outlined navy); right the photo IMG-01 to the right edge, a soft curved left edge (the mock-up's amber-lined curve), a green hill swoosh across its foot. The 8 **area cards** (white, tinted icon square in the area colour, name, "n topics", arrow, a 3px area-colour foot) overlap the hero's foot on a white panel, as the mock-up's icon strip |
| Library | the warm band `#F2EFE5`: H2 "All Lunch & Learn Topics" heavy navy with the short amber rule, one line, the search within topics; the areas down the left (8 buttons with counts, the active one navy), the talks as numbered rows (number in a chip of the area colour, 8 a page, 3 / 2 / 1 columns), arrows + dots, the no-match line with a reset |
| Help cards | the cream page: 3 white cards (1px `line` border, 16px corners, a pale hill wash in the card's colour at the foot, as drawn), each an icon on a tint tile (green magnifier, amber sliders, purple people) beside a bold H3 and 2 lines; the middle card wider (Mauritius B2); the centred navy button **Explore Customised Corporate Training →** |
| Facts | navy band with the Cocora Valley photo BG-02 fading in from the right (the Mauritius "E" layout): green pill, white heavy H2, amber rule, the profile grid (each icon in a solid colour circle as the mock-up: green stack, amber clock, blue laptop, purple cap, red target, teal building, pink people) and the 8 areas as frosted rows |
| Get in Touch | the warm band: left the white form card ("Get in Touch" heavy navy with the amber rule, form 12858, full-width navy submit, privacy line without a link: the site has no privacy page); right the navy card (contact tiles: phone, email, website; next steps; four real talks as chips), level with the form; a green hill swoosh along its foot |
| Footer | the site's own footer (Astra / Elementor `#colophon`, the global KTI footer), as the leadership page |

## As built (Stage 2, 2026-12-16)
Layout A on the signed-off Mauritius stylesheet (its 16px box radius, its resting / hover shadows, 50px controls) with
this page's colours: the dark bands (facts, the contact card) are `--deep` `#061E3C`; eyebrows green; the light accent on
navy (eyebrow, step numbers, contact icons, chip arrows) amber; the warm band gradient `#F2EFE5` → `#F6F4ED` → `#FAF8F4`
with a `#E2DED4` line. Colombian touches: the green pill and square green search button, the short amber rule under the
library and Get in Touch headings, the green hill swoosh (the reference's wave in `#127254` / `#4E9C72`) across the hero
photo's foot and (`#4E9C72` / `#83BA9C`) along the navy card's foot. The hero photo fades into the page on its left
(U27), no curve line. Report filter selectors: `{buttons: '.mlt-dir__fb', items: '.mlt-dir__list>li'}`.

## Section backgrounds (U37, U38: edge to edge, square)
Hero cream · library warm band · help cream · facts navy (photo) · Get in Touch warm band. Cards inside keep 16px corners.

## Areas (the page shows 8; `talk-catalogue.md` keeps the 16)
As Mauritius's `GROUPS` (user, Mauritius Tweaks 1, 2026-12-08: *"Please reduce. It's too many."*), Czech Republic and
Greece **(until 2026-12-16; since then all 17, `AREAS` above and *Changed in review*)**: Leadership & Management (16) · Communication & Relationships (communication, feedback, networking: 46) ·
Productivity & Time (18) · Business, Projects & Technology (project, technology, finance: 28) · Learning, Thinking &
Creativity (33) · Mindset & Well-being (38) · Workplace, HR & Compliance (33) · Sales & Customer Service (20). 232 in all
(section map question 5).

## Changed in review
- **2026-12-16 (user: *"Library must be based on Qatar Lunch Talks Topics"*; "17 areas, whole page"; "B · minimal numbers"):**
  the **library** is Qatar's family catalogue in this page's colours: white search field (green magnifier and focus
  ring) with the count under it, the area pills in one sideways-scrolling row with arrows (dot in the area colour, mint
  count badge, the chosen pill navy), fixed 216 px talk cards (4 / 3 / 2 / 1 columns; banners green / navy / amber on
  mint `#E3F2EA` or pale navy `#E8EEF6`, labels green or navy), **Pager B** (7 fixed slots, the current page a navy
  disc), the H2 count "(232)" in green. The **hero's area cards** are the mock-up's strip: 17 tiles (icon on a tint
  square in the area colour, label, no count) on a white panel, rows of 9 · 6 · 4 · 3. The **facts** list the 17 areas
  as glass rows in 2 columns. Report filters: `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.
- **Tweaks 1 (2026-12-16):** the strip is a **page-width white band** under the hero (3px green-and-amber rule on top, a
  line under it; no card, no overlap with the photo); the **hero has no search** (the buttons under the intro); the
  facts band's topic list is replaced by **four numbered glass steps** ("How a lunch talk works", option A, user
  2026-12-16); the middle help card has **no "Tailored to your team" pill**.
- **Tweaks 2 (2026-12-16, user: "no whitespace"):** the navy side card's groups share its height evenly; options A even /
  B two-tone / C grid turned down, then three more layouts; now **new contents**: A quick answers (white) / B what to
  include / C photo; **C kept** (user): the side card is a photo (IMG-03) that takes the rest of the form's height,
  over a navy foot with the eyebrow, "Talks that fit into your team's day", one line, the phone and email.
- **After the sign-off (2026-12-16, user: "beautify the category icons"):** the strip's tiles are 64px squircles with a
  soft area-colour gradient, a thin ring and a coloured glow; chosen = solid area colour with a white icon.
