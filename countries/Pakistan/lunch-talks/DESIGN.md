# Pakistan design system (pakistan.knowlesti.com) · Lunch Talks

**Lunch Talks only.** From `templates/template-1–5.png`, 2026-11-20 (offline stage run).
The Pakistan **Customized** page has its own look (deep green / amber, serif): don't mix the two.
Technique (container queries, Avada overrides, D11 photo hiding, accordion JS) comes from Qatar's `build-page.py`; the look does not.
Reference build: `countries/Pakistan/lunch-talks/build-page.py` (rebuilt 2026-11-20, pasted on staging 81992).

## Site setup that shapes the layout
- **Left side header** → `.lt-page{container:lt / inline-size}`, breakpoints **1000** / 900 / 640px. The page column is **~1095px at a
  1440px window** (1575px at 1920), so a 1100px breakpoint would break the 5-card rows at the most common width (found 2026-11-20).
  Between 1000 and 640px, 5-item rows become a centred 3 + 2 (6-column grid, 4th item starts at column 2) and the 10 framework cards 2 × 5.
- Fonts: the site loads Google Sans only → Google Fonts **Outfit** 600–800 (headings, heavy and tightly tracked like the
  template) + **Nunito Sans** 400–800 (body).
- Avada: 100% Width, title bar hidden, footer widgets/copyright No, Show First Featured Image = No, page-scoped CSS (U3).

