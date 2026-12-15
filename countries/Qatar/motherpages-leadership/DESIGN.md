# Qatar design system (qatar.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-15) from the 7 Qatar mock-ups (`templates/`, slices in `templates/sections/`) and the user's
design plan (`~/Downloads/Qatar/Qatar-mockup/Qatar-design-plan.md`: *"The desktop canvas is 1,440 px wide with a 1,240 px
content area … Plus Jakarta Sans sets the headings and Inter sets the body and controls. The icon set is Lucide."*). **The mock-ups are design only** (user, 2026-12-15:
*"The mock-ups are there for the design"*): the sections and words are the checklist's and the live page's
(`section-map.md`); the table below is the library of looks each section borrows. The current look only.

## Look
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit:
  the table below); the **finish is the starter's** (Nigeria's signed-off builder: card radius and shadow, buttons,
  accordion and FAQ mechanics) in the Qatar palette below (`LEADERSHIP-PAGE.md` → Each domain its own sections).
- **Type:** **Plus Jakarta Sans** 800 for H1/H2 (tight tracking, as drawn) and 700 for card titles; **Inter** for every
  text, eyebrow and button. The theme already loads Plus Jakarta Sans (`kti.siteCheck`, 2026-12-15).
- **Section heads:** a 24×2px gold line, then the eyebrow in maroon (12–13px, 700, uppercase, wide tracking), then the
  navy H2 (40–44px at 1440) and a grey intro. Centred heads where drawn (§10, §13).
- **Sections:** full width, square-cornered, taking turns **white** and **grey `#F6F5F8`**, as the mock-ups; two navy
  bands (§5 talks, §15 reviews) and the maroon CTA, each with a faint Islamic-geometry line pattern on its right half
  (CSS/SVG, ~8 % white, behind content, U24).
- **Hero:** light, warm-white with a faint geometric wash at the top left; copy left; photo right, full-bleed to the top
  right, its left edge a **tall arch** outlined in maroon with a gold inner line; the 4 fact tiles in one white rounded
  strip across the content width, overlapping the photo's foot (icons in tinted squares).
- **Cards:** white, 12–14px corners, 1px `#E6E6EC` border, soft shadow; icon in a 44px tinted rounded square; tag pills
  white with a coloured dot (on photos) or pale-tinted (counts).
- **Card headers: SVG icons, never photos** (user, 2026-12-15: *"some cards on the mock-ups use images to overlay their
  header texts. We will use SVG icons for this."*): where a mock-up card has a photo header with text over it (the
  featured course cards), the header is a tinted panel with a Style D icon and the tag.
- **Buttons:** maroon solid (white text, 8px corners, arrow), maroon outline; on dark bands white solid + white outline.
- **Icons:** Lucide-style line icons (1.75 stroke) as the mock-ups draw them, in the shared Style D icon library's
  manner (`shared/icons/`), coloured by the rotation below.
- **Dropped:** the trust line and all statistics, the brochure band, section numbers, the mock-up's legal footer (Avada:
  the site-wide KTI global footer, user 2026-12-15), the insight cards' arrows, every Lunch & Learn part (user,
  2026-12-15).

