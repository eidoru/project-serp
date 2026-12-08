# Mauritius design system (mauritius.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-04) from the 7 Mauritius mock-ups (`templates/`, slices in `templates/sections/`). The
current look only.

## Look
- **Base (user, 2026-12-04, Intake: *"We have to follow the mock-ups but the look and feel is inspired by Nigeria's page look."*):** the **mock-ups decide** each section's layout (the words come from the
  sources in `section-map.md` → Where the words come from: checklist, live page 7648, then the mock-ups' wording): its
  parts, card counts and arrangement, where the photos sit, and the page's light / dark rhythm (light hero with the photo
  right and 4 fact tiles below, the catalogue as an accordion, the pathways' level-guide bar, a photo per practice
  card, the local photo on the left, navy card bands, the navy CTA over a landscape). **Nigeria's page decides the
  finish** (`products/motherpages-leadership/tools/starter-build.py`, the Afghanistan reference's design system): fonts,
  eyebrows and H2s, card style (radius, border, shadow, tinted icon tiles), buttons, card bands, the compare and formats
  tables, the FAQ, the enquiry block and the form's styling, **recoloured** to the palette below (Nigeria's deep green →
  navy, its amber buttons and highlights → coral, its pale greens → pale aqua). Where a Nigeria part has no place in the
  mock-up's layout it goes; where the mock-up has a part Nigeria lacks, it is drawn in Nigeria's finish.
- **The mock-ups' own feel:** light and airy. Near-white page (`#F9FAFC`) with soft aqua gradient bands; white cards
  with a tinted icon tile and a coloured corner swoosh; heavy navy headings; coral solid buttons + navy outline
  buttons; deep-navy card bands (`#001E3C`) with a white icon and a coral button.
- **Signature motif:** the **five-colour line** under every H2 and the H1 (teal · orange · purple · magenta · green, equal
  segments, ~150 × 5 px), replacing the eyebrow's single-colour bar. **No corner swooshes** on bands or the CTA (Tweaks 1,
  2026-12-04, user: removed).
- **Fonts:** heavy geometric sans headings → **Plus Jakarta Sans 800** (as Nigeria); text **Inter** (on the site).
- **Icons:** colour-coded, in a soft tint of their own colour, rotating teal · coral · purple · green · blue · orange.
- **Dropped:** the logo / top bar (the theme's), the "01…" numbers (none shown), the landscape backdrops behind the
  section headers (§4, §10, §16: U22/U24, as Nigeria), the brochure band, the mock-up footer.
- **No map:** the mock-ups show none (§11 is a photo + 4 cards + 2 tiles).

## Section looks changed in review (Tweaks 1, 2026-12-04, user)
- §2 what is: copy left, 2×2 capability cards right (number, icon, title, line, a coloured top edge), the 6 facts as one
  strip of six below, then the course-count link.
- §7 compare: row heads are plain tinted pills filling their cell (no icons), every body row 118px.
- §8 outcomes: the ticks are boxed rows sharing the card's height (no empty foot).
- §11 local: the heading across the top; photo | 4 cards + 2 fact tiles, the photo as tall as them; the places as 10
  town chips + "+ 23 more places".
- §20 FAQ: the starter's two columns of five.

## Section looks changed in review (Tweaks 2, 2026-12-04, user: *"overfitting … very similar sections"* to Nigeria and Seychelles)
- ~~The tinted sections are the mock-ups' floating panels~~ → since Tweaks 4 (U38) every tinted section spans the page,
  square corners, no border; the soft aqua gradient stays; the plain sections between them stay on the page colour.
- §4 featured: the mock-up's light card (a large tinted icon tile, tag, title, line; audience | level under a rule;
  "View course"), not Nigeria's navy banner.
