# Belgium design system (belgium.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-17) from the 7 Belgium mock-ups (`templates/`, slices in `templates/sections/`). The current
look only. Palette from `pick-colours.py templates/*.png` (below), never by eye.

## Look (user, 2026-12-17: *"the look should be Columbia's finish and not Nigeria"*)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Columbia's** signed-off builder (`countries/Columbia/motherpages-leadership/build-page.py`
  to its Tweaks 7: type, card radius and shadow, subgrid card rows, slim course footers, the catalogue, the FAQ, the
  Elementor widget fix), copied as `build-page.py` and recoloured to the Belgium palette; each section's shapes are redrawn
  from its Belgium mock-up where Columbia's component draws something else (the CSS block "Belgium" at the end of `NG`).
  The **catalogue (§5) is Columbia's** (user, 2026-12-17). Not Nigeria's finish (the starter).
- **Type** (Columbia's): section **H2s in Poppins 700, title case, 26–34px** (Columbia Tweaks 4, the user's choice);
  the H1, card titles and buttons **Plus Jakarta Sans** 800/700, deep navy `#071439`; every text **Inter**.
- **Section heads:** small letter-spaced navy uppercase eyebrow after a short amber bar (`#F5AD3A`; a coral bar on a few,
  as drawn), H2, intro. No section numbers.
- **Signature motif:** the amber brush underline under one word of a heading (hero "Belgium", §4 "Most"), and the amber
  curved edge where the hero photo meets the page. Used lightly, never on every section.
- **Sections (U37, U38):** full width, square corners, alternating light tones from the mock-ups' panels: off-white
  `#F9F8F9` · pale blue `#E2EEFB` · warm cream `#FAEEE3` (a soft wash) · white; the navy CTA. Card bands keep 16px corners
  on the content width.
- **Cards:** white or pastel-tinted (blue `#E2EEFB`, pink `#FCE4E6`, green `#DBF4E1`, purple `#EAD9FD`, orange `#FCE7C6`),
  14px corners, soft shadow; tag pills in the card's tint with coloured uppercase text; colourful line icons, one colour
  each, in the mock-ups' rotation (blue, red, purple, green, orange). Every icon from the Style D library
  (`shared/icons/`).
