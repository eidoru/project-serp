# Austria design system (austria.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-17) from the 7 Austria mock-ups (`templates/`, slices in `templates/sections/`). The
current look only. Palette from `pick-colours.py templates/*.png` and point samples of the mock-ups (`kti_images.read_png`),
never by eye.

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Columbia's builder** (`countries/Columbia/motherpages-leadership/build-page.py`, the
  newest signed-off one: card radius and shadow, buttons, subgrid card rows, slim course footers, the accordion, FAQ
  mechanics, the Elementor widget fix) in the Austria palette. Each section's shapes are redrawn from its mock-up, not
  Columbia's components (`LEADERSHIP-PAGE.md` → Each domain its own sections), except §5 (below).
- **§5 catalogue = Columbia's directory** (user, 2026-12-17: *"The 'Browse all courses' directory or library should
  follow Columbia's Mother Pages (Leadership)"*): its accordion, bars, course cards (simple icon banner, title, 2-line
  line, "View course →" footer), phone grid and its 5 areas, in Austria's colours.
- **Type:** H1 and section H2s heavy geometric sans, title case, navy (the mock-ups): H2s **Poppins 700** 26–34px (the
  user's choice on Columbia, Tweaks 4), H1, card titles and buttons **Plus Jakarta Sans** 800/700 (the site loads it);
  text **Inter**.
- **Section heads:** wine-red uppercase eyebrow with a short gold bar under it, navy H2, intro (as drawn).
- **Sections (U37, U38):** full width, square corners, alternating light tones from the mock-ups' panels: warm off-white
  `#F7F5F5` · pale teal `#E8F1F1` · pale rose `#F8F0F1`; the navy CTA. Faint Vienna-skyline line art behind some section
  heads in the mock-ups: decorative only (U24), left out by default.
- **Cards:** white, 12px corners, soft shadow; tinted heads or chips in rose `#F8E8EA`, teal `#DFECEB`, cream `#F9EED5`;
  line icons in wine `#8E192A`, gold `#C9973F` and teal `#1F6F72`, one colour each, in the mock-ups' rotation.
- **Buttons:** wine red `#8E192A` solid (white text) primary; wine outline secondary; links teal `#1F6F72` underlined
  with an arrow ("View Course →").
- **Card bands (§3, §9, §13, §20; U39):** every bottom row with text and a button is a **card band** (user, 2026-12-17:
  *"Any bottom headers that have a text and button in a section … should be a card band"*): navy `#0C3754` band on the
  content width, 16px corners, title (+ line) left at the band's normal padding, wine button right; **no gold diagonal**
  (user, Tweaks 1, 2026-12-17), **no photo or skyline art** (Columbia rule, 2026-12-16).
- **Icon banners, not photo banners** (user, 2026-12-17: *"Any card grids that have an image banner should be replaced
  with an SVG icon banner"*): §4's photo-topped cards get a tinted Style D icon banner (`shared/icons/`).
- **CTA (§21):** full-width navy band (never a card) over the Vienna skyline photo (darkened), centred white H2, line,
  3 points, white + wine buttons, the 4 service points on its foot.
- **Dropped:** all statistics, stars, portraits and invented reviewers, the brochure band, the logo / top bar and the
  mock-up footer, section numbers.

## Section looks (from the mock-ups)
| § | Slice | Look |
|---|---|---|
| 1 hero | 1-s01 | warm off-white, copy left (wine eyebrow, navy H1, bold subtitle, intro, wine + outline buttons); photo right, **full-bleed to the screen's right edge and the row's full height** (min(80vh, 680px)), a white 12px card border with the gold frame peeking out left, top and bottom (Tweaks 1); 4 white fact tiles in a row under both (icon + value + line) |
| 2 what | 1-s02 | pale teal; 3 paragraphs left, 2 × 2 tinted capability cards right (rose, teal, cream, rose); a row of 6 white fact cards (icon, title, 3 lines); the "Available courses" link |
| 3 problems | 1-s03/04 | pale rose; 6 white cards 3-up: tag pill, icon left, question, 2-line line, the slim course footer; navy card band |
| 4 featured | 2-s01 | warm off-white; 6 cards 3-up: tinted icon banner with the area pill (was a photo), title, 2 lines, audience · level row, "View Course →" |
| 5 catalogue | 2-s02 | pale teal; **Columbia's directory** (accordion, first open, 4-up course cards, count pills); the open area takes an 8 % tint of its own icon colour, border 20 % (Tweaks 1) |
| 6 pathways | 2-s03 | pale rose; 3 white cards: icon + title + promise, 3 numbered steps (wine dots on a line), the level footer; the level legend strip |
| 7 compare | 3-s01 | warm off-white; table with tinted column heads (icon + course), row labels with icons on teal, stacked cards on phones |
| 8 journey | 3-s02 | pale teal; 5 tinted step cards under numbered coloured dots on a gold line; the Outcomes panel right (6 ticks) |
| 9 skills | 3-s03 | pale rose; 6 white cards 3-up: tag pill, icon left, title, line; navy card band "From Knowledge to Capability" |
| 10 applications | 4-s01 | warm off-white; 6 cards 3-up with a tinted head (icon + function), 4 one-line ticks; centred wine button between gold rules |
| 11 local | 4-s02 | pale teal; one row 58 / 42: the 4 white cards 2 × 2 with the 2 fact tiles under them left, the country map right with the gold swoosh under it (Tweaks 1) |
| 12 delivery | 4-s03 | pale rose; 5 step cards with tinted icon heads and chevrons; "What You Can Expect" ticked panel right |
| 13 formats | 5-s01 | warm off-white; Columbia's structure (Tweaks 1): dash eyebrow; the table card (teal-wash head, row hairlines only, format with tinted icon · duration · best for · grey delivery pills · one benefit pill per row), stacked labelled cards on phones; the teal "Programme Formats at a Glance" card (4 points from the table); navy card band |
| 14 custom | 5-s02 | pale teal; 2 list cards (teal head "What Stays Standard", rose head "What We Customise"); 5 white point tiles; centred wine button |
| 15 facilitators | 5-s03 | pale rose; 6 white tiles 6-up (icon, two-line title); the line between gold rules |
| 16 testimonials | 6-s01 | warm off-white; 3 quote cards with a tinted foot (logo + organisation) |
| 17 practice | 6-s02 | pale teal; 3 cards with a tinted head (icon + title) and 4 rows (Challenge · Audience · Solution · Application) |
| 18 insights | 6-s03 | pale rose; 5 white cards 5-up (icon, title, 3–4 lines) |
| 19 related | 7-s01 | warm off-white; 6 white cards 3-up (icon left, title, line, teal link at the foot), low-opacity rings in the card's tone top right (Tweaks 1) |
| 20 FAQ | 7-s02 | pale rose; two columns of five numbered questions (no group heads); navy card band "Still have a question?" |
| 21 CTA | 7-s03 | full-width navy band over the Vienna photo |

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-17): background `#F7F5F5` (69 %), pale teal
`#E6ECEC` (10 %), navy `#0C3754` / `#0C2940`, wine `#8E192A`, text `#070F26`; point samples: gold `#D6A957`, teal icons and
links `#548A8B` (anti-aliased: drawn darker, `#1F6F72`, for contrast), tints rose `#F8E8EA`, teal `#DFECEB`, cream `#F9EED5`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0C2940", "ink": "#1E2633", "a": "#8E192A", "b": "#E8F1F1"}` | the page wrapper's colour variables: navy, text, wine, pale teal |
| `ROT` | `["wine", "gold", "teal"]` | icon / card colour rotation (the mock-ups' order) |
| `TONES` | `{"wine": ["#8E192A", "#F8E8EA"], "gold": ["#B8862E", "#F9EED5"], "teal": ["#1F6F72", "#DFECEB"], "navy": ["#0C3754", "#E6ECF2"]}` | each tone: the icon colour, the card tint |
