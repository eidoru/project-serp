# Costa Rica design system (costarica.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-16, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Costa Rica/Template 1.png, Template 2.png`; slices in `templates/sections/`):
the checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the same design as Portugal,
Mauritius, Czech Republic and Greece in a Costa Rican dress. No leadership page is read (`kti_mother` is not used).
**Layout:** since Tweaks 1 (2026-12-16, user: *"Follow Columbia."*) Columbia's lunch page (its builder, in this page's
colours); at Stage 2 it was layout A from Czech Republic live 86. **Look:** the mock-ups' own palette and type
(product default 2).

## Feel (the mock-ups)
Bright, airy "topic directory": a near-white page (`#F8FBFD`), **pale sky bands** (`#E1F2FB`) behind the area strip,
the library and the enquiry, white cards with soft shadows and ~14px corners, **deep navy** (`#003060`) headings, buttons,
the promo tile and the form's button, a **royal blue** (`#0058B0`) second button and links, a **pale sky pill**
(`#C0E2F8`) with navy text, a **warm orange** tagline (`#D87020`), orange rules and icons, and a bright, tropical icon set:
**blue, cyan, orange, green-teal, sky, pink, gold, teal**. Cards in the library carry a coloured left edge (teal, gold,
sky). Costa Rica in the mock-ups: the **Arenal-style volcano, the flag and green hills through the hero window** (the
photo); the facts strip's icons sit in pale tinted circles (sky, cream, mint). No drawn motif beyond the photo (U22: no
drawn landmarks); the domain's leadership page owns the **green hills edge** and its deep green, which this page leaves
alone, so the two pages stay apart.

## Fonts
- Headings (H1, H2, card titles, help-card H3, facts figures, "Get in Touch", "We're Here to Help"): a **heavy geometric
  sans** with round bowls, as Greece and Mauritius: **Plus Jakarta Sans 800** (loaded by the site).
