# Czech Republic design system (cz.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-14. Two sources (user, Intake command 2026-12-14: *"Use the finished
Leadership/Corporate Mother Pages as inspiration for the design look"*):
- **Structure and parts:** this page's **own lunch mock-ups** (`templates/template-1.png`, `template-2.png`, from
  `~/Downloads/Czech Republic Mother Pages Lunch Talks/`; slices in `templates/sections/`): the same six parts as
  Portugal and Mauritius (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), and, by default, the signed-off
  lunch layout those two pages reached in review (8 areas, area cards in the hero, the directory list, the facts band;
  `countries/Mauritius/motherpages-lunch/DESIGN.md` → Changed in review). Section map → open question 1.
- **The look:** the domain's two finished mother pages, the leadership page **5823** and the corporate hub **41** (both
  rebuilt 2026-12-10 outside this project as block-editor `wp:html` pages on one `.kcz` stylesheet; seen 2026-12-14 at
  1440). The lunch page joins that family: the same fonts, palette, section tints, cards and buttons. Its own parts
  (search, area cards, the library, the facts band) are drawn in that language. **Never copy the `.kcz` CSS** (read the
  values, write the rules: `.mlt-page` / `mlt-…`).
- The mock-ups' own palette (`pick-colours.py`, 2026-12-14: near-white `#FAFCFD`, pale aqua `#DBF3F7`, navy `#02325E` /
  `#051F44`, cream `#FBEFDD`, turquoise and orange accents) is **not** used: the family's values below replace it
  (navy → the family navy, turquoise → teal, orange → gold, the navy buttons → the family's red primary buttons).

## Feel (the family, as on 5823 and 41)
Confident and editorial: a **deep navy hero** with the photo to the right edge, a white serif H1 with **"in Czech
Republic" in gold**, red primary buttons and outlined white secondary ones, a row of small fact chips under the hero
copy; below, sections alternate **white · cream `#fbf6ee` · sky `#eaf4fb`** with one deep navy band; **red uppercase
eyebrows** (small, tracked) over **navy serif H2s**; white cards with 14px corners and a soft navy shadow; small
uppercase **category pills** in teal, red, gold and blue; navy CTA band with a red icon disc. The Czech flag colours
(red `#d7141a`, blue `#11457e`) appear in small doses (pills, rules), never as large fills.

## Fonts
- Headings (H1, H2, card titles, figures): **Merriweather** 700 / 900 (the family's; the pages load it themselves from
  Google Fonts).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (loaded by Astra).
- Eyebrows: Inter 700, 12–13px, uppercase, letter-spacing .12em, red (on light) or gold (on navy).

## Build values (read by `build-page.py`)
The family's values, read from 5823 / 41 (`.kcz` custom properties and most-used colours), 2026-12-14. Keys as
Mauritius / Portugal (`deep`, `navy`, `orange`…) so the signed-off lunch builder can take them; the family's own names in
the last column.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#0c2038", "navy": "#122e4d", "navy2": "#0f2a4d", "red": "#b3162f", "red2": "#8e1126", "blue": "#1f6aa5", "czblue": "#11457e", "orange": "#b3162f", "gold": "#f2b632", "gold2": "#c27f0c", "teal": "#11707a", "sky": "#eaf4fb", "cream": "#fbf6ee", "aqua": "#eaf4fb", "bg": "#ffffff", "band": "#fbf6ee", "band2": "#eaf4fb", "line": "#e2e8f0", "ink": "#152238", "muted": "#46536a", "white": "#ffffff"}` | the wrapper's colour variables (`orange` = the lunch builder's accent slot → the family red; `gold` only on navy or as icon fill) |
| `AREA` | `{"leadership": "#b3162f", "communication": "#11707a", "productivity": "#1f6aa5", "project": "#c27f0c", "learning": "#11457e", "wellbeing": "#8e1126", "hr": "#0f7a6c", "sales": "#9a6408"}` | the 8 shown areas' colours (icon fills, number chips, card edges) |
| `PILL` | `["#b3162f", "#11707a", "#9a6408", "#1f6aa5", "#11457e", "#8e1126"]` | count pills / chips with white 12px bold text (all ≥ 5:1) |
| `FONTS` | `{"head": "Merriweather, Georgia, serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `SHADOW` · `RADIUS` | `0 6px 22px rgba(18,46,77,.08)` · `14px` | cards (the family's `--sh`, `--r`) |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-14: white on red `#b3162f` 6.8:1 · on teal `#11707a` 5.8:1 ·
on blue `#1f6aa5` 5.7:1 · on navy 13.8:1 · on dark gold `#9a6408` 5.0:1; gold `#f2b632` on navy 7.6:1 (the H1's "in Czech
Republic", eyebrows on navy); navy on sky 12.4:1; muted `#46536a` on white 7.8:1, on cream 7.2:1; red on cream 6.4:1.
The family's bright gold `#c27f0c` is 3.3:1 on white: **icons and large figures only**, never small text (`#9a6408` for
pills).

## One row per section (the default layout: question 1, A)
| Section | Look |
|---|---|
| Hero (+ area cards) | deep navy band (`deep` → `navy` gradient), photo IMG-01 to the right edge fading into the navy on its left (as 5823); left: pill "Lunch & Learn Topic Directory" (sky with navy text, or gold eyebrow style), H1 white Merriweather 900, "in Czech Republic" gold on the second line, tagline "Short. Relevant. Impactful." in gold, 2-line intro in `#dbe5f1`, the search field (white, magnifier, square red search button) with its suggestion list, buttons **Explore All Topics →** (red) and **Request a Proposal** (outlined white); under them the family's fact chips row. The 8 **area cards** (white, tinted icon square in the area colour, name, "n topics", arrow, a 3px area-colour foot) overlap the hero's foot onto white |
| Library | cream band: red eyebrow "Explore the library", navy serif H2 "All Lunch & Learn Topics", one line; the areas down the left (8 buttons with counts, the active one navy with a red edge), the talks as numbered rows (number in a 32px chip of the area colour, 60px rows, 8 a page), arrows + dots; search within topics; no-match line with reset |
| Help cards | white band: 3 white cards (1px `line` border, 14px corners) with a Style D banner each (target in red, sliders in teal, people in gold), Merriweather H3, 2 lines; the middle card wider (Mauritius B2); the centred red button **Explore Customised Corporate Training →** |
| Facts | deep navy band with the Prague photo BG-02 fading in from the right (the Mauritius "E" layout): gold pill, white serif H2, red rule, the profile grid (icon square · label · value: 230+ topics, 30–120 minutes, onsite / virtual / blended, industry experts, practical & relevant, 500+ organisations, 10+ locations) and the 8 areas as frosted rows |
| Get in Touch | sky band: left the white form card (Merriweather "Get in Touch", form 9301, red full-width submit, privacy line without link); right the navy card (contact tiles: phone, email, website; next steps; four real talks as chips), level with the form |
| Footer | the site's own footer (Astra / Elementor), as 5823 and 41 |

## Motifs (SVG / CSS, no images)
- ~~Prague skyline line art~~: **not drawn** (Stage 2, 2026-12-14): `design-rules.md` U22 bans drawn skylines and
  landmarks; Prague shows only in the photos (BG-02).
- A thin tricolour rule (white · `czblue` · `#d7141a`, 3px) under the library H2, as the family's short red rule.
- Area and help icons: SVG Style D (`shared/icons/`), filled in the area's colour.

## Section backgrounds (U37, U38: edge to edge, square)
Hero navy · library cream · help white · facts navy (photo) · Get in Touch sky. Cards inside keep 14px corners.

## Areas (the page shows all 17 since 2026-12-16, Tweaks 5: Qatar's; before, 8)
Qatar's 17 (`countries/Qatar/motherpages-lunch/DESIGN.md` → Areas), one per catalogue area (`talk-catalogue.md`), on
the category band, the library pills and cards; tones cycle the 8 `AREA` colours in this order (no two neighbours alike):
Leadership (16, compass) · Communication (17, chat) · Feedback (8, dialogue) · Networking (21, network) · Productivity
(18, hourglass) · Learning (25, book) · Mindset (19, mindset) · Well-being (19, heart) · HR & Workplace (24, people) ·
Project Management (18, kanban) · Sales (11, chart) · Compliance (9, shield-check) · Creativity (8, bulb) · Technology
(4, monitor) · AI & Digital (6, robot) · Customer Service (6, headset) · Finance (3, coins). 232 in all.

### Before Tweaks 5: 8 areas
As Mauritius's `GROUPS` (user, Mauritius Tweaks 1, 2026-12-08: *"Please reduce. It's too many."*): Leadership &
Management (16) · Communication & Relationships (communication, feedback, networking: 46) · Productivity & Time (18) ·
Business, Projects & Technology (project, technology, finance: 28) · Learning, Thinking & Creativity (33) · Mindset &
Well-being (38) · Workplace, HR & Compliance (33) · Sales & Customer Service (20). 232 in all.

## As built (Stage 2, 2026-12-14; draft 9302)
The page is Mauritius live 49 (the signed-off layout A) put into this look by `from-mauritius.py`. The wrapper's
variables keep Mauritius's slot names with the Czech values (`VARS` above plus `red`, `red2`, `czblue`, `gold2`): `orange`
= the family red, `sky` = the light accent on navy (Mauritius's turquoise slot) = gold `#f2b632` (the hero pill, the
"At a Glance" pill, steps and chips on the navy card), `aqua` / `band` = light hover tints, `bg` = white. Panels: the
library = cream (`#f8f0e3` → `#fbf6ee` → `#fdfaf5`), Get in Touch = sky (`#e2eef8` → `#eaf4fb` → `#f4f9fd`). A
"Czech Republic layer" at the end of the style block holds the navy hero (deep → navy, a faint blue glow), the white H1
with the gold second line (Merriweather 900, `clamp(32px,3.1cqi,46px)`, 2 lines at 1440), the gold tagline, red filled
buttons and search button (submit too), the outlined white second button, the hero chips (3), the photo's long left fade
(smootherstep to 55%) and foot fade, and the tricolour rule under the library H2. Card text, list items and labels stay
Inter.

## Changed in review
- **Tweaks 1 (user, 2026-12-14):** hero controls in three rows: search (navy submit button, so red is only the primary
  action) · the two buttons one size (212 × 52px; stacked full width ≤1100px) · a gold small-caps meta line
  `232 topics · 30–120 minutes · onsite, virtual or blended` (two lines ≤1100px) in place of the fact chips; no "Try:"
  row; the badge is the hero's only pill. Get in Touch: H2 at the navy card's H3 size (Merriweather 800, max 36px) with a
  muted 16px lead line. Navy card steps: gold connector line fading out, glow rings, lead-ins on their own line. Help
  cards: no "Tailored to your team" tag on the middle card.
- **Tweaks 1 follow-up (user, 2026-12-14):** the hero section's background is the library's cream `#F8F0E3` (the area
  cards' lower half sat on white: *"I don't want to see it"*); the library has no top border under it. Options on the
  draft until the pick: the hero meta line and the enquiry side card (`review-notes.md`).
- **Tweaks 1 picks (user, 2026-12-14):** hero meta line = three items with gold line icons (book, clock, screen) and white
  15px text, no pills, no gold text. Enquiry side card = a **light white card** (1px line border, 14px corners, soft shadow)
  with the tricolour top edge, red eyebrow, navy serif H3, contact rows divided by lines with red icons on a pale-red
  square, red numbered steps on a fading red line, outlined chips that turn red on hover; level with the form card. The
  navy "We're here to help" card is gone.
- **Tweaks 2 (user, 2026-12-14):** the area cards no longer overlap the hero's foot (*"they look sandwiched"*): they sit
  **inside the navy hero**, under the copy and photo, after a thin white-12% divider and a gold uppercase "Browse by
  area" label, as dark glass tiles (white 6% fill, white 14% border, white icon squares, white names, area-colour foot
  bars). The navy gradient is on the whole hero section; the cream library starts right under it. (Replaces the cream
  hero background of the Tweaks 1 follow-up.)
- **Tweaks 3 (user, 2026-12-14):** the two hero buttons together as wide as the search bar (2 × 264px + 12px gap = 540px);
  no divider and no "Browse by area" label over the area cards (the list keeps it as its `aria-label`), the cards 32px
  under the meta line; the hero photo (stand-in 6640, near square) runs the full height of the hero, copy and cards, dimming
  to 38% at the foot, its width rounded to a whole pixel; the area cards as darker glass (navy 62%, 8px blur) over it.
  Options on the draft until the pick: area icons, the library's talk display, the side card's last block
  (`review-notes.md` → Tweaks 3).
- **Tweaks 3 picks (user, 2026-12-14):** area icons **B**: 24-grid line glyphs (flag on a summit, speech bubbles, stopwatch,
  rising chart, bulb, sprout, shield, headset) in white on a solid area-colour tile with a soft gradient; the library's
  area list uses the same glyphs in the area colour. Side card **C** as the card's foot: a navy panel edge to edge at the
  bottom, growing to the form's foot (232 in gold + line, "Browse all topics →" on a divider, tricolour edge). The
  **library** (after five rounds of options, user picked M): the family catalogue, as the leadership page 5823 and the
  corporate hub 41 browse their courses: a navy band with the search (one fixed width) and "Showing 1–12 of n talks" (gold figures,
  in a fixed 230px slot; no tricolour edge: user, 2026-12-14), area filter chips with colour dots (navy when on), four columns of cards (3 ≤1100px, 2 ≤900px, 1 on phones),
  12 a page (6 on phones), numbered pages "‹ Prev 1 2 … 20 Next ›" + "Page n of N". Card, **one fixed size (216px)**: a
  116px head tinted in the area colour with the name in Merriweather (at most three lines) and one of six small marks in
  the area colour; below, the area name in small capitals (one line) and an outlined "View Talk →" that fills navy on
  hover. No brand line, no description. The old list stays as the engine the hero drives, hidden once the script runs.
- **Tweaks 3 follow-up (user, 2026-12-14):** the hero button row sits 12px under the search and 12px above the meta line.
- **Tweaks 4 (user, 2026-12-14; live 86):** the library's search bar is **option B**, a light card in place of the navy
  band: white, 1px line border, 16px corners, soft shadow, a 4px red left edge; a pale grey `#f3f6fa` field (58px, 10px
  corners, navy magnifier, a round ✕ while there is text) that turns white with a navy border on focus; on the right,
  the field spans the card; the match count is not shown (follow-up, user, 2026-12-14: screen readers
  still hear it). Enquiry form: Name and Email side by side whenever the form container is ≥420px wide (stacked on phones).
- **Tweaks 5 (user, 2026-12-16; live 86):** *"Follow Qatar's implementation of its Lunch Talk Topics. Specifically the
  Category icons and its library. Afterwards, follow Columbia's implementation of its At a Glance section. Make sure the
  Category icons are in its own section and beautify them. Make sure they are also center aligned. And remove mlt-hmC
  from the hero."* Made by `qatar-library.py` (a record of the round). **Hero:** pill, H1, tagline, intro, the two
  buttons; no meta line (`mlt-hmC` and its rules gone), no area cards. **Category icons:** a **section of its own**
  under the hero (`section#mlt-areas`, white, a 3px blue-and-red rule on top, a line under it): **Qatar's 17
  categories** (its labels and Style D icons, *Areas* below) as Columbia's polished tiles (64px squircle, a soft
  gradient of the area colour, thin ring, coloured glow; hover lifts; chosen = solid colour, white icon), centred rows of
  9 · 6 · 4 · 3, labels centred under the tile, no count (the count in the `aria-label`); a tile sets the library's area
  and scrolls to it. **Library:** Qatar's family catalogue (as Columbia carries it): white search field (red magnifier
  and focus ring) with "Showing n–m of N topics" under it, the area pills in one sideways-scrolling row with arrow discs
  (dot in the area colour, pale rose `#FBEDEF` count badge, the chosen pill navy), fixed 216px talk cards (4 / 3 / 2 / 1
  columns) whose banners use the site palette (icon red / navy / gold on pale rose or sky, label red or navy),
  **Pager B** (7 fixed number slots, the current page a navy disc), the H2 count "(232)" in red; the plain list
  `ol.mlt-src` behind it. The Tweaks 3/4 catalogue (search card B, chips, numbered pages), the hidden directory and the
  promo tile are gone. **At a Glance:** Columbia's: H2 "230+ Topics. Countless Learning Possibilities." with the line
  "Short sessions. Practical ideas. Flexible delivery.", the profile grid kept, then "How a lunch talk works": four
  numbered glass steps (gold number discs) in place of the 8 area rows. Report filters:
  `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.
