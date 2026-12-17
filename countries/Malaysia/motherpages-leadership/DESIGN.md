# Malaysia design system (malaysia.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-17) from the 7 Malaysia mock-ups (`templates/`, slices in `templates/sections/`). The
current look only. Palette from `pick-colours.py templates/*.png` and point / region samples of the mock-ups
(`kti_images.read_png`), never by eye.

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Columbia's builder** as Austria's builder carries it
  (`countries/Austria/motherpages-leadership/build-page.py`: card radius and shadow, buttons, subgrid card rows, slim
  course footers, the accordion, FAQ mechanics, the Elementor widget fix) in the Malaysia palette. Each section's shapes
  are redrawn from its mock-up, not the starter's components (`LEADERSHIP-PAGE.md` → Each domain its own sections), except
  §5 (below).
- **§5 catalogue = Columbia's directory** (user, 2026-12-17: *"The 'Browse all courses' directory or library should
  follow Columbia's Mother Pages (Leadership)"*): its accordion, bars, course cards (simple icon banner, title, 2-line
  line, "View course →" footer), phone grid and its 5 areas, in Malaysia's colours (the open bar deep green, gold count
  pills, as the mock-up's bar).
- **Type:** H1, section H2s and the serif titles (featured cards, area bars, pathway and application heads, §17 heads,
  card bands, panels) **Newsreader** 800 / 700, title case, near-black `#0B1210` on light, white on green: measured by U31
  at Stage 2 (2026-12-17): ink width/height of the mock-up's H1 line "Leadership Training" 9.75 and H2 "What are you trying
  to fix in your team?" 18.9 against 23 Google serif cuts; Newsreader 800 9.60 / 18.79, low contrast and a two-storey g
  like the mock-ups (Playfair 800 matched the ratios too but its high contrast does not). Everything else **Inter**
  400–800 (the site loads Inter).