- Body, buttons, pills, lists, form: **Inter** 400 / 500 / 600 / 700 (loaded by the site).

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups (`#F8FBFD` 63 %, `#E1F2FB` 12 %, `#C0E2F8`, `#073567`,
`#0F477E`, `#040B28`, `#0A61B5`, `#FDF3DF`) and on crops of the H1, buttons, pill, tagline, icons, card edges, facts
circles and the form button (2026-12-16; a scratch sampler on `kti_images.read_png`). The same keys as Greece (so the
signed-off lunch layout takes them), with `green` and `pink` in place of Greece's `olive` and `coral`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#002048", "navy": "#003060", "navy2": "#0F477E", "green": "#0058B0", "green2": "#007A86", "amber": "#D87020", "amber2": "#A84E00", "tag": "#D87020", "gold": "#F0B810", "cream": "#F8FBFD", "band": "#E1F2FB", "band2": "#F0F7FC", "mint": "#E6F2FB", "line": "#D6E4F0", "ink": "#040B28", "muted": "#3E4C64", "white": "#FFFFFF", "bg": "#F8FBFD", "aqua": "#E1F2FB", "sky": "#C0E2F8", "blue": "#0058B0", "orange": "#D87020"}` | the page wrapper's colour variables, in the roles of Columbia's builder (Tweaks 1, 2026-12-16, user: "Follow Columbia"): `green` the primary accent (eyebrows on light grounds, the library count, magnifier, focus rings, badges' text) = royal blue · `green2` a second accent = teal · `amber` rules, step discs and icons = the mock-ups' orange · `amber2` small orange text · `tag` the tagline · `sky` the pale sky pill and the light accent on navy (contact icons) · `mint` pale sky badges and hovers · `band` the sky band · `bg` / `cream` the page |
| `AREA` | `{"leadership": "#0058B0", "communication": "#0B6E99", "productivity": "#00806A", "business": "#0F477E", "learning": "#A84E00", "wellbeing": "#B8385A", "hr": "#8A6500", "sales": "#1F7A3D"}` | the old 8 areas' colours (kept for the facts and help icons' tones) (the mock-ups' blue, cyan, green-teal, navy, orange, pink, gold, and a rainforest green), each darkened until white text on it is ≥ 4.8:1 |
| `AREAS` | `[["leadership", "Leadership", "summit", "#0058A0"], ["communication", "Communication", "chat", "#10A0E8"], ["feedback", "Feedback", "thumbs-up", "#E08818"], ["networking", "Networking", "network", "#0058A0"], ["productivity", "Productivity", "gears", "#08A890"], ["learning", "Learning", "book", "#10A0E8"], ["mindset", "Mindset", "mindset", "#28B8A0"], ["wellbeing", "Well-being", "flower", "#E07088"], ["hr", "HR & Workplace", "people", "#0058A0"], ["project", "Project Management", "kanban", "#10A0E8"], ["sales", "Sales", "column-chart", "#E08818"], ["compliance", "Compliance", "shield-check", "#28B8A0"], ["creativity", "Creativity", "bulb", "#E0A000"], ["technology", "Technology", "monitor", "#0058A0"], ["ai", "AI & Digital", "robot", "#10B0D0"], ["customer", "Customer Service", "headset", "#10B0D0"], ["finance", "Finance", "coins", "#E0A000"]]` | the **17 areas** the page shows since Tweaks 1 (2026-12-16, user: "Follow Columbia"), in the mock-up strip's order: catalogue key, label (the strip's words; "Project Management" for its "Project Mgmt"), Style D icon (the strip's glyphs: the summit flag, the gear, the lotus, the board, the AI chip as a robot), icon colour (the mock-ups' `ICON` set; gold darkened to `#E0A000`; icon fills and pill dots only, never text) |
| `ICON` | `{"blue": "#0058A0", "cyan": "#10B0D0", "orange": "#E08818", "greenteal": "#08A890", "sky": "#10A0E8", "pink": "#E07088", "gold": "#F0B810", "teal": "#28B8A0"}` | the mock-ups' icon fills as drawn (icons only, never text) |
| `FONTS` | `{"head": "Plus Jakarta Sans, Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"}` | heading and body stacks |
| `SHADOW` | `"0 6px 22px rgba(0,48,96,.08)"` | cards (the mock-ups'; the build keeps the signed-off layout's own shadow tokens) |
| `RADIUS` | `"14px"` | cards (the mock-ups'; the build keeps the signed-off layout's 16px) |

Contrast (`shared/rules/design-rules.md`), checked 2026-12-16: the mock-up's tagline orange `#D87020` is 3.4:1 on white
(3.2:1 on the page), so it is used **only** for the large bold tagline (≥ 24px), rules and icons; small orange text is
`orange2` `#A84E00` (5.6:1; 4.9:1 on the sky band). On a navy band the tagline is a light orange `#FFA54D` (6.8:1) and
gold `#F0B810` 7.3:1. Navy on white 13.2:1, on the sky band 11.5:1, on the pale pill `#C0E2F8` 9.7:1; blue `#0058B0` on
white 7.0:1; muted `#3E4C64` on white 8.7:1, on the sky band 7.6:1; white on every `AREA` colour ≥ 4.9:1 (productivity
`#00806A` 4.9, teal `#007A86` 5.1, the rest 5.3–9.5).

