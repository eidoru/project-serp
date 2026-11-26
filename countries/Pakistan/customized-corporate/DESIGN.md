# Pakistan design system (pakistan.knowlesti.com)

**Pakistan-only.** From the Pakistan Customized templates, 2026-11-19 (colours sampled from the PNGs).
Technique (container queries, Avada overrides, D11 photo hiding, accordion JS) comes from
`countries/Qatar/lunch-talks/build-page.py`; **the look does not**.
Reference build: `countries/Pakistan/customized-corporate/build-page.py`.

## Site setup that shapes the layout
- **Left side header** → `.ct-page{container:ct / inline-size}` and `@container ct (max-width:1100/900/640px)`.
- Avada: template **100% Width**, title bar **Hide**, footer widgets + copyright **No**, **Show First Featured Image = No**,
  plus page-scoped CSS removing `#main` padding, the row width and column spacing.
- Fonts: the site loads Google Sans only → Google Fonts **Source Serif 4** (600/700, headings) + **Source Sans 3** (400–700, body).

## Look
| Element | Pakistan choice |
|---|---|
| Palette | deep green `#0D4239` (hero/CTA panels) · green `#0B6A5B` (primary, form button; hover `#075247`) · amber `#D9961A` (primary buttons, checks; hover `#BD7F0E`) · eyebrow amber text `#B97A12` · navy ink `#14243A` (headings) · body `#3E4A57` · page cream `#F7F6F2` · tint `#EFEDE6` · beige panel `#EDE8DC` |
| Icon rotation | green `#0B6A5B` · blue `#316295` · orange `#D34E1E` · purple `#844473` · amber `#D9961A` |
| Headings | bold serif, navy, single colour (no two-tone); **amber uppercase letter-spaced eyebrow** (no line, no number) |
| Motifs | deep-green hero panel with a soft diagonal edge into the photo · big serif **coloured numbers** with a thin vertical divider (approach cards) · **numbered circles joined by coloured lines** (journey) · **amber check-circle bullets** · tinted quote cards with large coloured quote marks |
| Hero strip | 5 **solid** icons like the template's strip (office block, video screen with person, laptop + person, books, target), 38px, no circle; text in sentence case: **bold key words** + lighter rest ("**Live online** anywhere in Pakistan"), not uppercase (user, 2026-11-19: uppercase too strong, duotone set disliked) |
| Hero | green panel left (~52%) with H1 + 2 buttons (solid amber + white outline); photo right, full hero height; white 4-item benefit strip overlapping the hero base |
| Enquiry | **landmark photo under a deep-green wash** (user, 2026-11-20, option A; replaces "no photo" of 2026-11-19): IMG-03 (Minar-e-Pakistan, Lahore; not the Faisal Mosque, which the CTA has) fills the left panel, wash almost solid over the top 55% and thinning to ~42% at the base; tablets get a stronger even wash, phones the plain gradient (`#0D4239`→`#0B5A4D`, no circles) and no photo. **The panel fades out into the form side** (user, 2026-11-20): it runs 160px under the form column and a mask fades it to the sage from just right of the tiles, so the form card sits over the fade; stacked (≤900) it fades downwards over 96px instead. Content **vertically centred**, with the **template's copy** (user, 2026-11-19: not Nigeria's): eyebrow "Enquire about our programs", H2, "Share a few details…" intro, the 7 focus areas as a **2-column grid of translucent tiles** with amber ticks, "And more" as a plain italic line between two thin rules, not a tile or icon, so it doesn't look clickable (1 column on phones); right half the form card on a **light sage** `#E4ECE8` so it doesn't merge into the next (tinted) section |
| Approach cards | top row: big serif coloured number left + tinted icon circle right, thin divider; then tag, title, text on rows shared by all 3 cards (subgrid), so every text starts on the same line (user, 2026-11-19) |
| Fit to your team | photo left exactly as tall as the 6-card grid (U13) |
| Topics | 7 icon tiles (tinted icon header, name, line, "View courses →") + a deep-green "See all corporate courses" tile, 4×2 |
| Locations | 4 planning-option cards left; map card right, **bottoms aligned** (user, 2026-11-19) with "7 locations across 4 provinces and the Islamabad Capital Territory" + region list; accurate map (geoBoundaries ADM0 incl. Gilgit-Baltistan + Azad Kashmir as administered by Pakistan, faint province lines), pale green land, amber pins, white-halo labels; **no neighbour/sea labels** |
| Why (quotes) | 4 tinted quote cards (green/orange/blue/purple tints, 2×2 in the side-header column), transparent blockquotes, cite = "Training need" line on one shared row (subgrid) |
| Testimonials | white cards: company logo row, quote (transparent), cite = **company name only** on one shared row (subgrid; course title and date removed, user, 2026-11-26); faint quote mark; **no stars** |
| FAQ | 10, two columns, white rows with "+" that turns into "−" |
| Closing CTA | skyline photo as the **full background** under a left-to-right deep-green gradient; eyebrow, H2, intro, 4 benefits as amber ticks (2×2), **the hero's two buttons** ("Start Your Enquiry" amber → form, "Browse Corporate Courses" outline → hub; user, 2026-11-19). **No promise cards** (user, 2026-11-19) |
| Footer | the **global KTI footer** (Nigeria/Qatar), white, 4 columns: logo (`2021/02/Knowles-Training-Institute-Pakistan-logo.png`) + "Training Institute Pakistan" + description + Follow Us · Quick Links · Course Categories · Contact Us; accent green `#0B6A5B`; 4 columns down to a 900px page column |
| Phones (≤767px) | no photos (D11), single column, button pairs stack |

## Build values (read by `build-page.py`)
Change a value here, then rebuild. Colours typed straight into older CSS rules (fallbacks such as
`var(--c,#D2612E)`) still need changing by hand.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"gd": "#0D4239", "g": "#0B6A5B", "g2": "#075247", "a": "#D9961A", "a2": "#BD7F0E", "at": "#B97A12", "n": "#14243A", "ink": "#3E4A57", "mut": "#66707B"}` | the page wrapper's colour variables (`.ct-page{--…}`), in this order |