- **Section heads:** gold-brown uppercase eyebrow (`#A3600A`), a **vertical gold bar** left of the eyebrow and H2 (the
  mock-ups' `#DDB561` bar), H2, intro (as drawn).
- **Sections (U37, U38):** full width, square corners, alternating light tones: warm off-white `#FBF9F8` · pale mint
  `#F1F7F3` · warm cream `#FBF6EC`; the deep-green CTA.
- **Cards:** white, 12px corners, soft shadow; tinted heads, icon tiles and pills in mint `#ECF6F0`, cream `#FBF4E6`, sky
  `#E4EFF9`, lavender `#ECE5F3`; line icons in green `#1E7A55`, gold `#C78E04`, blue `#0F63A0`, purple `#7536A2` (orange
  `#E8730C` for a 5th), one colour each, in the mock-ups' rotation.
- **Buttons:** gold `#EEBF5A` solid with near-black text and an arrow (primary); on green: white-outline secondary; on
  light: deep-green outline secondary. Links deep green `#0B5A43` underlined with an arrow ("View Course →").
- **Card bands (§3, §9, §13, §20; U39):** every bottom row with text and a button is a **card band** (user, 2026-12-17:
  *"Any bottom headers that have a text and button in a section … should be a card band"*): deep-green `#02382F` band on
  the content width, 16px corners, a small gold lattice corner (open question 4), serif title left, a thin divider, the
  line, gold button right; **no photo or skyline art** (Columbia rule, 2026-12-16).
- **Icon banners, not photo banners** (user, 2026-12-17: *"Any card grids that have an image banner should be replaced
  with an SVG icon banner"*): §17's skyline-photo card heads get a tinted Style D icon banner (`shared/icons/`).
- **Hero:** full bleed; deep-green gradient left (`#002F2A` → `#023C32`) with the copy (white H1, "in Malaysia" gold
  `#EEBF5A`, white subtitle and intro, gold + white-outline buttons); IMG-01 right, faded into the green; gold lattice in
  the corners; the 4 white fact tiles in one card overlapping the hero's foot.
- **CTA (§21):** full-width deep-green band (never a card) over the KL skyline photo (darkened, anchored left), centred
  white serif H2 with the second line gold, line, 3 points, gold + white-outline buttons, the 4 service points on its foot.
- **Dropped:** all statistics, stars, portraits and invented reviewers, the brochure band, the logo / top bar and the
  mock-up footer, section numbers, the skyline art in bands and section heads.

## Section looks (from the mock-ups)
| § | Slice | Look |
|---|---|---|
| 1 hero | 1-s01 | deep-green gradient, copy left, photo right full bleed; one white strip of 4 fact tiles (tinted round icon + label) over the hero's foot |
| 2 what | 1-s02 | off-white; 3 paragraphs left, 2 × 2 tinted capability cards right (mint, cream, sky, lavender: icon left, title, line); one white strip of 6 facts (icon + title + 2–3 lines, thin dividers); the "Available courses" link with a book icon |
| 3 problems | 1-s03/04 | mint; 6 white cards 3-up: tag pill, icon left behind a thin rule, bold question, line, the slim course footer; green card band |
| 4 featured | 2-s01 | off-white; 6 white cards 3-up: area pill, big icon left + serif title + 2 lines, an audience · level row between rules, centred "View Course →" |
| 5 catalogue | 2-s02 | cream; **Columbia's directory** (accordion, open bar deep green, 4-up course cards, gold count pills) |
| 6 pathways | 2-s03/04 | off-white; 3 cards with a tinted head (icon, title, promise, level pill), "Your 3-step course pathway" bar, 3 numbered gold dots on a line, the level footer; the "Course levels at a glance" strip |
| 7 compare | 3-s01 | mint; table with tinted column heads (icon + course), row labels with icons on a pale tint, stacked cards on phones |
| 8 journey | 3-s02 | off-white; 5 tinted step cards under numbered green dots on a gold line; the Outcomes panel right (green head with gold lattice corner, 6 ticks) |
| 9 skills | 3-s03 | cream; 6 white cards 3-up: stage pill, icon left behind a thin rule, title, line, a level chip; green card band "From Knowledge to Capability." |
| 10 applications | 4-s01 | off-white; 6 cards 3-up with a tinted head (icon + serif function name), 4 ticks; centred gold button |
| 11 local | 4-s02 | mint; 4 tinted cards in a row (icon, title, line); the skyline band: IMG-02 left, a curved deep-green panel right with 2 fact tiles (gold icons, big white figures) |
| 12 delivery | 4-s03 | off-white; 5 step cards with tinted icon heads, numbered pills and gold arrows; "What You Can Expect" panel right (green head, gold ticks, bold lead words) |
| 13 formats | 5-s01 | cream; the table (format with tinted icon · duration · best for · delivery chips · key benefits with green ticks), stacked on phones; green card band |
| 14 custom | 5-s02 | off-white; 2 list cards (mint head "What Stays Standard", cream head "What We Customise", green ticks); a white strip of 5 points; centred gold button |
| 15 facilitators | 5-s03 | mint; 6 white cards 3-up (tinted icon tile, title, 2 lines); the italic closing line between gold laurels |
| 16 testimonials | 6-s01 | off-white; 3 quote cards (tinted quote mark, quote, rule, logo + organisation) |
| 17 practice | 6-s02 | cream; 3 cards with a tinted Style D icon banner (icon + title + "Example programme" pill) and 4 rows (Challenge · Audience · Solution · Application, coloured icons) |
| 18 insights | 6-s03 | off-white; 5 cards 5-up with a tinted icon head, title, 3 lines |
| 19 related | 7-s01 | mint; 6 white cards 3-up (tinted icon tile left, title, line, green arrow) |
| 20 FAQ | 7-s02 | cream; two columns of five numbered questions (no group heads); green card band "Still have a question?" |
| 21 CTA | 7-s03 | full-width deep-green band over the KL skyline photo |
| 22 footer | 7-s03 foot | the in-page global footer (`shared/rules/footer.md`), the site's © line hidden (open question 12) |

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-17): background `#FBF9F8` (72 %), deep green
`#023C32` (5 %) / `#055944`, sky tint `#E3EFF5`, cream `#F8F0E2`, text `#04050B`; point samples: hero green `#002F2A` →
`#003830`, band `#022C28`, CTA `#005C49` → `#00463B`, gold button `#EEBF5A`, gold bar `#DDB561`, tints mint `#ECF6F0`, cream
`#FBF4E6`, sky `#E4EFF9`, lavender `#ECE5F3`; region samples (darkest saturated pixels): icons green `#2A7B5A` (drawn
`#1E7A55`), gold `#C78E04`, blue `#0F63A0`, purple `#7536A2`, orange `#F97406` (drawn `#E8730C` for contrast), eyebrow
`#995103` (drawn `#A3600A`), level chips green `#00752B`, blue `#015FCF`, purple `#5C20A2`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#02382F", "ink": "#1B2421", "a": "#EEBF5A", "b": "#F1F7F3"}` | the page wrapper's colour variables: deep green, text, gold, pale mint |
| `ROT` | `["green", "gold", "blue", "purple"]` | icon / card colour rotation (the mock-ups' order) |
| `TONES` | `{"green": ["#1E7A55", "#ECF6F0"], "gold": ["#C78E04", "#FBF4E6"], "blue": ["#0F63A0", "#E4EFF9"], "purple": ["#7536A2", "#ECE5F3"], "orange": ["#E8730C", "#FDEEDF"]}` | each tone: the icon colour, the card tint |
