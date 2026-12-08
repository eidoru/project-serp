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
| `GROUPS` tones | Leadership `#E8A21A` · Communication `#14A3A0` · Productivity `#E8571E` · Business & Tech `#1D4ED8` · Learning `#7C4DDB` · Well-being `#D63A7A` · Workplace & HR `#0F4B73` · Sales & Service `#22A15A` | the 8 areas (icons, edges, tints; never text) |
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

## Selectors
As Mauritius: `#mlt-hero` (with `#mlt-areas`, `.mlt-atile[data-area]`), `#mlt-topics`, `#mlt-help`, `#mlt-facts`
(`.mlt-gfd`), `#mlt-enquire` (form 9336), `#mlt-footer`.
