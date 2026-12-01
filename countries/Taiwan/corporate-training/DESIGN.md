# Taiwan design system (taiwan.knowlesti.com) · Corporate Training Courses

Written 2026-12-01 at Stage 1 from this site's 8 course mock-ups (`templates/`, from `~/Downloads/Taiwan/corporate-training/`);
rewritten at Tweaks 1 (2026-12-01). **Special run** (user, 2026-12-01): the live page 82163 (built 2026-11-30 outside this
project) keeps its words, facts, photos and map; the test draft 82720 shows the improved look. The current look only.

## Feel
**The mock-ups' layouts in the live page's look and feel** (user, Tweaks 1: "make sure that the webpage looks and feels
the same as the existing live web page"): white and pale-mint bands, deep-green headings and bands, one rust call to
action, white cards with a hairline border, a soft shadow and a solid colour icon tile (on white sections the cards take
their colour's pale tint, U29). People-first photos of Taiwanese professionals, Taipei 101 at the close. Airy spacing.
**No handwritten lines** (user, Tweaks 1: "Remove all handwritten taglines"), **no stacked side labels** (Tweaks 2) and no icon chips over the hero photo. Every solid icon tile has a white glyph (U35); a band only where there is a button (U34).

## Fonts (Google Fonts, loaded by the page)
| Use | Font | Notes |
|---|---|---|
| H1, H2, panel and day titles, prices, review quotes | **Merriweather** 700 | measured against the mock-ups (U31, Tweaks 1: "find a better typography that fits the template"): ink width/height of "Two-Day Course Agenda" 10.86 and "The Course in 60 Seconds" 14.62 vs the mock-ups' 10.84 / 14.46; Source Serif 4 (the Stage 2 font) was about 5 % narrower. Tracking −0.015em |
| Body, labels, buttons, tables, card titles | **Inter** 400/500/600/700 | the live page's font |

## Motifs
1. **Section header:** small UPPERCASE teal label (Inter 600, 12px, .2em) + a 36px hairline after it, the serif H2, one
   intro paragraph.
2. Stacked side labels: removed (Tweaks 2).
3. **Cards:** one style (`.ctc-card`): solid rounded-square icon tile, Inter title, line; white on mint, tinted on white.
4. **A photo beside a card grid** fills exactly the grid's height and the grid's rows are equal (§9, §10, §13, §14, §16, §21).
5. **Panels instead of loose cards** where a section is one idea: §2 sheet, §4 comparison, §6 list, §20 price table; §3 and §7 are open layouts; cards in a row share title rows so descriptions start level (U14, Tweaks 4).
6. **Card band** (D8): deep green, white round icon, rust button.
7. Dropped: the Taipei 101 line drawings and corner triangles (U22), the "PEOPLE / SKILLS / …" bottom bars, the
   handwritten lines and the hero chips (Tweaks 1).

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#12403C", "ink": "#3F4B5F", "mut": "#5A6577", "d": "#12403C", "t": "#1D7A6C", "tl": "#0F7B5F", "c": "#B5482A", "r": "#D03A28", "b": "#2667C9", "gr": "#2E8B57", "p": "#6B3FA0", "g": "#C47D08", "sea": "#F2F8F7", "peach": "#FDF1EC", "cr": "#FFFFFF"}` | the page wrapper's colour variables: **the live page 82163's palette** (Tweaks 1): deep green `#12403C` headings and bands, teal `#1D7A6C`, rust `#B5482A` buttons, white / pale-mint `#F2F8F7` sections, its red · blue · green · purple accents; amber darkened to `#C47D08` so white glyphs read on it (Tweaks 2, U35) |
| `ROT` | `["t", "gr", "r", "p", "g", "b"]` | map pin colours by region (Northern teal · Central green · Southern red · Eastern purple · Islands amber), matching the region tints fixed in `map-config.json` → `page.style.dists` |
| `CARDS` | `["r", "b", "gr", "p", "g", "tl"]` | card and icon colour rotation |

`n` headings · `ink` body · `mut` small print · `d` deep green (CTA, bands, sheet and aside headers) · `t` teal (labels,
facts strip, contact icons) · `c` rust buttons (hover `#993B22`) · `r b gr p g tl` icon tiles (tints for their cards) ·
`sea` pale-mint sections, break rows · `peach` lunch rows · `cr` white.

## Sections
Backgrounds alternate white and pale mint from §1 (white) to §28 (mint); §26 is deep green. One row per section:

| # | Section | Look |
|---|---|---|
| 1 | Hero | white; serif H1 left; IMG-01 spans the hero's full height on the right half and fades into the page through a blurred copy of itself (U27); 44px above the label, 32px under the buttons; the facts strip as on the other domains: a full-width deep-green bar, 4 equal facts with a solid colour icon tile, white title and line, thin dividers, titles and lines on shared rows (Tweaks 7 follow-up) |
| 2 | Glance | mint; label, H2 and one lead paragraph left; one white card right: 3 fact chips on a pale top bar, then Focus · Designed for · Outcomes rows (Tweaks 6) |
| 3 | Why | white; a left-aligned header; the 4 points in one white panel of 4 columns with dividers (round icon, title, line) (Tweaks 7) |
| 4 | Challenges | mint; one comparison panel: red challenge column → (arrow · capability pill · arrow at fixed places) → green result column (Tweaks 4) |
| 5 | Outcomes | white; 6 centred cards (3×2); the banner line as a centred serif statement between two teal hairlines (no band, U34) |
| 6 | Apply | mint; IMG-02 in the header row; the 8 situations as 4×2 white cards (icon, situation, skills), titles on a shared row (Tweaks 4) |
| 7 | Framework | white; a road of 5 round icon stops on one teal line, number, title (two-line box), line, no boxes (Tweaks 4) |
| 8 | Curriculum | mint; 10 white module cards 5×2 with round icons and numbers; card band "View detailed agenda" |
| 9 | Scenarios | white; 2×2 cards left, photo right, same height |
| 10 | Why choose | mint; the two intro paragraphs under the H2; photo left, 6 cards 2×3 right, same height (Tweaks 1) |
| 11 | Audience | white; photo top right; two tinted panels (green "Ideal for", red "consider") with icon rows; band |
| 12 | Prerequisites | mint; 3 white cards: tinted header (icon tile + uppercase label), the short answer in serif in a two-line box, the live line (Tweaks 3) |
| 13 | Assessment | white; photo left, 4 numbered cards, same height |
| 14 | Adapting for Taiwan | mint; photo left, 4 cards, same height |
| 15 | Customisation | white; one column card (tinted header, 6 rows in 2 columns); band → the Customized page |
| 16 | Formats | mint; photo left, 4 row cards right filling its height; facilitator matching tinted purple (Tweaks 1) |
| 17 | How participants learn | white; 5 centred cards |
| 18 | Agenda | mint; two day cards with solid teal / blue headers, 8 items each on the same time grid, names never wrap (module / scenario tags), side by side from a 1090px column (Tweaks 4); class-size bar |
| 19 | Resources | white; photo in the header row; 5 centred cards; red notice bar |
| 20 | Pricing | mint; one white price table of 4 columns with a colour bar on top: icon tile + serif title, line, USD price, unit; then the "Group discounts up to 40%" band with "Request a quotation" (Tweaks 2) |
| 21 | Evidence | white; photo left, 4 cards, same height |
| 22 | Reviews | mint; the reviews-page line as the intro; 3 white cards, teal quote mark, serif quote, logo in one equal box + company (Tweaks 4) |
| 23 | FAQ | white; two columns of 5 mint rows with numbers and chevrons, closed |
| 24 | Top 6 courses | mint; 6 white cards, 3 per row on shared rows (subgrid): tinted header with a faded big icon and the overlapping tile, title, line, "View course" + round arrow (Tweaks 4) |
| 25 | Locations | white; heading + one mint region list (5 rows: pin tile, region, places) left, the floating map right; "several teams or sites" ticks below (Tweaks 1) |
| 26 | CTA | deep green, IMG-11 fading in from the right; white serif H2; rust + white-outline buttons; an open strip: amber number, title, short line in 3 columns divided by thin lines (Tweaks 6) |
| 27 | Process | white; 5 numbered stops on a teal rail with a tinted card under each (U26); a vertical rail below a 1000px column (Tweaks 2) |
| 28 | Get in touch | mint; white form card left; white contact card right exactly as tall: IMG-12 (the live page's Taichung photo) fills the top, then the deep-green "Contact us" bar, 4 rows, the mint "Delivered across Taiwan" foot (Tweaks 2) |
| — | Footer | global KTI footer, in-page |
