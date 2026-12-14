# Portugal design system (portugal.knowlesti.com) · Corporate Mother Page

The current look only. **No mock-ups** for this product (`P/templates/` empty).

## Where the look comes from (user, 2026-12-08)
*"/motherpages-corporate Portugal Just copy the style and look of the leadership page draft for Portugal."*: the design is
the **Portugal leadership mother page draft 9267** (sha e60f78c08cb493d0 after its Tweaks 4, 2026-12-08; not pushed to
live yet), section by section. That page was built **in this project** from its own 7 mock-ups in Nigeria's finish and
Portugal's colours (`countries/Portugal/motherpages-leadership/DESIGN.md` → Look), so it is **not** the leadership
starter's look recoloured:
- **Read at build time, never copied:** `shared/tools/kti_mother.py` (`Mother(C, "mc")`) reads the leadership builder's
  `NG` layer, `P`, `BIG`, `TV`, `FIXED`, `FONTS` and the colour functions, with `ml-` renamed `mc-` (tested 2026-12-08:
  `M.source` = `countries/Portugal/motherpages-leadership/build-page.py`, 198 KB of CSS, Bricolage Grotesque + Inter, the
  `pt-panel` tints). The corporate builder writes each section in **that page's own markup and classes** for the same
  part (its `klw-` / `ml-` → `mc-` parts): the starter gives only the words, the catalogue logic and the order.
- **Not read by `kti_mother.py`** (the Portugal builder adds them outside its literals): the SVG Style D icons (`SD`,
  `TONE`, `INK`, `kti_cardart.py`), the §17 banners (`ca.palette("#0B3459", "#C4542C")`), the panel tints (`PANEL`) and the
  in-page footer CSS (`ks.footer_css(…, accent="#C4542C")`). The corporate builder takes them from the same shared
  modules with the same values (listed under Build values), never as a copied CSS block. If the leadership values change,
  change them here too (a corporate tweak round).
- **This page's own layer** (`OWN` in the builder) holds only what the leadership draft has no part for: the 280-course
  directory's extras (14 categories, more rows), the category chips where the leadership page shows level chips, section
  scroll offsets.
- The leadership draft is still in tweaks (no sign-off yet): a later leadership look tweak reaches this page only by a
  corporate rebuild (a corporate tweak round, on the user's word).

## Look (the leadership draft's, `motherpages-leadership/DESIGN.md`)
- Cream page `#FBF8F5`; plain sections take turns with full-width tinted sections (pale azulejo blue `#E6EFF9 → #F1F6FC`,
  warm sand `#F6ECDC → #FBF6EE`), never two of a kind in a row (U37).
- **Type:** Bricolage Grotesque 800 for H1/H2, Inter for text. **Section heads:** gold bar + coral-brown uppercase eyebrow,
  navy H2 with its second half in coral (`two()`).
- **Hero and CTA:** Nigeria's 105° navy gradient, the photo fading in on the right, "in Portugal" in gold; four glass
  fact chips; coral solid button + glass outline button.
- **Cards:** white, 16px corners, pale blue border `#DFE8F1`, soft shadows; two-tone SVG Style D icons (navy glyph, the
  card's accent second tone); tag pills pale-tinted with coloured capitals.
- **Card bands:** navy strips on the content width, 16px corners, a Style D icon in white + gold, white button on the right.
  On this page in §3 · §6 · §9 · §13 · §17: 2–3 sections apart, none in the FAQ (U39, Tweaks 1, 2026-12-08); §15's band
  is a plain centred row (bold lead-in, line, navy outline button: own layer `mc-act`).
- **Hero photo** focus `80% 40%` (Tweaks 1: the people further left, clear of the fade). **CTA photo** starts clean at the
  band's top edge, no top fade (Tweaks 2, 2026-12-14, user: *"no dark navy gradient blending into it"*; Tweaks 1 had it
  56px lower with a 72px fade).
- **Popular (§4) course titles:** 22px, always two lines (a set break per title, `FC2` in the builder; Tweaks 1).
- **Footer:** the global KTI footer in the page (coral accents), the theme's footer hidden on this page.
- **No form, no enquiry section, no map** (as the leadership draft): enquiry buttons → `/contact-us/` in a new tab.

## The course directory (own layer)
The product rule (`CORPORATE-PAGE.md` → About the categories, 3) in the leadership draft's **own directory part** (§5,
itself Nigeria's, Tweaks 2–4): search on top (no level filter: the hub has no levels); the category list (All + 14,
Style D icon, count) left; numbered course cards in 2 columns, the number in a fixed 34px column, the **category** on the
top line, the name (two lines at most), an arrow; the cards exactly as tall as the category list; "Showing … of …
courses" and the pager (dots up to 9 pages, "Page n of N" beyond) under it; stacked up to 820px; phones: the categories
as one scrolling row of chips. 14 category icons: `CAT_ICON` in the builder.

## Build values (read by `build-page.py`)
The colours are the leadership draft's (read through `kti_mother.py`); these rows are this page's own layer only.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#032949", "green": "#103E67", "green2": "#0B3459", "navy": "#002444", "ink": "#37405B", "mut": "#535C73", "bg": "#FBF8F5", "tint": "#F8F4EC", "blue": "#E8F1F8", "line": "#E0E2E4", "amber": "#C4542C", "sky": "#1870BC", "teal": "#008880", "olive": "#687C2C", "gold": "#C08C1C", "coral": "#C4542C"}` | the own layer's colour variables (= the leadership draft's `VARS`, less the level chips) |
| `ROT` | `["sky", "teal", "olive", "gold", "coral"]` | icon / category colour rotation (the leadership draft's) |
| `TONE` | `{"sky": "#1870BC", "teal": "#008880", "olive": "#687C2C", "gold": "#C08C1C", "coral": "#C4542C"}` | Style D second tones (the leadership builder's `TONE`); glyph `#0B2D4F` |
| `FONTS` | `{"head": "Bricolage Grotesque", "body": "Inter"}` | as the leadership draft |
