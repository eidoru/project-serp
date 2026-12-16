# Columbia design system (columbia.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-16) from the 7 Columbia mock-ups (`templates/`, slices in `templates/sections/`). The
current look only. Palette from `pick-colours.py templates/*.png` (below), never by eye.

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Nigeria's** (the starter: card radius and shadow, buttons, spacing, table, accordion, FAQ
  mechanics) in the Columbia palette. Each section's shapes are redrawn from its mock-up, not the starter's components
  (`LEADERSHIP-PAGE.md` → Each domain its own sections).
- **Type** (Tweaks 4 (user, 2026-12-16): the section headings were "too big" and the font disliked): section **H2s in Poppins 700, title case, 26–34px** (Google Fonts link in the page); the H1, card titles and buttons stay **Plus Jakarta Sans** 800/700; every text **Inter**.
- **Section heads:** H2 + intro as drawn (the mock-ups have no eyebrows; the checklist's eyebrow is a small green
  uppercase line above the H2, with a short yellow bar).
- **Sections (U37, U38):** full width, square corners, alternating light tones from the mock-ups' panels: off-white
  `#F9F9F8` · mint `#EEF6EE` · cream `#FDF8EC` · white; the green hero and CTA. The mock-ups' rounded section panels
  become square sections; card bands keep 16px corners on the content width.
- **Hero** (Tweaks 1, user 2026-12-16, drawn in red on a screenshot): deep-green panel (`#0A4535`) left; its edge over
  the photo is a big rounded top-right corner, a straight edge down, then flaring out under the photo's rounded foot
  (an SVG clip path in the photo box, a thin yellow line along it); white H1, yellow subtitle, white intro, yellow solid
  button + white outline button; the 4 facts in **Qatar's strip**: one white rounded strip across the content width,
  straddling the hero's foot, each fact an icon in a tinted square + a bold value + a line.
- **Cards:** white or pastel-tinted (green `#E3EEE3`, pink `#FCE8E6`, blue `#DBEBFC`, purple `#EEE6FA`, yellow `#FDF2DB`),
  14px corners, soft shadow; tag pills in the card's tint with coloured text; colourful line icons (green, orange, red,
  blue, purple, yellow), one colour each, as the mock-ups' rotation.
- **Buttons:** yellow `#FCD253` with near-black text and an arrow (primary); green outline or white outline on green;
  "View Course →" as a pale-blue pill (`#DBEBFC`, blue text) on the featured cards, as drawn.
- **Card bands (§3, §8, §13; U39):** §3 and §13: pale yellow `#FDF2DB` strips with a yellow icon, bold title, line and a
  yellow button right (as drawn); §8: the deep-green band with a yellow diagonal into the photo (BG-01).
- **CTA (§21):** a full-width deep-green band (not a card: Tweaks 2 (user, 2026-12-16)), copy left, photo right fading into the green, facts row with icons, yellow + white outline buttons, the 4 service points on the band's foot.
- **Dropped:** all statistics, the stars and ratings, portraits, the brochure band, the case-study result tiles, the
  "Read the Article" links, the logo / top bar and the mock-up footer, section numbers.

