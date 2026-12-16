# Qatar design system (qatar.knowlesti.com) · Corporate Mother Page

No mock-ups (product default 1). **The look is the Qatar leadership mother page, live 81405**, section by section in its
own parts and finish (`section-map.md` → Sections). The current look only.

## Where the look comes from (section map Q8)
- **Stylesheet, fonts link and page script:** read **at build time** from
  `countries/Qatar/motherpages-leadership/reference-81405.html` (the live page as served, sha 1cc0939b4fe51081), `ml-` →
  `mc-`. Never copied into `build-page.py`. Refresh the reference after a leadership look change, then rebuild (a tweak
  round, on the user's word).
- **Markup:** the leadership builder `countries/Qatar/motherpages-leadership/build-page.py` is the markup reference:
  this page writes the same parts (`mc-hero`, `mc-card`, `mc-band`, `mc-row`, `mc-fc`, `mc-path`, `mc-cmp`, `mc-journey`,
  `mc-skill`, `mc-app`, `mc-place`, `mc-dsteps`, `mc-fmt`, `mc-std`, `mc-fac`, `mc-rev`, `mc-case`, `mc-ins__r`,
  `mc-rel`, `mc-faq`, `mc-cta`, the in-page footer) with the corporate words.
- **Own layer** (`OWN` in the builder; only what the leadership page has no part for): the 276-course directory (§5,
  **Nigeria's design** since Tweaks 1, user 2026-12-16: the search field with a maroon Search button beside the heading; All +
  14 categories as a list left (library icon in maroon, count pill, the chosen one solid maroon); every course once as
  compact numbered cards (gold number | name | gold arrow), 11 rows × 3 columns (2 in a column under 1150px) paged
  sideways, as tall as the category list; count + arrows + dots / "Page n of N" under the course column; phones: the
  categories as one scrolling row), the left-aligned CTA (Tweaks 2: the leadership CTA is centred),
  the insights as one row of five idea cards under the head (Tweaks 3),
  category chips where the leadership page shows level chips, the insights list without its photo, the pathways
  without the photo and legend.

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#141B3F", "navy": "#141B3F", "navy2": "#1E295B", "maroon": "#7A1737", "maroon2": "#62203B", "ink": "#2B3044", "mut": "#5A6072", "bg": "#FFFFFF", "band": "#F6F5F8", "line": "#E6E6EC", "gold": "#C9962B", "blue": "#1D3F9A", "green": "#0F7A5C", "amber": "#B45F06", "purple": "#6B3FB8", "cyan": "#0E6E87", "tMaroon": "#F8E8EE", "tBlue": "#E8EEFC", "tGreen": "#E2F4EE", "tAmber": "#FDF0DA", "tPurple": "#EFE9FB", "tCyan": "#E0F2F7"}` | the leadership page's colours (its `DESIGN.md`): icon cut-outs and the own layer |
| `ROT` | `["maroon", "blue", "green", "amber", "purple", "cyan"]` | tone rotation (the 14 categories cycle through it) |

## Decisions (this page)
- **Card bands everywhere** (Tweaks 3, user 2026-12-16: *"All instances of this in other sections should be a card band"*):
  every button outside the hero and CTA sits in a card band, also in adjacent sections and the FAQ (wins over U39 here).
- **CTA left-aligned** (Tweaks 2, user 2026-12-16, a trial: *"let's try to left align instead of centered"*).
  Tweaks 4: the photo visible on the right 58%, fading in from its left edge (U27 smootherstep), the copy on the left.
- **FAQ ungrouped** (Tweaks 4–5): two plain lists of five questions, no group heads, no card (the leadership page groups them in cards).
- **CTA** (Tweaks 5): no service strip; the star pattern fades out before the photo. Tweaks 7–10: the points (4) in a frosted bar on the band's bottom edge, page width, cells at the content width, icon beside label.
- **Standard vs customised** (Tweaks 10, the user's pick after six options): two tinted rows (blue standard, maroon customised), a label column with a two-line heading + five white icon tiles.
- **FAQ** (Tweaks 8): each question a white card, tinted number tile, round plus; the open one maroon.
- **Related banners 120px** (Tweaks 4; the leadership page's are 76px).