- **Image-headed cards → Style D icon banners** (user, 2026-12-17: *"Any card grids that have an image banner should be
  replaced with an SVG icon banner"*; the product rule since Columbia Tweaks 2). The Belgium mock-ups' card grids already
  draw icons, so no card carries a photo.
- **Buttons:** deep navy solid with white text and an arrow (hero primary, "Discuss Your Use Cases", "Ask Us Anything") ·
  navy outline (hero secondary, "Discuss Customised Training") · amber `#F5AD3A` with navy text (the bands', the CTA's
  "Get a Recommendation") · white with navy text on the navy CTA. Card links "View Course →" in blue `#095CD9`.
- **Card bands** (user, 2026-12-17: *"Any bottom headers that have a text and button in a section … should be a card
  band"*; §3, §9, §13, §20; U39): navy `#192A4A` rounded band on the content width, an amber compass / chat icon in a ring
  left, a thin divider, bold white title + line, the amber button **right**, **no photo** (the mock-ups' Grand-Place photo
  on the bands is dropped: product rule, Columbia Tweaks 3). §20's band is the mock-up's light cream strip with the navy
  button.
- **CTA (§21):** a full-width navy band (not a card), the Brussels backdrop photo behind it (IMG-03), centred copy, 3
  benefit points, 2 buttons, the 4 service points on its foot.
- **Dropped:** all statistics, stars and ratings, reviewer names and portraits, course chips on reviews, the brochure
  band, the case studies' numbers and results, the "Read the Insight" links, the bands' photos, the mock-up footer,
  section numbers.

## Section looks (from the mock-ups)
| § | Mock-up (y) | Look |
|---|---|---|
| 1 hero | T1 0–400 | copy left on off-white, H1 with the amber underline, navy subtitle, 2 buttons; the 4 facts as icon + bold value + line in tinted squares; photo right with an amber curved edge on its left |
| 2 what | T1 400–860 | copy left (3 short paragraphs), 2 × 2 tinted capability cards right (icon left); the 6-fact strip as one white panel with dividers, icon on top of each; the link under it |
| 3 problems | T1 870–1270 | 6 white cards 3-up: icon + tag pill, question title, 2-line line, slim footer (course name + arrow); the navy card band |
| 4 featured | T2 0–460 | 6 white cards 3-up: tinted icon square left of tag + title, 2-line line, a hairline, audience · level row, "View Course →" |
| 5 catalogue | T2 480–970 | **Columbia's**: accordion bars (icon, name, count pill, chevron), first open on a tint; course cards 4-up with a simple banner (area tint, two soft circles, the area icon, the level chip), title, ≤2-line line, "View course →" footer row; phones: icon · name with the count pill under it · chevron |
| 6 pathways | T2 990–1310 | 3 tinted-head cards (blue / green / pink): icon, title, level pill, 1-line promise; 3 numbered real courses of the card's own level, no chips; the level guide strip under them |
| 7 compare | T3 0–430 | table: tinted column heads with icons, row labels with icons left; stacked cards on phones |
| 8 journey | T3 460–820 | 5 tinted step cards, the numbered dot inside each (short connectors between cards), lines ≤3; the Outcomes panel right (6 ticks), cards and panel share top and bottom edges (Tweaks 1) |
| 9 skills | T3 850–1220 | 6 white cards 3-up, an SVG banner on top in the level's colour (Foundation blue, Intermediate amber, Advanced purple; gradient, circles, dot grid, wave, the icon on a white disc), level pill, title, 2-line line; the navy card band (Tweaks 1) |
| 10 applications | T4 0–530 | 6 white cards 3-up with a tinted icon square + function title, 4 ticks each; centred navy button |
| 11 local | T4 560–1040 | copy and 2 × 2 white cards left, 2 fact tiles under them; the Belgium map right (`C/map/`, 6 pins, Brussels amber) on a white dotted panel as tall as the cards column, a small key (Tweaks 1: no photo) |
| 12 delivery | Columbia §12 | **Columbia's section** (user, Tweaks 1): 5 steps on a dashed timeline with numbered dots, then the full-width mint "What You Can Expect" panel, 8 one-line ticks 4 + 4 |
| 13 formats | T5 0–590 | table across the width (Format · Duration · Best For · Delivery · Key Benefits), tinted icon squares on the format names; the navy card band |
| 14 custom | T5 610–1060 | 2 lists (blue ticks / red ticks) in white cards, the 5-point strip of tinted pills with icons, centred outline button |
| 15 facilitators | T5 1080–1400 | 6 white tiles 6-up, large coloured icon over a 2-line title; the closing line as a navy banner card (amber accent bar, icon in an amber ring; Tweaks 1) |
| 16 testimonials | T6 0–540 | 3 white quote cards: logo, quote, organisation; no stars, no stat tiles |
| 17 practice | T6 560–1020 | 3 cards with a tinted Style D icon header (sector + a 1-line subline), 4 icon rows of 2 lines each (challenge · audience · solution · application) |
| 18 insights | T6 1050–1400 | 5 small white cards 5-up, a 64 px SVG banner in the card's colour with the icon in it, a whole title ≤2 lines, a line ≤3 lines (no links; Tweaks 1) |
| 19 related | T7 0–290 | 6 tinted cards 3-up, icon left, title, line, arrow right; one fixed size |
| 20 FAQ | T7 380–1010 | two columns of five numbered questions, no group heads; the cream "Still have a question?" card band |
| 21 CTA | T7 1040–1340 | full-width navy band over the Brussels backdrop, centred copy, benefit points, white + amber buttons, service points |

## Build values (read by `build-page.py`)
Section tones in the build (2026-12-17): off-white `#F9F8F9` · pale blue `#EDF4FC` · cream `#FCF5EE` · white. From `python3 -I shared/tools/pick-colours.py templates/*.png --md` and `--top 60` (2026-12-17): background `#F9F8F9`
(69 %), pale blue `#E2EEFB` (10 %), navy `#192A4A` (3.6 %), text `#06081F`, deep navy `#071439`, cream `#FAEEE3`,
light blue `#C5DCF6`, amber `#FABE51` / `#F5AD3A`, orange `#F6A11F`, coral `#F55451`, blue `#095CD9`, tints green
`#DBF4E1`, purple `#EAD9FD`, pink `#FCD0D3`. The green and purple icon colours are too rare to sample: picked at Stage 2
from a slice and noted here.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#192A4A", "ink": "#071439", "a": "#F5AD3A", "b": "#E2EEFB"}` | the page wrapper's colour variables: navy, heading text, amber, pale blue |
| `ROT` | `["blue", "red", "purple", "green", "orange"]` | icon / card colour rotation (the mock-ups' order) |
| `TONES` | `{"blue": ["#095CD9", "#E2EEFB"], "red": ["#F55451", "#FCE4E6"], "purple": ["#7C4DDB", "#EAD9FD"], "green": ["#1E9E57", "#DBF4E1"], "orange": ["#F6A11F", "#FCE7C6"], "amber": ["#F5AD3A", "#FAEEE3"], "yellow": ["#D98A00", "#FCEBD0"], "teal": ["#14A3A1", "#DFF3F2"]}` | each tone: the icon colour, the card tint ("amber" = the amber icons on navy: bands, CTA; green and purple set at Stage 2, 2026-12-17) |