## Section looks (from the mock-ups)
| § | Look |
|---|---|
| 1 hero | eyebrow with a small maroon flag mark; H1 in two lines, "Qatar" maroon; bold navy subtitle; buttons; arch photo right, **the full hero height and 48 % of the width** (user, Tweaks 1), right edge flush; fact strip across its foot, over the photo |
| 2 what | copy left (3 paragraphs), 2×2 capability cards right; the facts panel (Tweaks 1): white-to-blush gradient, soft border + shadow, maroon-to-gold top line, 3×2 mini-cards with the icon in a pastel chip, hover lift + tint + filled chip; centred maroon link |
| 3 featured | grey band; head with the link right; 3×2 cards: a tinted SVG icon header (not the drawn photo, user 2026-12-15) with the area pill, title, line, hairline, audience · level, maroon "View Course →" |
| 4 catalogue | head with "74 courses across 6 areas" right; a rounded search field under it (icon, maroon focus ring, × clear; live filter, Tweaks 1); accordion rows (tinted icon, area name, count pill in the area's tint, +/−); the open one pale maroon with 3-across white course cards |
| 5 talks | navy band, pattern right; 3×2 translucent cards (icon in a tinted square, white title, pale line) |
| 6 needs | white; 2×2 wide cards: tinted icon left, title, maroon talk link with arrow |
| 7 audience | grey; 4 cards across: icon, title, question, hairline, maroon talk link + arrow at the foot |
| 8 choose | white; photo left (rounded 20px) with the maroon quote card overlapping its foot (gold quote mark); head + 3 icon steps right |
| 9 tool | grey; 4 department cards with tinted heads (maroon · blue · green · amber), 4 ticks each; centred maroon button |
| 10 works | white; centred head; 4 steps: tinted circles joined by dashed lines, title, line |
| 11 durations | grey; 3 cards: big number in its colour (blue · maroon · green) + "minutes", stopwatch icon, title, line, a 3-part bar in shades, legend |
| 12 onsite | white; copy left with green-circle ticks and the button; photo right (rounded) with a white "Doha, Qatar" pin chip |
| 13 standard vs customised | grey; centred head; 2 cards side by side (blue ticks · maroon ticks); 5 steps in a row with vertical hairlines; centred button |
| 14 facilitators | white; 3×2 cards (tinted icon left, title, line); centred line with a maroon check badge |
| 15 reviews | navy band, pattern right; head with "Read All Reviews ↗" right; 3 white quote cards (maroon quote mark, quote, hairline, the logo in a 60px white chip beside the company; no course: Tweaks 1) |
| 16 practice | white; 3 cards with tinted heads (icon + sector), title, a 4-row Challenge / Audience / Solution / Application table |
| 17 insights | grey; head and rounded photo left; 5 stacked white idea cards right |
| 18 related | white; 3×2 link cards: a 76px abstract SVG banner in the card's pastel (one pattern per card, a gold line and a maroon dot; Tweaks 1), then tinted icon, name, arrow |
| 19 FAQ | grey; two columns of five in white cards; centred "Still have a question?" + maroon button |
| 20 CTA | maroon band, skyline photo under a maroon overlay + pattern; centred white H2, line, 3 gold-icon points, white solid + outline buttons, hairline, 4 service points |

## Build values (read by `build-page.py`)
From `pick-colours.py templates/*.png` (2026-12-15: `#151D40` navy 5.6 %, `#1E295B`, `#771B3B` maroon 3.3 %, `#62203B`)
and the design plan's swatches (which win where they differ: `#7A1737` primary, `#141B3F` headings and dark bands,
`#1D3F9A` blue accent, `#C9962B` fine lines, `#F6F5F8` alternating bands). Green, amber, purple and cyan are the
mock-ups' rotation accents (by eye; checked ≥ 4.5:1 on white at the build). Gold is for lines only (too light for text).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#141B3F", "navy": "#141B3F", "navy2": "#1E295B", "maroon": "#7A1737", "maroon2": "#62203B", "ink": "#2B3044", "mut": "#5A6072", "bg": "#FFFFFF", "band": "#F6F5F8", "line": "#E6E6EC", "gold": "#C9962B", "blue": "#1D3F9A", "green": "#0F7A5C", "amber": "#B45F06", "purple": "#6B3FB8", "cyan": "#0E6E87", "tMaroon": "#F8E8EE", "tBlue": "#E8EEFC", "tGreen": "#E2F4EE", "tAmber": "#FDF0DA", "tPurple": "#EFE9FB", "tCyan": "#E0F2F7"}` | the page wrapper's colour variables |
| `ROT` | `["maroon", "blue", "green", "amber", "purple", "cyan"]` | icon / tag colour rotation (the mock-ups' order: the catalogue's six areas) |
| `FONTS` | `{"head": "Plus Jakarta Sans", "body": "Inter"}` | Google Fonts (Plus Jakarta Sans is also the theme's) |

## Changed by the user (Tweaks 1, 2026-12-15)
- **The Qatar panel (§11 on the page):** two stats side by side, then a **map of Qatar** (the real outline from
  `C/map/qatar-map.json`, gold line on navy; maroon pins ringed in gold; Doha largest with a pulse) with the four city
  chips beside it as its legend (pin ↔ chip light up together), "Live online" as a note. Columns 1.35 : 1.
- **Card bands, not plain rows,** after §10 applications and §14 standard vs customised (the user's call on this page).
- **Format cards** share their rows (subgrid), so bars, legends and notes line up.

## Changed by the user (Tweaks 2, 2026-12-15)
- **Icons:** the small icons are the shared Style D library's (`shared/icons`) in one flat two-tone style (`LI()` in the
  builder: the icon in its context colour, gold or maroon accent, cut-outs in the colour behind); arrows are a drawn flat
  disc with the arrow cut out; since the follow-up (user: "all icons") every icon of the page is from the library, footer included (`I()` maps the old line names, `LMAP`); only the quote marks and the LinkedIn / Facebook brand marks are not.
- **Featured cards:** description under its title, meta + "View Course" pinned to the foot.
- **Catalogue head:** the course count on the H2's line, right (under the intro on phones).
- **Format cards:** descriptions hold two lines; one-line notes.

## Changed by the user (Tweaks 3, 2026-12-15)
- **Format cards' clock:** inline after the duration figure (10px gap, centred on it), an **outline** clock in the card
  accent (`currentColor` = `--c`), 30px (26 at ≤767, 22 at ≤420), decorative; the figure row never wraps. The one
  outline icon on the page (the user's call over the Tweaks 2 library set).

## Changed by the user (Tweaks 4, 2026-12-15)
- **Phones (≤767):** the hero arch's gold line stays inside the content column; the facts card is one column with even
  16px rows and a divider between each; every card band's button fills the band's padded box.
- **Catalogue search:** the full content width, aligned with the accordion (no 600px cap).
- **Hero photo hidden on phones** (≤767, follow-up): no photo is shown or downloaded on phones; the facts card follows
  the buttons 28px down.

## Changed by the user (Tweaks 5, 2026-12-15)
- **The Qatar panel (§11):** no "Doha, Qatar" pill: the panel opens with its heading, and its bottom is level with the
  2×2 cards at 1440+ (follow-up: to the pixel; the cards' row gap is the grid's `row-gap`, not a card margin; stats
  at the top, map + city chips centred in the space left, "Live online" at the foot; map up to 200px).
- **Pathway cards (§6):** no coloured level foot bar; each course keeps its level chip, and every course in a pathway is
  at that pathway's level. The list rows spread to the shared row height (`align-content: space-between`), so no card
  ends in empty space.

## Changed by the user (Tweaks 7, 2026-12-15)
- **Hero photo:** its bottom-left corner is square (the arch curve top-left, 14px top-right and bottom-right).
- **Stand-ins:** Gulf / Middle-East looking office scenes from the library (hero 88721, pathways 87889, applications 89195),
  none shown on another home, mother or child page; the Doha skyline 90156 stays on insights and the CTA.
