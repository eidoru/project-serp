# Austria design system (austria.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-17, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Austria Mother Pages Lunch/Template 1.png, Template 2.png`; slices in
`templates/sections/`): the checklist's six parts, the same kit as Columbia and Qatar in an Austrian dress. No leadership
page is read (`kti_mother` is not used). **Layout:** Columbia's signed-off lunch page (live 595, with its Tweaks 1–4 and
the polished tiles) by the job command (user, 2026-12-17; section map *Layout*). **Look:** the Austria mock-ups' own
palette and type (product default 2).

## Feel (the mock-ups)
Clean, light "topic directory": a **near-white page** (`#F9FBFB`) and **ice-blue bands** (`#E4F2FB`: the icon strip, the
facts strip, the help panel), white cards with soft shadows and ~16px corners, **navy** buttons, promo tile and submit
(`#16345F` / `#0D2C57`), near-black navy headings (`#07103E`), a **pale gold pill** with dark text (`#FCEDC5`), an
**amber** tagline and accents (`#DD8C1A`), and bright icons in **blue, coral, amber, teal, green and navy**. Austrian
touches: **St. Stephen's spire and the Vienna roofs through the hero window** (the photo) and the hero photo's **curved
left edge with a thin amber line and three navy dots** along it. No drawn landmarks (U22).

## Fonts
- Headings (H1, H2, card titles, help-card H3, figures, "Get in Touch", "We're Here to Help"): a **heavy geometric sans**:
  **Plus Jakarta Sans 800** (loaded by the site, `DOMAIN.md` → Theme fonts).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (loaded by the site).
- The domain's leadership draft 81528 uses the same two families: the lunch page differs by colour.

