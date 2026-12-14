# Greece design system (greece.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-14) from the 7 Greece mock-ups (`templates/`, slices in `templates/sections/`). The current
look only. Approved 2026-12-14 with the section map (Q1: plus Greek-inspired decorations).

## Look (default, open question 1)
- **Base:** the **mock-ups decide every section's layout** (parts, card counts and arrangement, where the photos sit: the
  table below); the **finish is Nigeria's** (`countries/Nigeria/motherpages-leadership/`: card radius and shadow, buttons,
  spacing, table, accordion, FAQ and form mechanics) in the Greece palette below. This is where Portugal ended after two
  rounds (`countries/Portugal/motherpages-leadership/DESIGN.md` → Look), so Greece starts there
  (`LEADERSHIP-PAGE.md` → Stage 2: settle the look at Intake).
- **Type:** the mock-ups' headings are a bold **serif** (their most Greek, classical touch): **Source Serif 4** 700 for
  H1/H2 and card titles, **Inter** for every text. Alternative if not liked: Portugal's Bricolage Grotesque + Inter (one
  `FONTS` change).
- **Section heads:** a 3 × 16px coral bar, then the eyebrow in dark olive (13px, 700, sentence case as drawn, not
  uppercase), then the navy H2 and the intro.
- **Sections (U37, U38):** full-width, square-cornered; **each section its own solid light tone, never the same as its
  neighbours** (user, Tweaks 5 follow-up, 2026-12-14): cream `#F9F5EE` · sand `#F2E6D6` · Aegean `#DDE9F2` · olive mist `#E8ECD9` ·
  blush `#F9E6DE` · teal mist `#DCEEEE` · gold cream `#FAEFD6` · white (`SECBG` in the builder); the light hero, the navy CTA.
  Was: plain cream sections taking turns with sand / pale blue panels that faded into the cream.
- **Hero:** light, as drawn (cream page, copy left, photo right fading into the cream); 4 fact tiles in a white strip
  across the content width under it. Navy solid button + navy outline button, 10px corners.
- **Cards:** white, 14–16px corners, a 3px coloured foot line in the card's accent (the mock-ups' signature card
  edge), soft resting / hover shadows (C5); tag pills pale-tinted with coloured capitals.
