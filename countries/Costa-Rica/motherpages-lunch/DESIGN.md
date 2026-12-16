# Costa Rica design system (costarica.knowlesti.com) · Lunch Mother Page

The current look only. Written at Stage 1, 2026-12-16, from this page's **own mock-ups** (`templates/template-1.png`,
`template-2.png`, the user's `~/Downloads/Costa Rica/Template 1.png, Template 2.png`; slices in `templates/sections/`):
the checklist's six parts (`products/motherpages-lunch/rules/lunch-mother-checklist.md`), the same design as Portugal,
Mauritius, Czech Republic and Greece in a Costa Rican dress. No leadership page is read (`kti_mother` is not used).
**Layout:** by default the newest signed-off layout A page (Czech Republic live 86, as Greece, Nigeria and Seychelles
took it: section map question 1). **Look:** the mock-ups' own palette and type (product default 2).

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
| `VARS` | `{"deep": "#002048", "navy": "#003060", "navy2": "#0F477E", "blue": "#0058B0", "orange": "#D87020", "orange2": "#A84E00", "gold": "#F0B810", "cream": "#FDF3DF", "sky": "#C0E2F8", "teal": "#007A86", "aqua": "#E1F2FB", "green": "#00806A", "pink": "#B8385A", "bg": "#F8FBFD", "band": "#F0F7FC", "band2": "#E1F2FB", "line": "#D6E4F0", "ink": "#040B28", "muted": "#3E4C64", "white": "#FFFFFF"}` | the page wrapper's colour variables |
| `AREA` | `{"leadership": "#0058B0", "communication": "#0B6E99", "productivity": "#00806A", "business": "#0F477E", "learning": "#A84E00", "wellbeing": "#B8385A", "hr": "#8A6500", "sales": "#1F7A3D"}` | the 8 shown areas' colours (the mock-ups' blue, cyan, green-teal, navy, orange, pink, gold, and a rainforest green), each darkened until white text on it is ≥ 4.8:1 |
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

## One row per section (the default layout: question 1, A = Czech Republic live 86 / Greece live 36)
| Section | Look |
|---|---|
| Hero (+ area tiles) | navy (`deep` → `navy` → `navy2`, a faint sky glow), the pale sky pill "Lunch & Learn Topic Directory", white Plus Jakarta Sans 800 H1 with "in Costa Rica" and the tagline in light orange `#FFA54D`, a 2-line intro, search with a navy button, **Explore All Topics** in royal blue and **Request a Proposal** outlined white, the meta line (232 topics · 60–90 minutes · onsite or online), the photo IMG-01 the full hero height on the right, the 8 area tiles inside the hero as glass tiles with white glyphs on area-colour squares (flat) |
| Library | sky panel (`#E1F2FB` → `#F0F7FC`), H2 "All Lunch & Learn Topics" heavy navy, one line, the light search card (Greece's: one pale field, navy magnifier, no count), area chips, 4 columns of fixed-size cards (the area's colour on the card's left edge, as the mock-up's coloured card edges), numbered pages |
| Help cards | white, three cards, each a large Style D icon in the mock-up's colours (blue magnifier with gold books, blue gear with orange pencil, people with a chart), H3 and 2 lines; the centred royal-blue button **Explore Customised Corporate Training →** with the mock-up's orange spark strokes beside it |
| Facts | navy band with the Arenal backdrop BG-02 fading in from the right, the pale sky pill, white heavy H2, an orange rule, the 7 items (icon in a pale tinted circle: sky, cream, mint, as drawn) and the 8 areas as frosted rows |
| Get in Touch | sky panel: left the white form card ("Get in Touch" heavy navy, the orange short rule under it, form 11249, full-width navy submit, the privacy line without a link); right the light side card ("We're Here to Help", phone / email / website rows with tinted round icons as drawn, next steps, four real talks as chips) ending in a navy foot with the mock-up's growth bars (blue · teal · orange) |
| Footer | the site's own footer (Astra / Elementor `#colophon`, the global KTI footer) |

## Section backgrounds (U37, U38: edge to edge, square)
Hero navy (photo) · library sky · help white · facts navy (photo) · Get in Touch sky. Cards inside keep their corners.

## Areas (the page shows 8; `talk-catalogue.md` keeps the 16)
As Greece, Czech Republic and Mauritius's `GROUPS` (user, Mauritius Tweaks 1, 2026-12-08: *"Please reduce. It's too
many."*): Leadership & Management (16) · Communication & Relationships (communication, feedback, networking: 46) ·
Productivity & Time (18) · Business, Projects & Technology (project, technology, finance: 28) · Learning, Thinking &
Creativity (33) · Mindset & Well-being (38) · Workplace, HR & Compliance (33) · Sales & Customer Service (20). 232 in all.