## One row per section (since Tweaks 1, 2026-12-16: Columbia's layout, user: "Follow Columbia")
| Section | Look |
|---|---|
| Hero | the light page with a faint sky wash on the left, as the mock-up: the pale sky pill "Lunch & Learn Topic Directory" (navy text), the H1 in heavy navy with "in Costa Rica" on its own line, the orange tagline, the intro, **Explore All Topics** (navy) and **Request a Proposal** (outlined); no search (Columbia Tweaks 1); the photo IMG-01 on the right, fading into the page on its left and at its foot (U27); **placement (Tweaks 1 follow-up):** over 1100px of page the photo box is never taller than the photo's 3:2 (`height:min(100%,33.333cqi)`), so nobody is cropped at its sides; 768–1100px a 5:2 banner under the copy, inside the page column, rounded, no side fade; phones hide it (D11) |
| Area strip | a page-width white band under the hero, a 3px royal-blue-and-orange rule on top: the mock-up's **17 tiles** (a Style D icon on a tint square in the area's colour, the label), centred rows of 9 · 6 · 4 · 3; a tile sets the library (pressed again: All) |
| Library | the sky band: eyebrow, H2 "All Lunch & Learn Topics **(232)**" (count in royal blue) with the short orange rule, one line; Qatar's family catalogue as Columbia: one white search field (royal-blue magnifier) with "Showing n–m of N" under it, the area pills (All + 17) in one sideways-scrolling row with arrows, fixed 216px talk cards (4 / 3 / 2 / 1 columns, banners royal blue / navy / orange / teal on pale sky or pale navy), **Pager B** (7 fixed number slots, the current page a navy disc) |
| Help cards | three white cards, the middle one wider with the centred navy button **Explore Customised Corporate Training →**; icons blue magnifier, orange gears, teal people; no "Tailored to your team" pill |
| Facts | navy band with the Arenal backdrop BG-02 fading in from the right: the pale sky pill "At a Glance", "230+ Topics. Countless Learning Possibilities.", the promo line, an orange rule, the six published facts, then **How a lunch talk works** (four numbered glass steps, orange discs) |
| Get in Touch | the sky band: left the white form card ("Get in Touch", the orange rule, the intro, form 11249 with Name + Email in one row, the reply line); right **Columbia's photo card** (its Tweaks 2 pick, option C): the photo IMG-03 takes the rest of the form's height, then a navy foot ("Lunch & Learn in Costa Rica" in pale sky, "Talks that fit into your team's day", one line, the phone and email underlined in orange) ending in a 3px blue · teal · orange line (Columbia's hills are not taken) |
| Footer | the site's own footer (Astra / Elementor `#colophon`, the global KTI footer) |

Report filters: `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.

## Section backgrounds (U37, U38: edge to edge, square)
Hero light (photo) · area strip white · library sky · help light · facts navy (photo) · Get in Touch sky. Cards inside keep their corners.

## Areas (the page shows all 17 since Tweaks 1; `AREAS` above)
`talk-catalogue.md` holds the 17 (AI & Digital filled as Columbia's: 3 talks from Technology, 3 from Sales). Until
Tweaks 1 the page merged 16 areas into 8 (Mauritius Tweaks 1: *"Please reduce. It's too many."*); the user's "Follow
Columbia" brings Columbia's 17 (LUNCH-MOTHER-PAGE.md §3a: the user's own list wins).

## Changed in review
- **Tweaks 1 (2026-12-16, user: *"Follow Columbia."*):** the page is rebuilt on Columbia's builder (`build-page.py`;
  Columbia draft 12875 sha d08f0edf4934e70a) in this page's colours: the light hero of the mock-ups (was the navy hero
  of Czech live 86), the 17-tile area band, Qatar's library with Pager B, the facts steps, the navy side card. The old
  `VARS` (Czech slot names) are replaced by Columbia's roles above.
- **Tweaks 1 follow-up (2026-12-16, user: "Yes, after Columbia picks"):** the side card is Columbia's pick, option C:
  a photo (IMG-03, stand-in 8271) over a navy foot with one line, the phone and the email; the contact rows, the steps
  and the talk chips are gone.
- **Tweaks 1 follow-up (2026-12-16, user: "It cuts some of the people in the image when viewed in different
  resolutions"):** the hero photo box keeps the photo's 3:2 at most over 1100px, and is a 5:2 banner under the copy at
  768–1100px (was a half-width box the full hero height: 424 × 436 at 1024, 338 × 458 at 820, cutting the outer people).
