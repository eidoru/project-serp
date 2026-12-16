# Nigeria design system (nigeria.knowlesti.com) · Corporate Mother Page

Written at setup (2026-12-03). The current look only. **No mock-ups** for this product (user, 2026-12-03: *"Just follow
the look and feel of https://nigeria.knowlesti.com/leadership-training-courses-in-nigeria/ as I was told to just
replicate the design"*): the page is the Nigeria leadership mother page's design, read at build time from
`countries/Nigeria/motherpages-leadership/build-page.py` by `shared/tools/kti_mother.py` (the reference stylesheet
recoloured to Nigeria's palette, the leadership CSS layer with `ml-` → `mc-`, its icons). A look tweak made on the
leadership page reaches this page at its next build; a tweak only for this page goes in its builder's own layer.

## Look
- Everything in `countries/Nigeria/motherpages-leadership/DESIGN.md` → Look: fonts, colours, parts.
- **Own parts** (this page only):
  - **Order and sections (user, 2026-12-04, All mother pages · Tweaks 2):** the leadership mock-ups' 21 sections in their
    order, popular courses as 04 and the catalogue as 05; compare (first row = the course's hub category: the hub has no
    levels), journey, skills (tagged Core skills / Team skills / Leadership) and insights in the leadership parts. The
    category cards and the logo strip were removed (not in the mock-ups); the catalogue's category list opens each category.
  - **Catalogue for ~280 courses** (`#mc-catalogue`): the leadership area list + paged course list, scaled up: All + the 14
    categories on the left, the list sorted A–Z and numbered per view, 11 rows a page at 1440 (the area list sets the
    height), search across every course, a pager with dots up to 9 pages and "Page n of N" beyond. On phones the
    category list is one scrolling row of chips. Old hub links (`#elementor-tab-title-<tab>`) open their category. Course names
    take at most 2 lines (clamped; the full name in the link text and title); on phones every view keeps the full list's
    row height; search covers every course (typing goes back to All) (Stage 2, 2026-12-03). As the leadership page (its Tweaks 8): the course cards span the category card's height (the rows share it) and the "Showing … + pager" row sits under the course column, 12px below the card (user, 2026-12-16, Tweaks 1).
  - **More ways to train** (`#mc-related`): the leadership related-topic cards pointing at the domain's other KTI pages
    (leadership mother page, Customized page, Lunch Talks hub).

## Build values (read by `build-page.py`)
The leadership page's values (`countries/Nigeria/motherpages-leadership/DESIGN.md`), used by this page's own CSS layer.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#034836", "green": "#065C40", "green2": "#0B5640", "navy": "#0F2235", "ink": "#33424F", "mut": "#5F6D78", "bg": "#F9FBFA", "tint": "#EEF5F1", "blue": "#DCEBF0", "line": "#D3E0D9", "amber": "#E3A21A", "amber2": "#B8740C", "gold": "#F2B33D", "indigo": "#3D3FB8", "coral": "#E5534B", "teal": "#1C9D84"}` | colours of this page's own layer |
| `ICONS` | `{"g": "#FFFFFF", "g2": "#F2B33D", "d": "#034836"}` | the card icons: glyph, second tone, cut-outs (white + amber on deep green, as the leadership cards) |
| `ZONE` | `["green", "amber", "indigo", "coral", "teal", "green"]` | map region colours (as the leadership page) |