## Look
| Element | Pakistan Lunch Talk choice |
|---|---|
| Palette | navy ink `#14243A` (headings) · body `#3B4656` · orange `#D2612E` (primary buttons, pins; hover `#B24E21`) · teal `#1E8A72` · blue `#2F6BA8` · amber `#E0A030` · purple `#7B4A80` · cream page `#FBF7F1` · peach tint `#F8EFE4` · sky tint `#EEF4F5` · navy band `#10233F` |
| Icon rotation | orange → teal → blue → amber → purple (`ROT`); cards are **tinted** in their own colour (`.lt-tinted`, 9% mix) with a solid icon circle |
| Headings | Outfit 800, navy, single colour, sentence case |
| Section header | coloured **dot + dotted line + uppercase label** (the template's numbered circle without the number, D1) |
| Signature motifs | (1) two overlapping translucent **speech-bubble circles with a dotted orbit** top-right of most headings (`deco()`, hidden ≤900px); (2) **numbered colour circles** on cards with **dotted connector lines** (framework, flow); (3) faint ghost icon bottom-right of cards |
| Section rhythm | cream / peach / sky gradients alternate; §7 Delivery is a **dark navy band** |
| Hero | text left (40px top padding), photo bleeding off the right edge with a soft cream fade (CSS mask, not an overlay); **no floating badges and no benefit pills** (user, 2026-11-20); solid orange + navy outline buttons; white 5-fact strip with **44px above and below** (user, 2026-11-20) |
| Framework | 10 white cards, 5×2, number circle top-left, dot + dotted line on top, line icon in the card colour; **on hover only the card lifts**: the dot and line (the card's `::before` / `::after`) counter-move so they stay still (user, 2026-11-26) |
| About | definition left + **"Also commonly known as" card right** (white card, rainbow top bar, 5 rows with tinted "#" badges and dotted dividers) instead of chips (user, 2026-11-20) |
| Agenda | **must not look like the framework cards** (user, 2026-11-20): a card-less **timeline** (solid colour icon circles on a 5-colour gradient track, "STAGE n" label; vertical ≤900px) + **one white duration panel** split into 5 columns with big coloured minutes, 60 highlighted (tint + orange top bar + "Most popular"); rows ≤900px |
| Workplace | photo left, **in line with the heading and the card band below** (left edge at the content edge, all corners rounded 16px; it no longer bleeds to the page edge: user, 2026-11-23), 6 tinted situation cards right in 2 columns, card band under both |
| Locations | text + card band left, map right = **Pakistan's one map, the Customized page's** (`../map/map-config.json` → `page`, `kti_build.country_map` + `kti_starter.map_css(…, style=page.style)`; Pakistan only, user 2026-11-26): pale green land, white province lines, 7 amber teardrop pins (Lahore, Faisalabad, Multan, Karachi, Islamabad, Peshawar, Quetta), haloed labels; 5 region cards below with landmark icons, in the Customized grouping (Punjab · Sindh · Islamabad Capital Territory · Khyber Pakhtunkhwa · Balochistan) |
| Related | 6 cards with a tinted header (icon circle, title, short underline, big faint icon) and a "View Lunch Talk →" body |
| FAQ | 10, two columns, colour number circles, chevron, tinted answer box |
| CTA | text left, photo right with soft fade; the hero's two buttons; text column **64px top and bottom** (52 / 40 ≤900px), 28px intro → buttons. A **white facts strip across the full section width on its bottom edge** (`.lt-cfacts`, 4 cells: tinted icon circle + bold label + muted line, cells in the content column; 2 × 2 ≤900px, icons on top ≤640px; user, 2026-11-26). **Comes before the FAQ** (Related → CTA → FAQ → Get in touch; user, 2026-11-23) |
| Get in touch | 3 promise cards in a row, then form card left + **one full-height help panel** right (stretches to the form: help list, email + website, the same 7-pin country map, max 270px, labels 25 units ≈ 13.5px), so there is no whitespace beside the form (user, 2026-11-20) |
| Footer | global KTI footer (rules/footer.md), accent orange; **© bar** at the bottom: "© 2026–2027 Knowles Training Institute Pakistan. All rights reserved." (`YEAR`; user, 2026-11-23) |
| Phones (≤767px) | no photos (D11 `<source>` + hidden), single column, button pairs stack |
| Dark band cards | light tinted cards on the navy band need `.lt-dark .lt-card{color:var(--ink)}`, or their lists inherit the band's pale text |

## Tried and rejected (don't re-propose)
- Hero benefit pills (Start Conversations · Build Confidence · Follow Up Naturally): removed by the user, 2026-11-20.
- Hero floating badge circles on the photo (Meet · Connect · Follow Up): removed by the user, 2026-11-20.
- "Also known as" as wrapped pastel chips: replaced by the side card, 2026-11-20.
- Agenda as numbered cards on a dotted line: too close to the framework, 2026-11-20.
- Contact with stacked promise cards beside the form: left whitespace below the form, 2026-11-20.
- Workplace photo bleeding off the left page edge: out of line with the band below, 2026-11-23.
- FAQ before the CTA: the user moved the CTA first, 2026-11-23.

## Build note
- Colour helpers must be `.lt-page .c-x{--c:…}`, and child components (`.lt-ic`, `.lt-num`) must not set their own `--c`
  (use `var(--c,#D2612E)`), or every card falls back to orange (found 2026-11-20).
- `.lt-page ul,.lt-page ol{margin:0;padding:0}` outranks a plain class: margins/padding on list components (`.lt-facts`, `.lt-steps`,
  `.lt-tl`) must be written as `.lt-page .lt-x{…}` or they silently do nothing (found 2026-11-20).

## Build values (read by `build-page.py`)
Change a value here, then rebuild. `VARS` is the page wrapper\'s colour line. Colours typed straight into older CSS
rules (fallbacks such as `var(--c,#D2612E)`) still need changing by hand.

| Name | Value (JSON) | What it is |
|---|---|---|
| `ROT` | `["o", "t", "b", "a", "p"]` | icon / card colour rotation |
| `VARS` | `{"n": "#14243A", "ink": "#3B4656", "mut": "#6B7280", "o": "#D2612E", "o2": "#B24E21", "t": "#1E8A72", "b": "#2F6BA8", "a": "#E0A030", "p": "#7B4A80"}` | the page wrapper's colour variables (`.lt-page{--…}`), in this order |
