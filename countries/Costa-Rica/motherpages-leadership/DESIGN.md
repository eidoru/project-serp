# Costa Rica design system (costarica.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-16) from the 7 Costa Rica mock-ups (`templates/`, from `~/Downloads/Costa Rica Leadership/`;
slices in `templates/sections/`). The current look only.

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Nigeria's** (starter: card radius and shadow, buttons, spacing, table, accordion and FAQ
  mechanics) in the Costa Rica palette below, as Greece and Portugal ended (`LEADERSHIP-PAGE.md` → Stage 2: settle the
  look at Intake).
- **Type:** heavy, tightly tracked geometric sans headings, as drawn: **Plus Jakarta Sans** 800 for H1/H2 and card
  titles, **Inter** for every text. Both already load on the site (`DOMAIN.md` → Theme fonts).
- **Section heads:** the mock-ups draw a big dark H2 with no eyebrow; the checklist wants an eyebrow: a small pale-green
  pill (`#DDF5DE`, green text), the hero's own "LEADERSHIP TRAINING IN COSTA RICA" pill style, then the H2 and the intro.
- **Sections (U37, U38):** full-width, square-cornered, each its own light tone, never the same as its neighbours: the
  mock-ups' white panels on a cool off-white page, with mint `#E6F3E8`, pale blue `#E3EEF2`, blush `#FAEEF6` and warm cream
  for alternate sections (`SECBG` in the builder); the light hero, the deep-green CTA.
- **Hero:** light: copy left (pill, H1 two lines, orange subtitle two lines, intro), photo right fading into the page;
  2 buttons (deep-green solid, green outline, 10px corners); 4 white fact tiles with coloured icons along the foot; the
  mock-up's **rolling green hills** wave along the hero's bottom edge (signature motif, CSS/SVG, behind content, U24).
- **Cards:** white, 12–14px corners, soft shadow, coloured tag pills in solid accent with white capitals (FOUNDATION,
  COMMUNICATION, START, MANAGE…), the multi-colour icon set (green · blue · orange · purple · magenta) of the mock-ups.
- **Card titles (Tweaks 3, user):** two lines in the skill, facilitator and example-programme cards; card lines 2 lines (§2, §11, §19), 3 in §15.
- **Icons:** SVG Style D (`shared/icons/`, `kti_cardart.py`), each drawn for its own topic, in the five accents.
- **Card bands (§3, §6, §9, §10, §13, §14, §15, §20; user, Tweaks 2 2026-12-16: every centred row a band, an exception to U39 on this page):** pale-mint strips on the content width, 16px corners,
  a green line icon, a bold title, one line, a deep-green button on the right; §9's carries the green-hills edge.
- **Tables (§7, §13):** deep-green head (`#036149`), §7's course columns each in its accent (green · blue · orange ·
  purple), pale row tints; stacked cards on phones.
- **CTA (§21):** deep-green band over a rainforest-hills photo (BG-01) under a green overlay, centred copy, white solid +
  white outline buttons, 4 service points in a row with yellow icons. The mock-up's legal footer line is not built.
- **Kept from the mock-ups:** the green-hills wave (hero foot, §9 band, §15 band, CTA), the coloured tags, the numbered
  circles with arrows (§8), the step cards with arrows (§12, §14), the level colours (Foundation green · Intermediate
  blue · Advanced purple).
