# Portugal design system (portugal.knowlesti.com) · Lunch Mother Page

The current look only. **Since Tweaks 2 (user, 2026-12-08): the Mauritius lunch mother page's look in Portugal's
colours** (*"Just copy the entire look and style of Mauritius Lunch Talks Mother Page Draft. Just adapt it to your own
colors."*). The layout, parts and fonts are `countries/Mauritius/motherpages-lunch/DESIGN.md` (its rows *Changed in
review*, signed off 2026-12-08); the colours below are Portugal's. The page was put whole from the saved Mauritius draft
by `from-mauritius.py` (a record of that paste; later changes go by `kti.edit`). Since then: the directory's area
sidebar is **not sticky** (Tweaks 3, 2026-12-08: it slid 60px against the list on the jump from At a Glance; Mauritius
made the same change in its Tweaks 4). `build-page.py` is the build before
Tweaks 2 (mock-up look): superseded, kept for its talk groups.

## Feel
Mauritius's bright topic directory in Portugal's mock-up colours: deep navy headings and buttons, one warm orange
accent (tagline, numbers), a pale-blue pill, pale azulejo-blue library band, deep navy facts band over a Lisbon photo,
warm sand Get in Touch band, one colour per area. The lagoon wave (promo, card A) is drawn in teal and pale blue.

## Fonts
Mauritius's: **Plus Jakarta Sans** 700/800 headings + **Inter** body (the page's own Google Fonts link). Before: Roboto
Slab (still open: the user may want the slab back).

## Build values
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#0A1E3C", "navy": "#053769", "navy2": "#0F4B73", "blue": "#1736A8", "orange": "#E0601E", "orange2": "#F5914B", "gold": "#E8A21A", "cream": "#FFF5CD", "sky": "#B9E1F5", "teal": "#14A3A0", "aqua": "#EBF5FF", "bg": "#F6FAFC", "band": "#F1F6FB", "band2": "#E0F1F7", "line": "#D7E3EC", "ink": "#1C2434", "muted": "#4B5466", "white": "#FFFFFF"}` | the page wrapper's colour variables (Mauritius's keys) |
| `GROUPS` tones (until Tweaks 5; the 8 groups are gone from the page, their tones live on in `AREAS`) | Leadership `#E8A21A` · Communication `#14A3A0` · Productivity `#E8571E` · Business & Tech `#1D4ED8` · Learning `#7C4DDB` · Well-being `#D63A7A` · Workplace & HR `#0F4B73` · Sales & Service `#22A15A` | the 8 areas (icons, edges, tints; never text) |
| text-safe tones | eyebrow / profile `#1736A8` · `#6A3BCB` · `#B94A12` · `#1C7A45` · `#B32D63` · help `#0F7F7C` · small orange text `#B94A12` | white text or icons on them ≥ 4.5:1 (checked 2026-12-08) |
| bands | aqua border `#D3E4F6` → `#F4F9FE` · sand `#FDF1DC` → `#FFFBF4`, border `#EFDFC4` · brand rule `#C6DCEF` · card A chips `#102A4C` (hover `#0F3F66`) | panels and small parts |

Shadows and glows use the deep navy `rgba(10,30,60,…)`; icon tints are the same mixes with white as Mauritius's
(`kti_cardart.mix`). Orange `#E0601E` is ≈3.6:1 on white: large bold text and fills only.

## Photos (stand-ins)
IMG-01 hero 6639 (Lisbon office, castle view) · BG-02 facts backdrop 6644 (Porto riverside, Dom Luís I bridge; 6641 was too soft).

## Differs from Mauritius (user, 2026-12-08)
- **Hero photo edge straight** (*"Don't make it slanted. Just do a straight line"*): no `clip-path` on `.mlt-hero__img`.
- **Hero photo square and narrower** (Tweaks 4: *"Remove the rounded corners"*, *"Move the hero image a bit to the right,
  increasing the solid background space"*): `.mlt-hero__img` `border-radius:0`, width **44%** of the hero (≤ 1100px: 38%),
  still fixed to the right edge.

## Category band and library (Tweaks 5, user 2026-12-16: "Follow how Columbia implemented its Lunch Talk Topics")
- **Hero:** no search (the library's is right below it): pill, H1, tagline, intro, the two buttons.
- **Category band** (`#mlt-areas .mlt-cats`): page-width white band under the hero, 3px rule navy 62 % / orange, a line
  under it; 17 tiles in rows of 9 · 6 · 4 · 3, each a 64px gradient squircle in the area tone (ring, glow, hover lift),
  chosen = solid tone with a white icon (`.mlt-aic__off` / `__on`). Columbia's tiles in Portugal's tones.
- **Library** (`#mlt-topics .mlt-lvM`): Columbia's (Qatar's family catalogue): search band (blue magnifier and focus
  ring), the count under it, All + 17 pills in one scrolling row with arrows (dot in the area tone, pale-blue count
  badge, chosen pill navy), fixed 216px cards (4 / 3 / 2 / 1 columns), banners blue `#1736A8` / navy `#053769` / orange
  `#E0601E` / teal / navy2 on pale blue `#EBF5FF` or sand `#FDF1DC`, Pager B; H2 count "(232)" in blue, short orange
  rule. No promo tile. Report filters: `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.
- **Facts** (follow-up, user: *"Use Columbia's implementation"*): Columbia's At a Glance: head "230+ Topics. Countless
  Learning Possibilities." with the line "Short sessions. Practical ideas. Flexible delivery.", the profile grid with
  full-colour icons on tint squares, then "How a lunch talk works" as four numbered glass steps (circles `#F5914B`,
  figures deep navy); no area rows (the areas live on the band and the pills).

| Name | Value (JSON) | What it is |
|---|---|---|
| `AREAS` | `[["leadership", "Leadership", "people", "#E8A21A"], ["communication", "Communication", "chat", "#14A3A0"], ["feedback", "Feedback", "thumbs-up", "#E8571E"], ["networking", "Networking", "network", "#7C4DDB"], ["productivity", "Productivity", "column-chart", "#1D4ED8"], ["learning", "Learning", "book", "#046A38"], ["mindset", "Mindset", "mindset", "#D63A7A"], ["wellbeing", "Well-being", "heart", "#D52B1E"], ["hr", "HR & Workplace", "briefcase", "#0F4B73"], ["project", "Project Management", "org-chart", "#22A15A"], ["sales", "Sales", "target", "#E8571E"], ["compliance", "Compliance", "shield-check", "#7C4DDB"], ["creativity", "Creativity", "bulb", "#E8A21A"], ["technology", "Technology", "monitor", "#1D4ED8"], ["ai", "AI & Digital", "robot", "#14A3A0"], ["customer", "Customer Service", "headset", "#D63A7A"], ["finance", "Finance", "coins", "#046A38"]]` | the 17 areas (catalogue key, label, Style D icon, tone): Columbia's order, labels and icons; Portugal's 8 group tones + the flag's red and green; icon fills and dots only, never text |

## Selectors
As Mauritius: `#mlt-hero` (with `#mlt-areas .mlt-cats`, `.mlt-atile[data-area]`), `#mlt-topics` (`.mlt-lvM`), `#mlt-help`, `#mlt-facts`
(`.mlt-gfd`), `#mlt-enquire` (form 9336), `#mlt-footer`.
