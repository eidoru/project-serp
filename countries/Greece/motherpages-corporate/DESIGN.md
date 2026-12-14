# Greece design system (greece.knowlesti.com) · Corporate Mother Page

The current look only. **No mock-ups** for this product (`P/templates/` empty).

## Where the look comes from (product default 1, 2026-12-14)
The design is the **Greece leadership mother page, live 5705** (pushed 2026-12-14, sha dc77d20985053c3f), section by
section: built in this project from its own 7 mock-ups in Nigeria's finish, the Greek palette, Source Serif 4 heads and a
light Greek layer, then reshaped in six tweak rounds (`countries/Greece/motherpages-leadership/DESIGN.md`). So it is
**not** the leadership starter's look recoloured.
- **Read at build time, never copied:** that page's stylesheet is built from many layers (the reference recoloured,
  `to_greece(NG)`, `GR`, `T2`–`T8`, per-section tones) that `shared/tools/kti_mother.py` does not read, and its builder is
  being tweaked by other sessions. So the corporate builder reads the **live page's fonts link and stylesheet as served**,
  saved at Intake as `countries/Greece/motherpages-leadership/reference-5705.html` (the Seychelles way:
  `CORPORATE-PAGE.md` → A leadership page built outside this project), with `ml-` renamed `mc-`. Section ids are the
  leadership page's (`#mc-what` … `#mc-cta`), so each section gets the same solid tone as on the leadership page.
- **Refresh:** done at Tweaks 1 (2026-12-14, after the leadership Tweaks 7: live de086c06, reference sha ffd6fd0b34603f4d).
  The leadership page's own §2 rule (text column = cards' height) is undone here in `OWN` (it left 48px empty in this page's
  capability cards). After a leadership look change on live 5705, re-save the reference (curl the public page, keep the fonts
  link + the `<style>` before `.ml-page`) and rebuild: a corporate tweak round, on the user's word.
- The corporate builder writes each section in **the leadership page's final markup and classes** (after its Tweaks 2–6
  picks): the words, the catalogue logic and the order come from the corporate starter, Portugal's corporate page (the
  same 280-course set) and the checklist.
- **This page's own layer** (`OWN` in the builder) holds only what the leadership page has no part for: the 280-course
  directory's extras (the leadership page's earlier `pt-dir` parts, still in its stylesheet, scaled to 15 category buttons
  and 8 rows a page), category chips where the leadership page shows level chips, the related row of 3, scroll offsets.

## Look (the leadership page's)
- Light hero (cream, copy left, the photo right fading into the cream, 4 fact tiles in a white strip); navy CTA.
- **Type:** Source Serif 4 700 for H1/H2 and card titles, Inter for text. Section heads: coral bar, dark olive eyebrow,
  navy H2 with its second half in coral.
- **Sections:** each its own solid light tone, never the same as its neighbours (cream · sand · Aegean · olive mist ·
  blush · teal mist · gold cream · white), as the leadership page's ids.
- **Cards:** white, 14–16px corners, coloured foot lines, two-tone Style D icons on pale tiles; navy card bands (§3, §9,
  §13); §10's centred outline-button row.
- **Icons: the Greek set** (Tweaks 1, user 2026-12-14: *"Use Greek-inspired SVG icons we made"*): every content icon from
  `shared/tools/kti_greek.py` (set 5) through `kg.SUBJECT` (the leadership page's table) + this page's own few (`GREEKMAP`
  in the builder); the small content glyphs (compare rows, map pin, …) the same icons in one colour (`gr-mini`). Arrows,
  chevrons, search and ticks stay line icons.
- **Greek key** along the top of every section but the hero (the leadership page's Tweaks 7 rule, from the reference).
- **§7 compare:** the navy heads' course name at most two lines (196px measure, clamped), the four heads one height.
- **Hero photo:** stand-in **7054** `corporate-skills-at-work-greece.webp` (Tweaks 1: 7059 is the lunch hub's picture).
- **No form, no enquiry section** (as the leadership page since its Tweaks 5): enquiry buttons → the Contact page
  `/contact/` (34), in a new tab like every link that leaves the page (D5; user, 2026-12-14). The site's own footer.
- **Map:** the country's one map in §11 (as the leadership page's §11).

## The course directory (own layer)
`CORPORATE-PAGE.md` → About the categories: search on top; All + 14 categories (Style D icon, count) on the left; numbered
course cards in 2 columns, the number, **the category's Greek icon on its tinted tile** (Tweaks 1: `CAT_ICON`, 14 different;
drawn once in a hidden `<symbol>` sprite, each card a `<use>` the script switches with the shown category; phones ≤420px: a
22px tile beside the category line), the category (short name) on the top line, the name, an arrow; "Showing … of …" and the pager (dots up to
9 pages, "Page n of N" beyond) under it; stacked up to 820px; phones: the categories as one scrolling row of chips. The
old hub tabs `#elementor-tab-title-1921` … `19214` open their category.

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#093257", "navy": "#0D3757", "ink": "#2E3647", "mut": "#5D626B", "coral": "#DB4F35"}` | the own layer's colours (= the leadership page's) |
| `ROT` | `["sky", "olive", "gold", "teal", "coral"]` | category colour rotation (the leadership page's) |
| `TONE` | `{"sky": "#004A80", "teal": "#039298", "olive": "#52671C", "gold": "#CE7E00", "coral": "#DB4F35", "navy": "#093257"}` | Style D second tones (the leadership builder's `TONE`); glyph `#093257` |