- **Optional (open question 1):** the tropical leaves and heliconia flowers at the corners of §16, §18 and §19's brochure
  band: small decorative image slots or dropped (default: dropped; Greece's user removed leafy decorations).
- **Dropped:** all statistics (500+, 1,000+, 30+, 92 %, 4.8/5), the stars, the reviewer photos and names, the brochure band,
  the mock-up footer line, any section numbers, the logo / top bar.
- **Map:** none (the mock-ups show none).

## Section looks (from the mock-ups)
| § | Mock-up | Look |
|---|---|---|
| 1 hero | 1-s01–s02 | light, copy left, photo right, 4 fact tiles along the foot, green hills edge |
| 2 what is | Qatar's (Tweaks 1, user 2026-12-16) | copy left (pill, H2, 3 paragraphs); right: 2 × 2 capability cards (pastel icon chip, title, line); under both a mint facts panel with a green-to-orange top line, 6 one-line mini-cards 3 × 2 with icon chips; a centred course-count link |
| 3 problems | 1-s04 | 6 cards 3 × 2: coloured icon left, tag pill (START · MANAGE · DEVELOP · INFLUENCE · PERFORM · TRANSFORM), bold 2-line problem, line, "View relevant course →"; card band |
| 4 featured | 2-s01 | 6 cards 3 × 2: big coloured icon left, area tag pill, title, line, audience + level line, "View Course →" |
| 5 catalogue | 2-s02, Tweaks 4–7 (user) | accordion (bars 74px): open area = deep-green head (icon, name, count pill, chevron), intro line, course cards 4 across (3 below 1300px, 2 below 1000px, 1 below 700px), one fixed size (268px): a simple 120px banner (a tint of the area's colour, the course's own icon), the name, a 2-line line under it, View Course; closed areas as rows with icon, name, count pill |
| 6 pathways | 2-s03 | 3 tinted cards (green · blue · purple), icon + title, line, 3 numbered courses with level, pathway foot bar; level guide strip |
| 7 compare | 3-s01 | table: deep-green "Aspect" column with icons, 4 course columns in the accents |
| 8 journey | 3-s02 | 5 numbered circles joined by arrows over 5 step cards; Outcomes panel (mint, green ticks) right |
| 9 skills | 3-s03 | 6 cards in a row: icon, tag pill, title, line; band "From knowledge to capability" with the hills edge |
| 10 applications | 4-s01 | 6 cards 3 × 2: icon + title, 4 green-ticked lines; centred deep-green button |
| 11 local | Tweaks 3–4 (user) | two equal columns: photo left as tall as the right; right: 4 point cards 2 × 2 (one height, line under the title) + 2 white stat cards with a coloured top edge |
| 12 delivery | 4-s03 | 5 step cards with orange arrows; "What you can expect" mint panel right |
| 13 formats | 5-s01–s02 | table (format with icon · duration · best for · delivery pills · key benefit); band "Help me choose the right format" |
| 14 custom | 5-s03 | 2 panels: What stays standard (mint) · What we customise (blush); 5 step cards with arrows; button → Customized page |
| 15 facilitators | 5-s04–s05 | 6 cards in a row: icon, title, line; band "The right facilitator for your team" with the hills edge |
| 16 testimonials | 6-s01 | 3 quote cards (no stat tiles, no photos, no stars): logo, quote, name |
| 17 practice | 6-s02 | 3 cards: a header with the title on it, then 4 labelled rows (Challenge · Audience · Solution · Application) with icons |
| 18 insights | 6-s03 | 5 tinted cards in a row (mint · blue · cream · lilac · blush): icon, title, line |
| 19 related | Tweaks 3–5 (user) | 6 link cards 3 × 2: a light pastel Style D banner on top (waves, the icon in the card's colour), title, 2-line line, the arrow centred |
| 20 FAQ | 7-s02, Tweaks 4 (user) | the starter's two columns of five; each question in its group's colour (green · blue · purple · orange: a left edge, tinted number disc and chevron); band "Still have a question?" |
| 21 CTA | Tweaks 2–5 (user) | deep green, the copy left (small yellow eyebrow, H2, line, white + outline buttons), BG-01 on the right half fading into the green; the 4 service points in a full-width bar along the bottom edge, 4 equal on the content width |
| footer | — | the site's own footer (the global KTI footer, `DOMAIN.md` → Notes) |

## Palette (sampled 2026-12-16)
`pick-colours.py templates/*.png --md`: `#FAFBFB` page (72.7 %), `#034B38` deep green (2.4 %), `#E3EEF2` pale blue,
`#E1EEE3` mint, `#046B51` green 2, `#04050B` / `#080A21` text. Accents sampled from the pixels: buttons `#00543E` /
`#004734`, table head `#036149`, CTA band `#005841`, footer strip `#002D27`; Foundation / green `#2D9035` (tag `#2DA143`),
blue `#147CBE` (tag `#509BE6`), orange `#EE7223` (tag `#FC9407`), purple `#9F49AF` (tag `#AA2FB9`), magenta `#B722A7`;
hero subtitle orange ≈ `#E2661A` (from anti-aliased text); eyebrow pill `#DDF5DE`; panels mint `#EAF6EB`, blush `#FAEEF6`.

## Build values (read by `build-page.py`)
Key names are the starter's (Nigeria's): `deep` = the dark brand colour, `green` = its mid tone, `amber` = the button /
highlight colour on this site, `blue` = the pale tint.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#00543E", "green": "#046B51", "green2": "#036149", "navy": "#0B1B2B", "ink": "#2B3442", "mut": "#5B6470", "bg": "#FAFBFB", "tint": "#E6F3E8", "blue": "#E3EEF2", "line": "#DDE6E3", "amber": "#E2661A", "leaf": "#2D9035", "sky": "#147CBE", "orange": "#EE7223", "purple": "#9F49AF", "magenta": "#B722A7", "chipF": "#DDF5DE", "chipI": "#DCEBFA", "chipA": "#F1E1F5", "blush": "#FAEEF6", "eyebrow": "#1E7A36"}` | the page wrapper's colour variables |
| `ROT` | `["leaf", "sky", "orange", "purple", "magenta"]` | icon / tag colour rotation (the mock-ups' order) |
| `FONTS` | `{"head": "Plus Jakarta Sans", "body": "Inter"}` | Google Fonts (both already on the site) |