## Build values (read by the Stage 2 converter)
Measured 2026-12-17 with `pick-colours.py` on the whole mock-ups (`#F9FBFB` 65 %, `#E4F2FB` 14 %, `#122E5A` 3.8 %,
`#060924` 1.9 %, `#D99121`, `#FBEBBF`, `#0E81D9`) and on crops of the buttons (`#16345F`), submit (`#0D2C57`), promo
tile (`#173460`), pill (`#FCEDC5`), tagline (`#DD8C1A`), strip band (`#E8F5FC`), help panel (`#EDF5FA`) and 13 strip
icons. The same keys as Columbia's `VARS`, so its stylesheet takes them role for role.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#0D2C57", "navy": "#16345F", "navy2": "#1E4274", "green": "#0B6CB8", "green2": "#0E81D9", "hill": "#DD8C1A", "amber": "#DD8C1A", "amber2": "#A86410", "tag": "#C27A12", "cream": "#F9FBFB", "band": "#E4F2FB", "band2": "#EDF5FA", "mint": "#FCEDC5", "line": "#D6E2EC", "ink": "#07103E", "muted": "#4A5A72", "white": "#FFFFFF", "bg": "#F9FBFB", "aqua": "#E8F5FC", "sky": "#DD8C1A", "blue": "#0B6CB8", "orange": "#C27A12"}` | Columbia's roles in Austria's colours: `deep` the dark bands (At a Glance, the side card head) · `navy` buttons · `green` (Columbia's green role: focus rings, the search icon, small links, banner icons) = Austria's blue · `hill` (Columbia's swoosh) = the amber curve line · `mint` (Columbia's banner and badge tint) = the pale gold · `band` the ice-blue bands · `tag` the tagline only |
| `PILL` | `{"bg": "#FCEDC5", "text": "#07103E"}` | the hero pill and the At a Glance pill: pale gold, dark text (the mock-up's; Columbia's was green with white text) |
| `AREAS` | `[["leadership", "Leadership", "compass", "#066FC9"], ["communication", "Communication", "chat", "#FA6A55"], ["feedback", "Feedback", "dialogue", "#DA8D18"], ["networking", "Networking", "network", "#0A98A0"], ["productivity", "Productivity", "hourglass", "#066FC9"], ["learning", "Learning", "book", "#5EA647"], ["mindset", "Mindset", "mindset", "#FA6A55"], ["wellbeing", "Well-being", "heart", "#0A98A0"], ["hr", "HR & Workplace", "people", "#104181"], ["project", "Project Management", "kanban", "#066FC9"], ["sales", "Sales", "chart", "#5EA647"], ["compliance", "Compliance", "shield-check", "#DA8D18"], ["creativity", "Creativity", "bulb", "#FA6A55"], ["technology", "Technology", "monitor", "#066FC9"], ["ai", "AI & Digital", "robot", "#0A98A0"], ["customer", "Customer Service", "headset", "#5EA647"], ["finance", "Finance", "coins", "#DA8D18"]]` | the **17 areas** (Qatar's set, user 2026-12-17), in the strip's order: catalogue key, label and Style D icon = **Qatar's** (`countries/Qatar/motherpages-lunch/DESIGN.md` → Areas: compass, chat, dialogue…), icon colour = the Austria strip's own icon for that area (blue, coral, amber, teal, green, navy); icon fills and pill dots only, never text |
| `TEXT` | `{"#066FC9": "#0661B0", "#FA6A55": "#C0392B", "#DA8D18": "#A86410", "#0A98A0": "#077A80", "#5EA647": "#3F7F2C", "#104181": "#104181"}` | each area colour's text form (≥ 4.5:1 on white and on the ice band) for labels on tints |
| `FONTS` | `{"head": "Plus Jakarta Sans, Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `RADIUS` | `"16px"` | cards (Columbia's stylesheet keeps its own tokens) |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-17: navy `#16345F` on the page 12.0:1, on the ice band
10.9:1, white on navy 12.4:1; white on deep `#0D2C57` 13.9:1; ink `#07103E` on the page 17.5:1, on the gold pill 15.7:1;
blue `#0B6CB8` text 5.5:1 on white, 4.8:1 on the ice band; muted `#4A5A72` 6.7:1 / 6.1:1; amber `#DD8C1A` on deep 4.6:1
(text allowed there). The mock-up's tagline amber `#DD8C1A` is 2.6:1 on the page, so the tagline uses `tag` `#C27A12`
(3.3:1, **large bold text only**, ≥ 24px bold, as Columbia's); small amber text is `amber2` `#A86410` (4.5:1). The bright
icon colours (blue `#066FC9` 4.9, coral 2.8, amber 2.4, teal 3.3, green 2.8 on white) are icon fills only; their text forms
are in `TEXT`.

**Against the leadership draft 81528** (`motherpages-leadership/DESIGN.md`: wine `#8E192A` buttons and eyebrows, gold
`#C9973F`, teal links, warm off-white): the lunch page has **no wine**: navy buttons, ice-blue bands, a pale gold pill and
amber accents.

## One row per section (Columbia's layout in this look)
| Section | Look |
|---|---|
| Hero | the page colour: left the pale gold pill "Lunch & Learn Topic Directory", H1 in ink heavy sans ("in Austria" on its own line), the amber tagline "Short. Relevant. Impactful.", a 2–3 line intro, buttons **Explore All Topics →** (navy) and **Request a Proposal** (outlined navy), no search (Columbia Tweaks 1); right the photo IMG-01 to the page edge, its **curved left edge with the thin amber line and three navy dots** (the mock-up's, in place of Columbia's green hill swoosh), no rounded top-right corner (Columbia Tweaks 3) |
| Area strip | a page-width band of its own (`section#mlt-areas`) under the hero (Columbia Tweaks 1, Czech Republic Tweaks 5): ice blue `#E8F5FC` as the mock-up, a 3px navy-and-amber rule on top; **Qatar's 17 categories** in centred rows of 9 · 6 · 4 · 3, each **Columbia's polished tile** (64px squircle, a soft area-colour gradient, a thin ring and a coloured glow; chosen = solid area colour with a white icon), the label centred under it, no count |
| Library | white band: H2 "All Lunch & Learn Topics" with "(232)" in blue, the short amber rule, one line · **Columbia's catalogue** (Qatar's family pattern): white search field (blue magnifier and focus ring) with "Showing n–m of N", the 17 area pills in one sideways row with arrows (area dot, pale gold count badge, chosen pill navy), fixed 216px talk cards (4 / 3 / 2 / 1 columns) each with an **SVG icon banner** (blue / navy / amber icons on pale gold or ice blue, by turns), **Pager B** (7 fixed slots, the current page a navy disc) |
| Help cards | the page colour: 3 white cards (1px line, 16px corners), each an icon (blue magnifier with amber rays, coral-and-teal ruler and pencil, blue calendar: the mock-up's) on a tint tile beside a bold H3 and 2 lines; the centred navy button **Explore Customised Corporate Training →** |
| At a Glance | **Columbia's At a Glance** in place of the mock-up's facts strip (user, 2026-12-17): deep navy band with BG-02 fading in from the right, the gold pill "At a Glance", white H2 "230+ Topics. Countless Learning Possibilities.", one line, the amber rule, the profile grid (6 facts, full-colour icons on tint squares), "How a lunch talk works" as four numbered glass steps |
| Get in Touch | the ice band: left **Columbia's form card** (white, "Get in Touch" heavy ink with the amber rule, one line, form 81658, full-width navy submit, the privacy line without a link); right **Columbia's photo card** (user, 2026-12-17): the photo IMG-03 taking the rest of the form's height over a deep navy foot (amber eyebrow "Lunch & Learn in Austria", white H3 "Talks that fit into your team's day", one line, the phone and email); as tall as the form |
| Footer | the site's own footer (Astra / Elementor `#colophon`, the global KTI footer), as the leadership page |

## As built (Stage 2, 2026-12-17)
`from-columbia.py` on Columbia live 595: the strip is `section#mlt-areas` (ice `#E8F5FC`, navy-and-amber rule); the hero photo is masked to a curved left edge (an SVG mask, `preserveAspectRatio=none`) with `.mlt-hcurve` beside it (the amber line, dots navy · amber · navy; 50% / 42% wide, hidden ≤767px); help icons magnifier `#066FC9` · set-square `#FA6A55` · calendar `#104181`; At a Glance icons book · clock · monitor · cap · map-pin · chat in blue · amber · teal · navy · green · coral; library banners blue / navy / amber on pale gold or ice blue.

## Section backgrounds (U37, U38: edge to edge, square)
Hero page colour · area strip ice · library white · help page colour · At a Glance deep navy (photo) · Get in Touch ice.
Cards inside keep 16px corners.

## Selectors (for `kti.report` filters, Columbia's)
Library `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`. Area strip tiles `.mlt-cat`.
