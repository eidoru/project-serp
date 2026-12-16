# Columbia design system (columbia.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-16) from the 7 Columbia mock-ups (`templates/`, slices in `templates/sections/`). The
current look only. Palette from `pick-colours.py templates/*.png` (below), never by eye.

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Nigeria's** (the starter: card radius and shadow, buttons, spacing, table, accordion, FAQ
  mechanics) in the Columbia palette. Each section's shapes are redrawn from its mock-up, not the starter's components
  (`LEADERSHIP-PAGE.md` → Each domain its own sections).
- **Type:** the mock-ups' H2s are heavy **uppercase** geometric sans (FEATURED COURSES, BROWSE ALL LEADERSHIP COURSES):
  **Plus Jakarta Sans 800**, uppercase, slight letter-spacing, near-black; the H1 the same weight in sentence case
  (white on the green hero); card titles Plus Jakarta Sans 700; every text **Inter**. Both fonts are already loaded by
  the site.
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
- **CTA (§21):** deep-green band, copy left, photo right (IMG-06), facts row with icons, yellow + white outline buttons,
  the 4 service points in a pale strip under it.
- **Dropped:** all statistics, the stars and ratings, portraits, the brochure band, the case-study result tiles, the
  "Read the Article" links, the logo / top bar and the mock-up footer, section numbers.

## Section looks (from the mock-ups)
| § | Slice | Look |
|---|---|---|
| 1 hero | 1-s01 | green panel left (the user's drawn edge, Tweaks 1), photo right, Qatar's white fact strip straddling the foot |
| 2 what | 1-s02 → Qatar | Tweaks 1 (user: "follow the style of Qatar's but adapt to Columbia"): copy left, 2 × 2 white capability cards right (tinted icon square), the facts panel (3 × 2 mini-cards, white-to-mint gradient, green-to-yellow top line), centred link |
| 3 problems | 1-s03/04 | 6 white cards 3-up: big coloured icon, tag pill, bold question, line, pale-blue course link pill; pale-yellow band |
| 4 featured | 2-s01 | 6 white cards 3-up: icon left, tag pill, title, line, meta row, centred "View Course" pill |
| 5 catalogue | 2-s02 | accordion: open area on mint with 4 course cards; closed rows white with icon, name, green count pill, chevron |
| 6 pathways | 2-s03 | 3 tinted cards (green / blue / pink), level pill, 3 numbered rows; the legend bar under them |
| 7 compare | 3-s01 | table: tinted column heads with icons, row labels left, chip row, stacked cards on phones |
| 8 journey | 3-s02 | 5 tinted step cards with numbered circles and chevrons + Outcomes panel; green band with photo |
| 9 skills | 3-s03 | 6 tinted cards 3-up, icon left |
| 10 applications | 4-s01 | 6 white cards 3-up, icon + title + line + 3 green ticks; centred yellow button |
| 11 local | 4-s02 | 4 white cards; a wide photo strip + 2 fact tiles (green, yellow) |
| 12 delivery | 4-s03 | 5 step cards with numbered circles and chevrons + "What You Can Expect" panel |
| 13 formats | 5-s01 | table with pastel benefit pills + "at a glance" panel; pale-yellow band |
| 14 custom | 5-s02 | 2 lists (green head / orange head) + a 5-point strip with dividers; centred button |
| 15 facilitators | 5-s03/04 | 6 white cards 3-up, icon left; pale-yellow line strip |
| 16 testimonials | 6-s01 | 3 quote cards with coloured quote marks and tinted borders; logo + organisation; centred yellow button |
| 17 practice | 6-s02 | 3 cards, photo head, tinted pill, title, text, a tinted facts foot |
| 18 insights | 6-s03 | 5 small cards 5-up, coloured icon, title, line (no links) |
| 19 related | 7-s01 | 6 white cards 3-up, tinted icon square, title, line, chevron circle |
| 20 FAQ | 7-s02 | two columns of five (the product's FAQ), group order from the mock-up |
| 21 CTA | 7-s03 | green band + photo, facts row, 2 buttons, service strip |

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-16): background `#F9F9F8` (72 %), mint
`#E3EEE3`, deep green `#0A4535`, cream `#FDF2DB`, text `#05060A` / `#16191F`, pale blue `#DBEBFC`, yellow `#FCD253`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0A4535", "ink": "#16191F", "a": "#FCD253", "b": "#E3EEE3"}` | the page wrapper's colour variables: deep green, text, yellow, mint |
| `ROT` | `["green", "orange", "red", "blue", "purple", "yellow"]` | icon / card colour rotation (the mock-ups' order) |
| `TONES` | `{"green": ["#1E9E57", "#E5F3E8"], "orange": ["#F08A24", "#FDEEDD"], "red": ["#E5484D", "#FCE8E6"], "blue": ["#2F7DE1", "#DBEBFC"], "purple": ["#8B5CF6", "#EEE6FA"], "yellow": ["#D99A00", "#FDF2DB"], "teal": ["#14A3A1", "#DFF3F2"], "sun": ["#FCD253", "#FDF2DB"]}` | each tone: the icon colour, the card tint (Stage 2: the mock-ups' icon and pastel colours; "sun" = the yellow icons on green) |