- §7 compare (Tweaks 3, option A, the user's pick of three): **four course cards side by side**, no table: a coloured
  top edge, a tinted head (level chip + course name), "When to choose" · "Main purpose" · "Best for" as labelled blocks
  (rows shared across the four), "View course"; 2 columns ≤1000px, 1 on phones.
- §8 journey: five numbered step cards across (a number badge on the top edge, a tinted icon, title, line; chevrons in
  the gaps), the outcomes as one card under them (ticks in three columns).
- §11 local: the photo framed on the people (`object-position: 96% 45%`).
- §12 delivery: an open timeline on the five-colour line (a ringed icon per step, no boxes); phones: the line down the
  left. "What you can expect" stays the starter's panel.
- §21 CTA: the two buttons on one line (wrapping only under 768px); **no service points** (Tweaks 3, user: removed).
- §6 pathways (Tweaks 3): every course row one fixed height, 60px; at ≤1150px the level chip sits under the course name
  and the rows are 84px.

## Section looks changed in review (Tweaks 4, 2026-12-08, user)
- **Card bands 2–3 sections apart, never in adjacent sections:** bands in §3, §9, §13, §20 only; §10, §14, §15 end with
  a plain centred row (bold lead-in, line, navy outline button). Bands rounded 16px (U38, user 2026-12-08).
- **Footer:** the global KTI footer in the page (blue accent `#1554C9`, as the lunch mother page); `#colophon` hidden here.
- §1 hero: the photo fades in from the left only, no bottom fade. It runs the section's full height, top to bottom, behind
  the right of the fact tiles (Tweaks 5, user 2026-12-08); focus `72% 35%`, `50% 35%` at ≤1199px (stand-in 22277).
- §12 "What you can expect": 6 items, two rows of three.
- §13 formats: the header row as colour-coded column heads (each column's colour as a 4px top bar and a light tint,
  small capitals, the icon in the column's colour; option B of three, the user's pick).
- §17 practice: no photos; each card's head is a tinted strip with the sector's icon tile and name.

## Palette (sampled 2026-12-04)
`pick-colours.py templates/*.png --md`: `#F9FAFC` page (62 %), `#DEF5F8` aqua tint (7.8 %), `#072346` navy (2.7 %),
`#CCEBF4` aqua, `#EAE2F7` lavender, `#050825` text, `#133A5D` navy 2, `#E5F9E2` mint, `#D4D7E0` line. The accents are
too small a share for it: sampled from the pixels of template 1 (buttons, fact-tile icons, the five-colour line) and
template 3 (journey numbers, stage icons): coral button `#C9452A` (lighter coral `#F66B4C`), teal `#14B8B4`, orange
`#F7931A`, amber `#FCAA06`, purple `#A045B8`, magenta `#991BA2`, green `#4CA10A`, blue `#0096D8` / `#0672C0`, deep band
`#001E3C`, H1 navy `#001842`.

## Build values (read by `build-page.py`)
Key names are the starter's (Nigeria's): `deep` = the dark brand colour, `green` = its mid tone, `amber` = the button /
highlight colour on this site (coral), `blue` = the pale tint.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#072346", "green": "#133A5D", "green2": "#0B2E52", "navy": "#0A1A33", "ink": "#3A4357", "mut": "#646C80", "bg": "#F9FAFC", "tint": "#EEF8FA", "blue": "#DEF5F8", "line": "#D4D7E0", "amber": "#C9452A", "indigo": "#A045B8", "coral": "#F66B4C", "teal": "#14B8B4", "lime": "#4CA10A", "orange": "#F7931A", "sky": "#0096D8", "magenta": "#991BA2"}` | the page wrapper's colour variables |
| `ROT` | `["teal", "coral", "indigo", "lime", "sky", "orange"]` | icon / card colour rotation (the mock-ups' order) |
| `LINE5` | `["#14B8B4", "#F7931A", "#A045B8", "#991BA2", "#4CA10A"]` | the five-colour heading line |
| `FONTS` | `{"head": "Plus Jakarta Sans", "body": "Inter"}` | Google Fonts (Inter is already on the site) |
