# Mauritius design system (mauritius.knowlesti.com) · Corporate Mother Page

The current look only. **No mock-ups** for this product (`P/templates/` empty).

## Where the look comes from (user, 2026-12-08)
*"/motherpages-corporate Mauritius copy the style of leadership draft for mauritius"*: the design is the **Mauritius
leadership mother page draft 31314** (signed off 2026-12-08, sha a2159650a00617f6; pushed onto the live leadership page 7648 the same day, so the live page now shows the same look), section by section. That page was
built **in this project** from its own mock-ups in Nigeria's finish (`countries/Mauritius/motherpages-leadership/DESIGN.md`
→ Look), so it is **not** the leadership starter's look recoloured:
- **Read at build time, never copied:** `shared/tools/kti_mother.py` (`Mother(C, "mc")`) reads the leadership builder's
  `NG` layer (its Mauritius sections: light hero, accordion, journey cards, delivery timeline, compare cards, formats
  head option B, practice icon heads, card bands, the global footer), `P`, `BIG`, `TV`, `FIXED`, `FONTS` and the colour
  functions, with `ml-` renamed `mc-` (tested 2026-12-08: 141 KB of CSS, 48 line icons, 6 big icons). The corporate
  builder writes each section in **that page's own markup and classes** for the same part (its `klw-` / `ml-` → `mc-`
  parts), not the corporate starter's Nigeria markup: the starter gives only the words, the catalogue logic and the
  order.
- **This page's own layer** (`OWN` in the builder) holds only what the leadership draft has no part for: the 280-course
  directory (below), the category chips where the leadership page shows level chips, section scroll offsets.
- A later leadership look tweak reaches this page only by a corporate rebuild (a corporate tweak round, on the user's
  word).

## Look (the leadership draft's, `motherpages-leadership/DESIGN.md`)
- Near-white page `#F9FAFC`, tinted sections edge to edge (soft aqua gradient, square corners, U38), plain sections
  between; white cards with a tinted icon tile, colour-coded icons (teal · coral · purple · green · blue · orange).
- **Five-colour line** under the H1 and every H2. Plus Jakarta Sans 800 headings, Inter text. Coral solid buttons, navy
  outline buttons.
- **Card bands** (deep navy, rounded 16px) 2–3 sections apart, never in adjacent sections; other sections end with the
  plain centred row (bold lead-in, line, navy outline button). On this page: §3 problems · §9 skills · §13 formats · **§18 insights** (moved from §20 FAQ, user 2026-12-08).
- **Light hero:** copy left, photo right fading in from the left, 4 fact tiles below. On this page the photo runs the hero's **full height**, top edge to bottom edge, with the tiles over its foot (user, Tweaks 1, 2026-12-08: *"make sure it spans the entire section height"*; own layer). The final hero photo (31546) is aligned to the **top**, `object-position: 50% 0%` (user, Tweaks 6, 2026-12-14: heads were cut off at the top on wide screens).
- **Footer:** the global KTI footer in the page (blue accent `#1554C9`), `#colophon` hidden on this page (as the
  leadership and lunch drafts).
- **No form, no enquiry section, no map** (as the leadership draft): enquiry buttons → `/contact/` in a new tab.

## The course directory (own layer)
The product rule (`CORPORATE-PAGE.md` → About the categories, 3): Nigeria's directory layout (category list on the left
with counts, every course once A–Z, numbered per view, paged sideways, search, "Page n of N" past 9 pages; phones: one
scrolling row of chips), **drawn in the leadership draft's parts**: each category row the accordion's row look (tinted
icon tile in its rotation colour, name, count badge), course items the accordion's course cards' finish, the chosen
category in navy. 14 category icons: `CAT_ICON` in the builder.
On wide screens the course cards span the category card's full height (the list box adds no height: `contain:size`, rows `1fr`) and the "Showing N of N courses" + pager row sits **under the course column**, 12px below the list, not inside the list box (user, Tweaks 7, 2026-12-16); stacked (≤900px) it sits 12px under the list.

## Build values (read by `build-page.py`)
The colours are the leadership draft's (read through `kti_mother.py`); these rows are this page's own layer only.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#072346", "green": "#133A5D", "amber": "#C9452A", "coral": "#F66B4C", "teal": "#14B8B4", "bg": "#F9FAFC", "tint": "#EEF8FA", "blue": "#DEF5F8", "line": "#D4D7E0", "ink": "#3A4357", "mut": "#646C80"}` | the own layer's colour variables (= the leadership draft's `VARS`) |
| `ROT` | `["teal", "coral", "indigo", "lime", "sky", "orange"]` | icon / category colour rotation (the leadership draft's) |
| `LINE5` | `["#14B8B4", "#F7931A", "#A045B8", "#991BA2", "#4CA10A"]` | the five-colour heading line |
| `FONTS` | `{"head": "Plus Jakarta Sans", "body": "Inter"}` | as the leadership draft |