## Section looks (from the mock-ups)
| § | Slice | Look |
|---|---|---|
| 1 hero | 1-s01 | green panel left with a **straight edge at 58 %, a rounded top corner (140 px, convex) and a bottom corner that curves outwards** (the green flares right along the foot), the lighter band 18 px wider behind it (Tweaks 5–6, user 2026-12-16); photo right; Qatar's white fact strip inside the hero, at its foot |
| 2 what | 1-s02 → Qatar | copy left (3 short paragraphs whose last line ends level with the foot of the cards, Tweaks 5), 2 × 2 white capability cards right, the facts panel (3 × 2 one-line mini-cards), centred link |
| 3 problems | 1-s03/04 → T2 | 6 white cards 3-up: icon square + tag pill on top, question, a 2-line description, a slim footer (RECOMMENDED COURSE + the course name on one line + a round arrow); rows aligned (subgrid); pale-yellow band (Tweaks 2 (user, 2026-12-16)) |
| 4 featured | 2-s01 → T2 | Qatar's card: a tinted header with a large Style D icon and the area pill, the title (2-line slot), a 2-line description, a hairline, level · audience, "View Course →" (Tweaks 2 (user, 2026-12-16): "Redesign the look of the card") |
| 5 catalogue | 2-s02 | accordion (taller bars, Tweaks 6): open area on mint; course cards 4-up: a simple banner (area tint, two soft circles, the area icon, the level chip), title, a ≤2-line line (course-catalogue.md, Tweaks 6), "View course →" footer row; **phones (≤480 px)**: the bar is a grid, icon · name with the count pill under it · chevron (Tweaks 7) |
| 6 pathways | 2-s03 → T2 | 3 tinted cards, parts on shared rows (subgrid), 3 numbered courses **of the card's own level**, no level chips (Tweaks 2 (user, 2026-12-16)); the level ladder under them (title left, 3 level steps with arrows) |
| 7 compare | 3-s01 | table: tinted column heads with icons, row labels left, chip row, stacked cards on phones |
| 8 journey | 3-s02 → T3/T4 | 5 white step cards (coloured top edge, big number + icon square, title, line), chevrons centred in the gaps; Outcomes as a cream panel (heading on top, 6 two-line items: the aim + a line, Tweaks 4 (user, 2026-12-16)); the green card band with no photo, button right |
| 9 skills | 3-s03 | 6 tinted cards 3-up, icon left |
| 10 applications | 4-s01 → T4 | department cards with a tinted head (white icon square + function), a 2-line line, 3 one-line ticks on a shared row, left-aligned (Tweaks 7); "Discuss your use case" is a card band (Tweaks 4 (user, 2026-12-16)) |
| 11 local | 4-s02 → T4 | the 4 points as a 2 × 2 list of white cards left, the city photo right (rounded, full height) with the 2 fact tiles over its foot (Tweaks 4 (user, 2026-12-16)) |
| 12 delivery | 4-s03 → T2/T4 | a timeline across the width, then "What You Can Expect" as a full-width mint panel with **8 one-line ticks, 4 + 4** (Tweaks 4 (user, 2026-12-16)) |
| 13 formats | 5-s01 → T2 | the table across the width (Format · Duration · Best For · Delivery · Key Benefit), the "at a glance" points as a full-width strip of 4 under it (Tweaks 2 (user, 2026-12-16)); pale-yellow band |
| 14 custom | 5-s02 | 2 lists (green head / orange head) + a 5-point strip with dividers; centred button |
| 15 facilitators | 5-s03/04 | 6 white cards 3-up, icon square left, 2-line descriptions (Tweaks 2 (user, 2026-12-16)); pale-yellow line strip |
| 16 testimonials | 6-s01 | 3 quote cards with coloured quote marks and tinted borders; logo + organisation; centred yellow button |
| 17 practice | 6-s02 → T2 | 3 cards with a tinted Style D icon header (no photos: Tweaks 2 (user, 2026-12-16), "Use SVG icons instead for all cards") + the "Example programme" pill, title, a 3-row table, a tinted facts foot |
| 18 insights | 6-s03 | 5 small cards 5-up, coloured icon, title, line (no links) |
| 19 related | 7-s01 → T2 | 6 white cards 3-up, **one fixed size** (Tweaks 2 (user, 2026-12-16)): icon square and round arrow on top, title on one line, a 2-line description |
| 20 FAQ | 7-s02 → T2 | two columns of five numbered questions, **no group heads** (Tweaks 2 (user, 2026-12-16)), then the "Still have a question?" card band |
| 21 CTA | 7-s03 → T2–T4 | a full-width green band, not a card: copy left, photo full-bleed right fading into the green, 2 buttons side by side ("Explore Corporate Training" · "Get a Recommendation"), **no facts row** (Tweaks 4 (user, 2026-12-16)); a slim foot strip with the 4 service points, each line one line; **phones**: the copy full width, buttons stacked and wrapping (Tweaks 7) |

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-16): background `#F9F9F8` (72 %), mint
`#E3EEE3`, deep green `#0A4535`, cream `#FDF2DB`, text `#05060A` / `#16191F`, pale blue `#DBEBFC`, yellow `#FCD253`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0A4535", "ink": "#16191F", "a": "#FCD253", "b": "#E3EEE3"}` | the page wrapper's colour variables: deep green, text, yellow, mint |
| `ROT` | `["green", "orange", "red", "blue", "purple", "yellow"]` | icon / card colour rotation (the mock-ups' order) |
| `TONES` | `{"green": ["#1E9E57", "#E5F3E8"], "orange": ["#F08A24", "#FDEEDD"], "red": ["#E5484D", "#FCE8E6"], "blue": ["#2F7DE1", "#DBEBFC"], "purple": ["#8B5CF6", "#EEE6FA"], "yellow": ["#D99A00", "#FDF2DB"], "teal": ["#14A3A1", "#DFF3F2"], "sun": ["#FCD253", "#FDF2DB"]}` | each tone: the icon colour, the card tint (Stage 2: the mock-ups' icon and pastel colours; "sun" = the yellow icons on green) |