- **Icons (user, Tweaks 7, 2026-12-14: *"Change all existing SVG icons with Greek-inspired icons"*):** every content icon is from the **Greek set** (Style D set 5, `shared/tools/kti_greek.py`: column, Parthenon, trireme, helmet, lyre, amphora, laurel…), mapped from each place's earlier subject (`GREEKMAP`) and one per catalogue course (`GC_IC`); the small inline glyphs (pills, compare rows, meta lines) are the same icons in one colour; arrows, chevrons, search and ticks stay line icons. Was: SVG Style D (`shared/icons/`, `kti_cardart.py`): navy glyph, second tone in the card's accent, on a pale
  tint of that accent (the mock-ups' soft circles).
- **Card bands (§3, §9, §13; U38, U39):** navy strips on the content width, 16px corners, a Style D icon in white +
  coral, white title, pale line, white button with navy text on the right. **No photo** (the mock-ups put the same
  Acropolis-and-bougainvillea photo in each: dropped, as Portugal's Tweaks 2).
- **CTA (§21):** navy band, the Athens photo (BG-02) under a navy overlay, centred copy as drawn, white solid + white
  outline buttons, the service points in a row.
- **Kept from the mock-ups:** the colour-coded accents (blue · olive · amber · teal · coral), the pale level chips, the
  navy table heads, the journey's numbered circles on a line, the delivery arrows, the olive-branch accents as small
  decorative SVG at section corners (optional, behind content, U24).
- **Greek decorations (user, 2026-12-14, Q1: *"Include Greek-inspired decorations and designs as well."*):** a
  light, repeated Greek layer on top of the finish, always behind or beside the content (U24: no height of its own, no
  narrowed text), never drawn scenery (U22):
  - **the Greek key along the top edge of every section but the hero** (user, Tweaks 7, 2026-12-14), navy at 16 %; the CTA keeps its white one;
  - **Greek key (meander)** as a thin pattern line: under the section-head bar or on the top edge of the tinted
    panels, the card bands' edges and the CTA's edge (CSS/SVG pattern, navy or coral at low opacity);
  - ~~olive branches~~ **removed** (user, Tweaks 3, 2026-12-14: *"Remove the leafy decorations"*): no sprigs beside lines, no corner branches;
    was: **olive branches** (the mock-ups' own accent) as small SVG sprigs at a few section corners and either side of the
    centred lines (§1 trust line slot, §15 line, §16 link, §20 row), olive `#52671C` at low opacity;
  - **classical touches in the icons and frames:** laurel wreaths round the hero fact tiles' or CTA points' icons where
    they fit, a column (Ionic) glyph among the Style D icons (e.g. §8 Organisation, §11), the Aegean blue / white of the
    palette;
  - the mock-ups' **line-drawn Acropolis vignettes** (section corners, §8's skyline strip) come back only as **image
    slots** (`BG-xx`, `data-standin="empty"`, a faint wash until Stage 4, prompted in `image-prompts.md`; U22), behind
    content at a corner, never as a strip of their own, and never in two sections in a row (U19).
  The Build picks the spots and keeps it sparing: every section may carry one touch, none carries all.
- **Dropped:** the skyline strips as strips (U24; the vignettes return as corner image slots, above), the stars, all
  statistics, the brochure band, the logo / top bar and the mock-up footer, section numbers.
- **Map:** the mock-ups show a small Greece map with 4 pins in §11 (open question 3).

**Section padding (user, Tweaks 5, 2026-12-14: *"Increase the padding between sections"*):** 48px top and bottom (40px ≤767px, 32px ≤480px; the hero's top 24px), instead of D2's 24px.

## Section looks (from the mock-ups)
| § | Look |
|---|---|
| 1 hero | light: eyebrow, serif H1 in two lines, bold subtitle, intro, 2 buttons; photo right; 4 fact tiles in one white strip (the tiles flat inside it, no shadow of their own: Tweaks 3); the space above the buttons = the space under them to the strip, **36px** (user, Tweaks 6) |
| 2 what is | (Tweaks 5, user: Nigeria's) intro (eyebrow, H2, rule, three paragraphs) beside 4 numbered capability cards (coloured top edge); the 6 facts in a glass strip; the "Available courses" line, italic serif with a coral underline. No trust line above; **the text column and the cards share top and foot: the last line ends at the cards\' foot** (user, Tweaks 7: shorter paragraphs, 2 + 3 + 2 lines at 1440/1920) |
| 3 problems | 6 cards 3 × 2: tinted icon circle left, tag pill, bold 2-line problem, line, "Explore … →"; coloured foot line; card band; **every title two lines, every description three** (user, Tweaks 7: a 262px measure, the copy measured from 228 to 262px) |
| 4 featured | (Tweaks 3 pick, Tweaks 2 A) numbered index: 2 columns × 3 rows in one white panel, large serif numerals in the accent, tag, course, line, audience + level chip, a round arrow |
| 5 catalogue | (Tweaks 6, user: the Seychelles leadership page's course directory, from a screenshot) eyebrow "Course directory"; area chips (All Courses + 6 short names: Foundations · People & Performance · Communication · Coaching · Strategy · Change) with the course search right (coral button); "Showing n of 44"; course cards **3 × 2 per page** (2 columns ≤900px, 1 column × 3 rows ≤600px): navy banner with the area pill, a round Style D icon (one per course) and a wave in the area's colour; serif title, line, coral "View course", chevron; paged sideways, arrows and page dots centred under it. Was (Tweaks 5): Nigeria's area list beside a numbered list; **every card one fixed height**: title up to two lines (two lines\' room), description exactly two lines (short card lines `CARD_LINE`, 250px measure); one page: the pager\'s room stays empty (user, Tweaks 7) |
| 6 pathways | (Tweaks 5 pick, Tweaks 4 B) one road: the 9 courses numbered 1–9 in three coloured stretches, a tinted head per audience |
| 7 compare | (Tweaks 5, user: Nigeria's) 4 cards with navy heads (Style D tile + course, **always two lines**: 180px measure, user), rows level · when to choose · main purpose · best for shared across them |
| 8 journey | (Tweaks 5, user: Nigeria's) the 5 steps as one-row cards (Style D icon with its number badge · name · line) beside the outcomes card ("Leaders become better able to", ticks; the list fills the card) |
| 9 skills | (Tweaks 3 pick, Tweaks 2 B) tinted tiles 3 × 2: each on a pale tile of its colour, stage tag + 60px icon on top, title, line; the card band under them |
| 10 applications | (Tweaks 3 pick, Tweaks 2 B) navy-headed cards 3 × 2 (white icon + title on navy), 4 ticked uses; the centred button row |
| 11 Greek workplace | (Tweaks 3 pick, Tweaks 2 A) map-led, **no photo**: navy panel with the map (250px), the 4 cities and 44 / 40; the 4 points as a list in a white panel |
| 12 delivery | (Tweaks 4 pick, Tweaks 3 B) number tiles with large outlined numerals; the promises in a tinted card |
| 13 formats | (Tweaks 5 pick, Tweaks 4 B) duration cards 3 × 2, duration large on top; the delivery pills **anchored to the card's foot** above the key benefit (user); **every key benefit two lines** (measure 300px; 13.5px text ≤420px; user) |
| 14 standard vs customised | (Tweaks 3 pick, Tweaks 2 A) split card: standard on navy, customised on white, a coral "+" between; **every item two lines** (text measure 440px; user); the 5 ways as cards; outline button |
| 15 facilitators | 6 small cards in one row (icon, title, coloured foot line); an italic centred line between olive-branch accents |
| 16 testimonials | 3 quote cards (coloured quote mark, quote, logo + name, coloured foot line); "Read all reviews →" |
| 17 practice | (Tweaks 3 pick, Tweaks 2 A) **no photos** (user): each card headed by an 88px Style D icon on a pale tile (network · summit · cycle) with a faint Greek key, "Example programme" pill; 4 labelled rows lined up across the cards |
| 18 insights | 5 cards in one row (tinted icon, title, line, coloured foot line) |
| 19 related | (Tweaks 3 pick, Tweaks 2 A) link list: 2 columns × 3 rows in one white panel, icon, title, line, a round arrow |
| 20 FAQ | the starter's two columns of five; no "Still have a question?" row (user, Tweaks 3) |
| 21 CTA | navy band, copy left, the photo right; H2, line, 2 buttons, then **4 points in 4 equal columns across the content width** in a navy glass strip (user, Tweaks 4); no service points (user, Tweaks 3) |
| — enquiry | **none** (user, Tweaks 5: no enquiry section on leadership pages); the enquiry buttons → the Contact page |
| footer | the site's own footer (Q8) |

## Palette (sampled 2026-12-14)
`pick-colours.py templates/*.png --md`: `#F9F5EE` page (74.2 %), `#093257` navy (3.9 %), `#DFEAF1` pale blue,
`#E9E0D2` sand line, `#204365` navy 2, `#071138` / `#070A23` text. Accents sampled from the pixels (card foot lines,
eyebrow bars, chips): blue `#004A80`, olive `#52671C`, amber `#CE7E00`, teal `#039298`, coral `#DB4F35` (eyebrow bar
`#D84C33`), band navy `#0D3757`, warm sand band `#F3EAE0`, Foundation chip `#D7EEFA`, Intermediate chip `#EDECCF`,
Advanced chip `#FBE0D4`, eyebrow text dark olive `#3A4C1F` (estimated from anti-aliased text).

## Build values (read by `build-page.py`)
Key names are the starter's (Nigeria's): `deep` = the dark brand colour, `green` = its mid tone, `amber` = the button /
highlight colour on this site (coral), `blue` = the pale tint.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#093257", "green": "#204365", "green2": "#0D3757", "navy": "#0D3757", "ink": "#2E3647", "mut": "#5D626B", "bg": "#F9F5EE", "tint": "#F3EAE0", "blue": "#DFEAF1", "line": "#E9E0D2", "amber": "#DB4F35", "sky": "#004A80", "teal": "#039298", "olive": "#52671C", "gold": "#CE7E00", "coral": "#DB4F35", "chipF": "#D7EEFA", "chipI": "#EDECCF", "chipA": "#FBE0D4", "eyebrow": "#3A4C1F"}` | the page wrapper's colour variables |
| `ROT` | `["sky", "olive", "gold", "teal", "coral"]` | icon / tag colour rotation (the mock-ups' order) |
| `FONTS` | `{"head": "Source Serif 4", "body": "Inter"}` | Google Fonts |
